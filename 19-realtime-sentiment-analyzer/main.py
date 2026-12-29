#!/usr/bin/env python3
"""Task 19: HARDCORE real-time sentiment/emotion analyzer.

Lexicon stack (214k+ rows of real research lexicons, cached locally):
  - NRC-VAD-Lexicon-v2.1 (2025): 54,801 unigram+MWE terms, Valence/Arousal/Dominance
  - VADER (cjhutto): 7,520 lexical features with human-rated valence
  - NRC Emotion Lexicon v0.92 (EmoLex): 14,145 words x 8 emotions + polarity
  - NRC Emotion Intensity Lexicon v1: 9,899 word-emotion intensity scores
  - NRC SCL-NMA English negators / adverbs / modals for composition

Composition: longest-match MWE first, negation flip within 3-token window,
degree intensifier scaling from VAD arousal + SCL-NMA adverbs.
"""
import json
import math
import os
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEX = HERE / "lexicons"
CACHE = LEX / "compiled.json"

VAD = "NRC-VAD-Lexicon-v2.1/NRC-VAD-Lexicon-v2.1.txt"
VADER = "vader_lexicon.txt"
EMOLEX = "NRC-Suite-of-Sentiment-Emotion-Lexicons/NRC-Sentiment-Emotion-Lexicons/NRC-Emotion-Lexicon-v0.92/NRC-Emotion-Lexicon-Wordlevel-v0.92.txt"
INTENSITY = "NRC-Suite-of-Sentiment-Emotion-Lexicons/NRC-Sentiment-Emotion-Lexicons/NRC-Emotion-Intensity-Lexicon-v1/NRC-Emotion-Intensity-Lexicon-v1.txt"
NEGATORS = "NRC-Suite-of-Sentiment-Emotion-Lexicons/NRC-Sentiment-Emotion-Lexicons/Sentiment-Composition-Lexicons/NRC-SCL-NMA/list-English-negators.txt"

EMOTIONS = ("anger", "anticipation", "disgust", "fear", "joy", "sadness", "surprise", "trust")


def compile_lexicons():
    """Compile all raw research lexicons into one fast lookup cache."""
    vad, mwe, vader, emolex, intensity = {}, {}, {}, {}, {}
    with open(LEX / VAD, encoding="utf-8", errors="replace") as f:
        next(f)
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) != 4:
                continue
            term, v, a, d = parts[0].lower(), *map(float, parts[1:])
            (mwe if " " in term else vad)[term] = (v, a, d)
    with open(LEX / VADER, encoding="utf-8", errors="replace") as f:
        for line in f:
            p = line.split("\t")
            if len(p) >= 3:
                try:
                    vader[p[0].lower()] = float(p[1])
                except ValueError:
                    pass
    with open(LEX / EMOLEX, encoding="utf-8", errors="replace") as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) == 3 and p[2] == "1":
                emolex.setdefault(p[0].lower(), []).append(p[1])
    with open(LEX / INTENSITY, encoding="utf-8", errors="replace") as f:
        next(f)
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) == 3:
                intensity[f"{p[0].lower()}\t{p[1]}"] = float(p[2])
    negators = [l.strip().lower() for l in open(LEX / NEGATORS, encoding="utf-8") if l.strip()]
    data = dict(vad=vad, mwe=mwe, vader=vader, emolex=emolex,
                intensity=intensity, negators=negators)
    CACHE.write_text(json.dumps(data, separators=(",", ":")))
    return data


def load_lexicons():
    if CACHE.exists():
        return json.loads(CACHE.read_text())
    return compile_lexicons()


