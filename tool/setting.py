"""Set lyric lines to the Amazing Grace note grid, stress on the downbeats.

The tune has more notes than a line has syllables, so some syllables take
two or three notes. For each line this tries every way of sharing the
line's notes among its syllables and keeps the one with the fewest stress
faults:
  CLASH  the main stress of a word of two or more syllables is not on a
         downbeat
  weak   an unstressed syllable of such a word sits on a downbeat
One-syllable words are free. A downbeat note always starts a syllable.
A note of two beats or more may be split in two on the same pitch (one beat,
then the rest), the way a hymn takes an extra syllable; at most two splits a
line, and a setting with fewer splits wins a tie.
Word stress comes from the CMU pronouncing dictionary (nltk), first
pronunciation, with a table for the anatomy words it lacks.

Used by tool/guide_track.py (to place the words) and tool/stress_check.py
(to report what still clashes). It works on paper: nobody's ear is in it.
"""
from itertools import combinations
from typing import Dict, List, NamedTuple, Optional, Tuple

from nltk.corpus import cmudict

from meter_check import syllables

# One pass of the tune (New Britain, public domain), in G: four lines of (pitch, beats).
MELODY: List[List[Tuple[str, float]]] = [
    [('D4', 1), ('G4', 2), ('B4', .5), ('G4', .5), ('B4', 2), ('A4', 1), ('G4', 2), ('E4', 1),
     ('D4', 2)],
    [('D4', 1), ('G4', 2), ('B4', .5), ('G4', .5), ('B4', 2), ('A4', 1), ('D5', 5)],
    [('B4', 1), ('D5', 1.5), ('B4', .5), ('D5', .5), ('B4', .5), ('G4', 2), ('D4', 1),
     ('E4', 1.5), ('G4', .5), ('G4', .5), ('E4', .5), ('D4', 2)],
    [('D4', 1), ('G4', 2), ('B4', .5), ('G4', .5), ('B4', 2), ('A4', 1), ('G4', 5)],
]
# Notes per syllable as the hymn's own words are sung: the tie-break.
DEFAULT_GROUPS: List[List[int]] = [
    [1, 1, 2, 1, 1, 1, 1, 1],
    [1, 1, 2, 1, 1, 1],
    [1, 2, 2, 1, 1, 2, 2, 1],
    [1, 1, 2, 1, 1, 1],
]
MAX_NOTES_PER_SYLLABLE = 3
MAX_SPLITS = 2
# Stress per syllable (1 main, 2 secondary, 0 none) for words CMU lacks or gets
# differently from how the word is said at the bedside.
MANUAL: Dict[str, List[int]] = {
    'oculomotor': [2, 0, 0, 1, 0], 'trochlear': [1, 0, 0], 'cribriform': [1, 0, 2],
    'rotundum': [0, 1, 0], 'ovale': [0, 1, 0], 'abducens': [0, 1, 0],
    'stylomastoid': [2, 0, 1, 0], 'vestibulocochlear': [0, 2, 0, 0, 1, 0, 0],
    'glossopharyngeal': [2, 0, 0, 1, 0, 0], 'hypoglossal': [2, 0, 1, 0],
    'trigeminal': [0, 1, 0, 0], 'meatus': [0, 1, 0], 'foramen': [0, 1, 0],
    'flavour': [1, 0], 'nose-tip': [1, 2], 'rectus': [1, 0], 'vagus': [1, 0],
    'uvula': [1, 0, 0], 'nearby': [2, 1], 'rippling': [1, 0],
}
CMU = cmudict.dict()


class Setting(NamedTuple):
    """How one line sits on the tune."""

    notes: List[Tuple[str, float]]   # the tune line as used, long notes split or not
    groups: List[int]          # notes per syllable
    words: List[Tuple[str, int]]   # (word, syllable count)
    faults: List[str]          # CLASH and weak, in words
    clashes: int


