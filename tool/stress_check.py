"""Report how each lyric line's word stress sits on a tune's strong beats.

    venv/bin/python tool/stress_check.py <tune> lyrics/cranial_nerves_1.md [more.md ...]

<tune> is a key of TUNES in tool/setting.py (amazing_grace, auld_lang_syne).
For every verse line this finds the best way to set it to the tune's note
grid and prints what still goes wrong:
  CLASH    a word's main stress cannot be put on a strong beat
  weak     an unstressed syllable of a longer word sits on a strong beat
  COUNT    the dictionary and meter_check disagree on a word's syllables
  UNKNOWN  no stress known for the word; add it to MANUAL in setting.py
  OVER     the line's syllable count exceeds the tune line's note count
The tally gives, over all lines: lines with a hard fault (anything but
"weak"), lines with a weak, syllables held over two or more notes, and
long notes split. Stress on paper only: it does not judge how a line
sounds.
"""
import sys
from pathlib import Path

from setting import best_setting


def main() -> None:
    """Print every flagged line and a tally."""
    tune = sys.argv[1]
    lines = hard = weak = held = splits = 0
    for arg in sys.argv[2:]:
        path = Path(arg)
        in_verse, verse, li = False, 0, 0
        for raw in path.read_text().splitlines():
            s = raw.strip()
            if s.startswith('[Verse'):
                in_verse, verse, li = True, verse + 1, 0
                continue
            if not s:
                in_verse = False
                continue
            if not in_verse:
                continue
            setting = best_setting(s, li % 4, tune)
            li += 1
            lines += 1
            is_hard = any(not f.startswith('weak') for f in setting.faults)
            hard += is_hard
            weak += any(f.startswith('weak') for f in setting.faults)
            held += sum(1 for g in setting.groups if g > 1)
            splits += setting.splits
            if setting.faults:
                print(f'{path.stem} v{verse} line {li}: {s}\n      notes per syllable '
                      f'{setting.groups}; ' + '; '.join(setting.faults), flush=True)
    print(f'== {tune}: {lines} lines; hard fault {hard}; weak {weak}; '
          f'held syllables {held}; split notes {splits}', flush=True)


if __name__ == '__main__':
    main()
