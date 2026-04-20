import re
import sys

from pypinyin.contrib import tone_convert

CONVERTED_FILE = "cc-cedict-converted.txt"

HEADWORD_SEPARATOR = "%%%"

# Regex to parse CC-CEDICT lines
entry_re = re.compile(
    r"^(?P<traditional>\S+)\s+"
    r"(?P<simplified>\S+)\s+"
    r"\[\[(?P<pinyin>[^\]]+)\]\]\s+"
    r"(?P<gloss>(/.+?/)+)$"
)
# Regex to match pinyin included in the gloss
pinyin_bracket_re = re.compile(r"\[([^\]]+)\]")


def merge_trad_simp(trad, simp):
    result = []
    for t, s in zip(trad, simp):
        if t == s:
            result.append("-")
        else:
            result.append(s)
    return "".join(result)


def convert_bracketed_pinyin(text):
    def repl(m):
        return f"[{tone_convert.to_tone(m.group(1))}]"
    return pinyin_bracket_re.sub(repl, text)


def process_file(input_file, output_file):
    with open(input_file, encoding="utf-8") as f_in, open(
        output_file, "w", encoding="utf-8"
    ) as f_out:
        f_out.write(
            'Shortened version of CC-CEDICT\nFollowing the format "trad [simp] (pinyin) gloss"\n'
        )
        for line in f_in:
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            match = entry_re.match(line)
            if not match:
                continue

            trad = match.group("traditional")
            simp = match.group("simplified")
            pinyin = tone_convert.to_tone(match.group("pinyin"))
            gloss = match.group("gloss").strip("/").replace("/", "; ")
            gloss = convert_bracketed_pinyin(gloss)

            # Build the merged string [-simp-]
            merged_simp = merge_trad_simp(trad, simp)
            definition_lines = [f"{trad} [{merged_simp}] ({pinyin})", f"{gloss}"]

            # indent all definition lines by a space
            indented_def = "\n ".join(definition_lines)

            # Combine traditional and simplified as multiple headwords
            if simp != trad:
                headword = f"{trad}{HEADWORD_SEPARATOR}{simp}"
            else:
                headword = trad

            f_out.write(f"{headword}\n {indented_def}\n\n")


def main():
    if len(sys.argv) != 2:
        print("Usage: python script.py <input_file>")
        sys.exit(1)

    input_file = sys.argv[1]
    process_file(input_file, CONVERTED_FILE)


if __name__ == "__main__":
    main()