def downbeats(notes: List[Tuple[str, float]]) -> List[int]:
    """Return the indexes of the notes that start a bar; the first note is the pickup."""
    out, beat = [], -notes[0][1]
    for k, (_, beats) in enumerate(notes):
        if k > 0 and abs(beat % 3) < 1e-9:
            out.append(k)
        beat += beats
    return out


def variants(melody_line: int) -> List[Tuple[int, List[Tuple[str, float]]]]:
    """Return (number of splits, notes) for the tune line with zero, one or two long notes split."""
    base = MELODY[melody_line]
    long_notes = [k for k, (_, beats) in enumerate(base) if beats >= 2]
    out = []
    for n in range(0, MAX_SPLITS + 1):
        for chosen in combinations(long_notes, n):
            notes = []
            for k, (pitch, beats) in enumerate(base):
                notes += [(pitch, 1), (pitch, beats - 1)] if k in chosen else [(pitch, beats)]
            out.append((n, notes))
    return out


def stress_of(word: str) -> Optional[List[int]]:
    """Return the stress of each syllable of a word, or None if unknown."""
    w = word.lower().strip(',;:!?—"\'().')
    if w.endswith("'s"):
        w = w[:-2]
    if w in MANUAL:
        return MANUAL[w]
    if w in CMU:
        return [int(p[-1]) for p in CMU[w][0] if p[-1].isdigit()]
    return None


def line_stress(line: str) -> Tuple[List[Tuple[str, int]], List[Optional[int]], List[str]]:
    """Return words with counts, per-syllable stress (None = free), and notes on the words."""
    words, stress, notes = [], [], []
    for word in line.split():
        st = stress_of(word)
        ours = syllables(word)
        if st is None:
            notes.append(f'UNKNOWN {word}')
            st = [None] * ours
        elif len(st) != ours:
            notes.append(f'COUNT {word}: dictionary {len(st)}, counter {ours}')
        if len(st) == 1:
            st = [None]
        words.append((word, len(st)))
        stress += st
    return words, stress, notes


def best_setting(line: str, melody_line: int) -> Setting:
    """Return the sharing of notes among syllables with the fewest stress faults."""
    words, stress, notes_on_words = line_stress(line)
    n_syll = len(stress)
    default = DEFAULT_GROUPS[melody_line]
    best = None
    for splits, notes in variants(melody_line):
        n_notes = len(notes)
        if n_syll > n_notes:
            continue
        strong = set(downbeats(notes))
        for cuts in combinations(range(1, n_notes), n_syll - 1):
            starts = (0,) + cuts
            if not strong <= set(starts):
                continue                      # a downbeat note must start a syllable
            groups = [b - a for a, b in zip(starts, starts[1:] + (n_notes,))]
            if max(groups) > MAX_NOTES_PER_SYLLABLE:
                continue
            clash = sum(1 for k, st in zip(starts, stress) if st == 1 and k not in strong)
            weak = sum(1 for k, st in zip(starts, stress) if st == 0 and k in strong)
            away = 0 if groups == default else 1 + sum(1 for g in groups if g == 3)
            key = (clash, weak, splits, away)
            if best is None or key < best[0]:
                best = (key, groups, starts, notes, strong)
    if best is None:
        most = max(len(n) for _, n in variants(melody_line))
        return Setting([], [], words,
                       notes_on_words + [f'OVER: {n_syll} syllables, {most} notes at most'], 99)
    (clash, _, _, _), groups, starts, notes, strong = best
    faults, k = list(notes_on_words), 0
    for word, count in words:
        for j in range(count):
            st, at = stress[k], starts[k]
            if st == 1 and at not in strong:
                faults.append(f'CLASH {word}: main stress off the downbeat')
            if st == 0 and at in strong:
                faults.append(f'weak {word}: unstressed syllable {j + 1} on a downbeat')
            k += 1
    return Setting(notes, groups, words, faults, clash)