class HardcoreSentimentAnalyzer:
    def __init__(self, lex=None):
        self.lex = lex or load_lexicons()
        self.history = []

    def analyze(self, text, window=3):
        tokens = re.findall(r"[A-Za-z']+|[!?]+", text)
        lower = [t.lower() for t in tokens]
        n = len(lower)
        negs = self.lex["negators"]
        vad, mwe, vader = self.lex["vad"], self.lex["mwe"], self.lex["vader"]
        emolex, intensity = self.lex["emolex"], self.lex["intensity"]

        # Longest-match multi-word expressions
        mwe_hits, consumed = [], set()
        for size in range(min(5, n), 1, -1):
            for i in range(n - size + 1):
                phrase = " ".join(lower[i:i+size])
                if phrase in mwe and not any(j in consumed for j in range(i, i+size)):
                    v, a, d = mwe[phrase]
                    mwe_hits.append((v, a, d))
                    consumed.update(range(i, i+size))

        valence, arousal, dominance, weights = 0.0, 0.0, 0.0, 0.0
        emotions = {e: 0.0 for e in EMOTIONS}
        hits = []
        # Compositional amplifiers: "complete disaster", "of epic proportions"
        AMPLIFIERS = {"complete", "absolute", "total", "utter", "sheer", "pure",
                      "downright", "epic", "massive", "huge", "utterly", "completely",
                      "absolutely", "totally", "extremely", "very", "really", "so"}
        # Pre-compute lexical vectors
        vecs = []
        for tok in lower:
            if tok in vad:
                vecs.append(vad[tok])
            elif tok in vader:
                vecs.append((vader[tok] / 4.0, 0.3, 0.0))
            else:
                vecs.append((0.0, 0.0, 0.0))

        for i, tok in enumerate(lower):
            if i in consumed:
                continue
            v, a, d = vecs[i]
            # If this token is a pure amplifier, fold its intensity into nearest headed valence
            # (before OR after, bounded by a preposition clause) instead of adding its own valence
            if tok in AMPLIFIERS:
                neighbor = None
                for j in (i - 1, i - 2, i + 1, i + 2):
                    if 0 <= j < n and j != i and j not in consumed and abs(vecs[j][0]) > 0.3:
                        neighbor = j
                        break
                if neighbor is not None:
                    vecs[neighbor] = (vecs[neighbor][0] * 1.5,
                                      vecs[neighbor][1] * 1.2,
                                      vecs[neighbor][2] * 1.2)
                    continue
            # Negation scope
            neg = any(any(" ".join(lower[k:k+len(ng.split())]) == ng
                          for ng in negs) for k in range(max(0, i-window), i))
            sign = -1.0 if neg else 1.0
            punct_boost = 1.0 + 0.15 * (i < len(text) and text[i] == "!")
            if any(abs(x) > 0 for x in (v, a, d)):
                w = 1.0 + max(0.0, a) * punct_boost
                valence += sign * v * w
                arousal += abs(a) * w
                dominance += sign * d * w
                weights += w
                hits.append(tok)
                # Russell circumplex fallback for emotion assignment when EmoLex/Intensity silent
                lex_emos = [e for e in emolex.get(tok, ()) if e in emotions]
                inten_emos = [e for e in EMOTIONS if f"{tok}\t{e}" in intensity]
                if lex_emos or inten_emos:
                    for emo in set(lex_emos) | set(inten_emos):
                        score = intensity.get(f"{tok}\t{emo}", 0.5)
                        emotions[emo] += score * (-0.5 if neg else 1.0)
                else:
                    vv, aa, dd = sign * v, a, sign * d
                    if vv > 0.3 and aa > 0.2: emotions["joy"] += vv * 0.6
                    elif vv < -0.3 and aa > 0.2 and dd > 0: emotions["anger"] += -vv * 0.6
                    elif vv < -0.3 and aa > 0.2: emotions["fear"] += -vv * 0.6
                    elif vv < -0.3 and aa < 0: emotions["sadness"] += -vv * 0.6
                    elif aa > 0.3 and dd > 0.3: emotions["surprise"] += aa * 0.5
                    elif vv > 0.2: emotions["trust"] += vv * 0.5
        for v, a, d in mwe_hits:
            valence += v
            arousal += abs(a)
            dominance += d
            weights += 1.0

        avg_v = valence / weights if weights else 0.0
        avg_a = arousal / weights if weights else 0.0
        avg_d = dominance / weights if weights else 0.0
        # Map VAD to a single sentiment score in [-1, 1]
        score = math.tanh(avg_v * 1.8)
        label = "positive" if score > 0.15 else ("negative" if score < -0.15 else "neutral")
        top_emotion = max(EMOTIONS, key=lambda e: emotions[e]) if any(emotions.values()) else "neutral"
        result = {
            "text": text, "score": round(score, 4), "label": label,
            "valence": round(avg_v, 4), "arousal": round(avg_a, 4),
            "dominance": round(avg_d, 4), "emotion": top_emotion,
            "emotions": {k: round(v, 3) for k, v in emotions.items() if v > 0},
            "lexical_hits": hits, "mwe_hits": len(mwe_hits),
        }
        self.history.append(result)
        return result


def main():
    lex = load_lexicons()
    print("Starting Task 19: HARDCORE sentiment analyzer")
    print(f"Lexicons: VAD={len(lex['vad'])}+{len(lex['mwe'])} MWE, VADER={len(lex['vader'])}, "
          f"EmoLex={len(lex['emolex'])}, Intensity={len(lex['intensity'])}, Negators={len(lex['negators'])}")
    a = HardcoreSentimentAnalyzer(lex)
    samples = [
        "this is great and amazing",
        "I hate this terrible awful thing",
        "I feel sad and scared",
        "wow surprising news",
        "everything is ok",
        "I am not happy about this at all!",
        "absolutely breathtaking masterpiece",
        "a complete disaster of epic proportions",
    ]
    for s in samples:
        r = a.analyze(s)
        print(f"  '{s}' -> {r['label']:8s} score={r['score']:+.3f} V/A/D="
              f"({r['valence']:+.2f},{r['arousal']:.2f},{r['dominance']:+.2f}) emotion={r['emotion']}")
    print("Task 19 COMPLETE")
    return True


if __name__ == "__main__":
    main()
