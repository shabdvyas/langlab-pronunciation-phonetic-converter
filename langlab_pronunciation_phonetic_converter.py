# Pronunciation Phonetic Converter - grapheme-to-phoneme rules + syllables.
import re

IRREGULAR = {"knight": ("naɪt", ["knight"]), "through": ("θruː", ["through"]),
             "colonel": ("ˈkɜːnəl", ["colo", "nel"]), "choir": ("ˈkwaɪə", ["choir"]),
             "island": ("ˈaɪlənd", ["is", "land"]), "debt": ("det", ["debt"]),
             "yacht": ("jɒt", ["yacht"]), "queue": ("kjuː", ["queue"]),
             "rhythm": ("ˈrɪðəm", ["rhy", "thm"]), "aisle": ("aɪl", ["aisle"])}
DIGRAPHS = [("tion", "ʃən"), ("sion", "ʒən"), ("ture", "tʃə"), ("ough", "ʌf"),
            ("ph", "f"), ("ch", "tʃ"), ("sh", "ʃ"), ("th", "θ"), ("wh", "w"),
            ("ck", "k"), ("ng", "ŋ"), ("qu", "kw"), ("oo", "uː"), ("ea", "iː"),
            ("ee", "iː"), ("ai", "eɪ"), ("ay", "eɪ"), ("oa", "oʊ"), ("ow", "aʊ"),
            ("ou", "aʊ"), ("ie", "iː"), ("ei", "eɪ"), ("au", "ɔː"), ("aw", "ɔː"),
            ("er", "ɜː"), ("ir", "ɜː"), ("ur", "ɜː"), ("ar", "ɑː"), ("or", "ɔː")]
SILENT_START = {"kn": 1, "gn": 1, "wr": 1, "ps": 1}
LETTER_IPA = {"a": "æ", "b": "b", "c": "k", "d": "d", "e": "e", "f": "f", "g": "ɡ",
              "h": "h", "i": "ɪ", "j": "dʒ", "k": "k", "l": "l", "m": "m", "n": "n",
              "o": "ɒ", "p": "p", "q": "k", "r": "r", "s": "s", "t": "t", "u": "ʌ",
              "v": "v", "w": "w", "x": "ks", "y": "j", "z": "z"}

def count_syllables(word):
    w = word.lower()
    groups = re.findall(r"[aeiouy]+", w)
    count = len(groups)
    if w.endswith("e") and count > 1 and not w.endswith(("le", "ee", "ye")):
        count -= 1
    return max(1, count)

def split_syllables(word):
    # Split before a consonant that precedes a vowel (simple onset rule).
    w = word.lower()
    parts, start = [], 0
    for i in range(1, len(w) - 1):
        if w[i] not in "aeiou" and w[i + 1] in "aeiou" and w[i - 1] in "aeiou":
            parts.append(w[start:i]); start = i
    parts.append(w[start:])
    return [p for p in parts if p]

def to_ipa(word):
    w = word.lower()
    if w in IRREGULAR:
        return IRREGULAR[w][0]
    for prefix, skip in SILENT_START.items():
        if w.startswith(prefix):
            w = w[skip:]; break
    if w.endswith("e") and len(w) > 2 and w[-2] not in "aeiou":
        w = w[:-1]  # silent final e
    out, i = [], 0
    while i < len(w):
        matched = False
        for grapheme, phoneme in DIGRAPHS:
            if w.startswith(grapheme, i):
                out.append(phoneme); i += len(grapheme); matched = True; break
        if matched:
            continue
        ch = w[i]
        if ch == "c" and i + 1 < len(w) and w[i + 1] in "eiy":
            out.append("s")
        elif ch == "g" and i + 1 < len(w) and w[i + 1] in "eiy":
            out.append("dʒ")
        elif ch == "y" and i > 0:
            out.append("i")
        else:
            out.append(LETTER_IPA.get(ch, ch))
        i += 1
    return "".join(out)

def stress_pattern(word):
    n = count_syllables(word)
    if n == 1:
        return "single syllable (stressed)"
    if word.lower().endswith(("tion", "sion", "ic", "ical")):
        return "stress on syllable before the suffix"
    return "stress on first syllable (typical)"

def describe(word):
    syl = IRREGULAR[word.lower()][1] if word.lower() in IRREGULAR else split_syllables(word)
    print(f"  {word:<14} /{to_ipa(word)}/   syllables={count_syllables(word)} "
          f"({'-'.join(syl)})  {stress_pattern(word)}")

WORDS = ["language", "phonetic", "beautiful", "education", "knight", "through",
         "computer", "syllable", "pronunciation", "island", "rhythm", "happy",
         "reading", "vocabulary", "strength", "queue"]

if __name__ == "__main__":
    print("=" * 68); print("PRONUNCIATION PHONETIC CONVERTER"); print("=" * 68)
    for w in WORDS:
        describe(w)
    hardest = max(WORDS, key=count_syllables)
    print(f"\nMost syllables: '{hardest}' with {count_syllables(hardest)}.")
    avg = sum(count_syllables(w) for w in WORDS) / len(WORDS)
    print(f"Average syllables per word: {avg:.2f}")
    print("Note: rule-based approximation; irregular words use dictionary data.")
