import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(BASE, "vocab.txt")
OUTPUT = os.path.join(BASE, "data.js")


def parse_source():
    with open(SOURCE, encoding="utf-8") as f:
        text = f.read()

    words_part, sentences_part = text.split("---", 1)

    words = []
    unit2_started = False
    for line in words_part.splitlines():
        line = line.strip()
        if not line or line.startswith("СЛОВАРЬ"):
            continue
        if " - " not in line:
            continue
        en, ru = line.split(" - ", 1)
        if en == "to attend / miss (lectures)":
            unit2_started = True
        words.append({"unit": 2 if unit2_started else 4, "en": en, "ru": ru})

    lines = [line.strip() for line in sentences_part.splitlines()]
    start = lines.index("ПЕРЕВОД ПРЕДЛОЖЕНИЙ") + 1
    rest = [line for line in lines[start:] if line]

    sentences = []
    seen = set()
    for i in range(0, len(rest) - 1, 2):
        ru, en = rest[i], rest[i + 1]
        if ru in seen:
            continue
        seen.add(ru)
        sentences.append({"en": en, "ru": ru})

    return sentences, words


sentences, words = parse_source()
data = {"sentences": sentences, "vocabulary": words}

with open(OUTPUT, "w", encoding="utf-8") as f:
    f.write("const APP_DATA = ")
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write(";\n")

print("data.js: %d sentences, %d words (unit 2: %d, unit 4: %d)" % (
    len(sentences),
    len(words),
    sum(1 for w in words if w["unit"] == 2),
    sum(1 for w in words if w["unit"] == 4),
))
