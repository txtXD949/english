import json
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))


def load_sentences():
    with open(os.path.join(BASE, "предложения.txt"), encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    pairs = []
    seen = set()
    for i in range(0, len(lines) - 1, 2):
        en = re.sub(r"^\d+\.\s*", "", lines[i])
        ru = lines[i + 1]
        if ru in seen:
            continue
        seen.add(ru)
        pairs.append({"en": en, "ru": ru})
    return pairs


with open(os.path.join(BASE, "vocabulary.json"), encoding="utf-8") as f:
    vocabulary = json.load(f)

data = {"sentences": load_sentences(), "vocabulary": vocabulary}

with open(os.path.join(BASE, "data.js"), "w", encoding="utf-8") as f:
    f.write("const APP_DATA = ")
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write(";\n")

print("data.js: %d sentences, %d words" % (len(data["sentences"]), len(data["vocabulary"])))
