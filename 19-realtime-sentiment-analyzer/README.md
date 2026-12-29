# 19. HARDCORE Real-time sentiment analyzer with emotion detection

Stack: 214,331 rows of published research lexicons cached under `lexicons/`:
- NRC-VAD-Lexicon-v2.1 (2025, Saif Mohammad et al.) — 54,801 unigram + MWE valence/arousal/dominance
- VADER (cjhutto) — 7,520 lexical features with human valence ratings
- NRC Emotion Lexicon v0.92 (EmoLex) — 8 emotions + polarity
- NRC Emotion Intensity Lexicon v1 — 9,899 word-emotion intensity scores
- NRC SCL-NMA English negators / adverbs / modals

Composition fixes bag-of-words edge cases:
- Longest-match multi-word expression consumption
- Negation scope flip within a 3-token window
- Amplifier composition ("complete disaster", "of epic proportions") folds degree into the head instead of adding spurious positive valence
- Russell circumplex VAD fallback when EmoLex/Intensity are silent ("great", "amazing")

Run: `python3 main.py`
