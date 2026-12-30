"""Report how each lyric line's word stress sits on the tune's downbeats.

    venv/bin/python tool/stress_check.py lyrics/cranial_nerves_1.md [more.md ...]

For every verse line this finds the best way to set it to the Amazing Grace
note grid (tool/setting.py) and prints what still goes wrong:
  CLASH    a word's main stress cannot be put on a downbeat
  weak     an unstressed syllable of a longer word sits on a downbeat
  COUNT    the dictionary and meter_check disagree on a word's syllables
  UNKNOWN  no stress known for the word; add it to MANUAL in setting.py
  OVER     the line's syllable count exceeds the tune line's note count
           (the four tune lines have 9, 7, 12 and 7 notes)
The tally counts lines with anything but "weak". Stress on paper only: it
does not judge how a line sounds.
"""
import sys
from pathlib import Path

from setting import best_setting


def main() -> None:
    """Print every flagged line and a tally per file."""
    total = bad_total = 0
    for arg in sys.argv[1:]:
        path = Path(arg)
        in_verse, verse, li, lines, bad = False, 0, 0, 0, 0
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
            setting = best_setting(s, li % 4)
            li += 1
            lines += 1
            hard = [f for f in setting.faults if not f.startswith('weak')]
            if hard:
                bad += 1
            if setting.faults:
                print(f'{path.stem} v{verse} line {li}: {s}\n      notes per syllable '
                      f'{setting.groups}; ' + '; '.join(setting.faults), flush=True)
        print(f'== {path.stem}: {bad} of {lines} lines with a hard fault', flush=True)
        total += lines
        bad_total += bad
    print(f'== all: {bad_total} of {total} lines with a hard fault', flush=True)


if __name__ == '__main__':
    main()
