"""Build the sing-it-yourself practice sheet from the cranial nerve lyrics.

    python3 tool/practice_sheet.py

Reads lyrics/cranial_nerves_1.md to _3.md and writes
practice/cranial_nerves.md: each nerve as a core half (lines 1-4) and a
clinical half (lines 5-8), grouped as the songs are. The lyrics files stay
the record; rerun this after any lyric change. It stops if a song does not
hold four verses of eight lines, or if the nerves are out of order.
"""
import re
from pathlib import Path
from typing import List

ROOT = Path(__file__).resolve().parent.parent
LYRICS = ROOT / 'lyrics'
OUT = ROOT / 'practice' / 'cranial_nerves.md'
TUNE = 'Auld Lang Syne (the verse)'
NUMERALS = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII']
# A word that must appear in line 1 of each verse, in order: proof the files are in order.
NAMES = ['Olfactory', 'optic', 'Oculomotor', 'trochlear', 'Trigeminal', 'Abducens',
         'facial', 'Vestibulocochlear', 'Glossopharyngeal', 'vagus', 'Accessory',
         'Hypoglossal']
LEVELS = ['Forebrain (I, II) and midbrain (III, IV)', 'Pons', 'Medulla']


def read_verses(path: Path) -> List[List[str]]:
    """Return the verses of one song, each as its eight lines."""
    blocks = re.findall(r'\[Verse \d+\]\n((?:.+\n){8})', path.read_text())
    return [b.splitlines() for b in blocks]


def main() -> None:
    """Write the practice sheet."""
    out = [
        '# Cranial nerves: practice sheet',
        '',
        'Built by `tool/practice_sheet.py` from `lyrics/cranial_nerves_*.md`. Do not',
        'edit by hand.',
        '',
        f'Tune: {TUNE}. One pass of the tune carries four lines, which is half a',
        'verse. The same tune serves all twelve nerves.',
        '',
        '| Step | What to do |',
        '|---|---|',
        '| 1 | Read the four core lines aloud, spoken, twice. |',
        '| 2 | Sing them to the tune with the sheet in hand. |',
        '| 3 | Cover the sheet and sing them from memory. |',
        '| 4 | Next nerve. Finish a group of four before starting another group. |',
        '| 5 | Add the clinical lines only when the core lines of that group come without the sheet. |',
        '| 6 | After every session, write down what you recall and tell Claude; it goes in the recall log. |',
        '',
        '| Check | When |',
        '|---|---|',
        '| 1 | the next day |',
        '| 2 | 1 week |',
        '| 3 | 3 weeks |',
        '| 4 | 2 months |',
        '',
        'Out-of-order questions and the exceptions: `practice/cranial_nerves_quiz.md`.',
        '',
    ]
    n = 0
    for song in (1, 2, 3):
        verses = read_verses(LYRICS / f'cranial_nerves_{song}.md')
        assert len(verses) == 4, f'song {song}: {len(verses)} verses, want 4'
        first, last = NUMERALS[n], NUMERALS[n + 3]
        out += [f'## Group {song}: {first} to {last}. {LEVELS[song - 1]}', '']
        for lines in verses:
            assert NAMES[n].lower() in lines[0].lower(), f'{NUMERALS[n]}: line 1 is "{lines[0]}"'
            out += [f'### {NUMERALS[n]}', '', 'Core:', '']
            out += [f'> {line}  ' for line in lines[:4]]
            out += ['', 'Clinical:', '']
            out += [f'> {line}  ' for line in lines[4:]]
            out += ['']
            n += 1
    assert n == 12, f'{n} nerves, want 12'
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text('\n'.join(out))
    print(f'wrote {OUT.relative_to(ROOT)}: {n} nerves', flush=True)


if __name__ == '__main__':
    main()
