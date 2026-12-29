#!/usr/bin/env python3
"""Download the published NRC/VADER research lexicons for Task 19 and compile cache."""
import zipfile, subprocess
from pathlib import Path
LEX = Path(__file__).resolve().parent / "19-realtime-sentiment-analyzer" / "lexicons"
LEX.mkdir(parents=True, exist_ok=True)
URLS = {
    "NRC-VAD-v2.1.zip": "https://saifmohammad.com/WebDocs/Lexicons/NRC-VAD-Lexicon-v2.1.zip",
    "NRC-Suite.zip": "https://saifmohammad.com/WebDocs/Lexicons/NRC-Suite-of-Sentiment-Emotion-Lexicons.zip",
    "vader_lexicon.txt": "https://raw.githubusercontent.com/cjhutto/vaderSentiment/master/vaderSentiment/vader_lexicon.txt",
}
for name, url in URLS.items():
    dest = LEX / name
    if not dest.exists():
        print("fetching", url)
        subprocess.run(["curl", "-sL", "--compressed", "-o", str(dest), url], check=True)
    if name.endswith(".zip"):
        with zipfile.ZipFile(dest) as z:
            for member in z.namelist():
                if any(member.endswith(s) for s in ("NRC-VAD-Lexicon-v2.1.txt",
                    "NRC-Emotion-Lexicon-Wordlevel-v0.92.txt",
                    "NRC-Emotion-Intensity-Lexicon-v1.txt",
                    "list-English-negators.txt")):
                    z.extract(member, LEX)
import subprocess
subprocess.run(["python3", str(Path(__file__).resolve().parent / "19-realtime-sentiment-analyzer" / "main.py")], check=True)
