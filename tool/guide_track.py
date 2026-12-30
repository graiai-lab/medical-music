"""Make a sing-along guide for one verse: the tune played, the words lit on each note.

    venv/bin/python tool/guide_track.py lyrics/cranial_nerves_1.md 3

Writes, for verse 3 of that song:
  audio/guide/<song>_v<N>.wav          the melody alone, synthesised, with a count-in
  align/guide/<song>_v<N>.json         word start and end times on the note grid
  video/scenes/guide/<song>_v<N>.json  underline marks for words stretched over two notes
  video/renders/<song>_v<N>_guide.mp4  the lyric video with the melody under it

The tune is Amazing Grace (New Britain, public domain), in G, one pass per
four lines, so an eight-line verse takes two passes. The times are the note
grid, not a measurement of anybody singing.

Each melody line has more notes than syllables: some syllables are held
over two notes. NOTE_GROUPS says how many notes each syllable takes. A line
with one syllable more than the tune's line gives the extra syllable the
second note of the first two-note syllable.
"""
import json
import math
import struct
import subprocess
import sys
import wave
from pathlib import Path
from typing import Dict, List, Tuple

from meter_check import syllables

ROOT = Path(__file__).resolve().parent.parent
RATE = 44100
BPM = 80
BEAT = 60 / BPM
COUNT_IN_BEATS = 5          # "1 2 3 | 1 2", the tune enters on beat 3
FREQ = {'D4': 293.66, 'E4': 329.63, 'G4': 392.00, 'A4': 440.00, 'B4': 493.88, 'D5': 587.33}
# One pass of the tune: four lines of (pitch, beats).
MELODY: List[List[Tuple[str, float]]] = [
    [('D4', 1), ('G4', 2), ('B4', .5), ('G4', .5), ('B4', 2), ('A4', 1), ('G4', 2), ('E4', 1),
     ('D4', 2)],
    [('D4', 1), ('G4', 2), ('B4', .5), ('G4', .5), ('B4', 2), ('A4', 1), ('D5', 5)],
    [('B4', 1), ('D5', 1.5), ('B4', .5), ('D5', .5), ('B4', .5), ('G4', 2), ('D4', 1),
     ('E4', 1.5), ('G4', .5), ('G4', .5), ('E4', .5), ('D4', 2)],
    [('D4', 1), ('G4', 2), ('B4', .5), ('G4', .5), ('B4', 2), ('A4', 1), ('G4', 5)],
]
# Notes per syllable, as the tune is sung with its own words.
NOTE_GROUPS: List[List[int]] = [
    [1, 1, 2, 1, 1, 1, 1, 1],
    [1, 1, 2, 1, 1, 1],
    [1, 2, 2, 1, 1, 2, 2, 1],
    [1, 1, 2, 1, 1, 1],
]


def read_verse(path: Path, number: int) -> List[str]:
    """Return the eight lines of one verse."""
    lines = path.read_text().splitlines()
    start = lines.index(f'[Verse {number}]')
    verse = lines[start + 1:start + 9]
    assert len(verse) == 8 and all(v.strip() for v in verse), verse
    return verse


def groups_for(line: str, melody_line: int) -> List[int]:
    """Return notes-per-syllable for this lyric line on this line of the tune."""
    want = sum(syllables(w) for w in line.split())
    groups = list(NOTE_GROUPS[melody_line])
    if want == len(groups) + 1:
        i = groups.index(2)
        groups[i:i + 1] = [1, 1]
    assert want == len(groups), f'"{line}": {want} syllables, tune line takes {len(groups)}'
    return groups


def tone(freq: float, seconds: float) -> List[float]:
    """One plucked-sounding note: three harmonics, quick attack, slow decay."""
    n = int(seconds * RATE)
    out = []
    for i in range(n):
        t = i / RATE
        env = min(1.0, t / 0.015) * math.exp(-1.6 * t) * min(1.0, (seconds - t) / 0.03)
        s = (math.sin(2 * math.pi * freq * t) + 0.45 * math.sin(4 * math.pi * freq * t)
             + 0.2 * math.sin(6 * math.pi * freq * t))
        out.append(0.5 * env * s)
    return out


def click() -> List[float]:
    """A short count-in tick, padded to one beat."""
    n = int(BEAT * RATE)
    return [0.4 * math.exp(-60 * i / RATE) * math.sin(2 * math.pi * 1000 * i / RATE)
            for i in range(n)]


def build(verse: List[str]) -> Tuple[List[float], List[Dict], List[Dict]]:
    """Return the audio samples, the word timings and the stretch marks for a verse."""
    samples: List[float] = []
    for _ in range(COUNT_IN_BEATS):
        samples += click()
    clock = COUNT_IN_BEATS * BEAT
    words: List[Dict] = []
    marks: List[Dict] = []
    for li, line in enumerate(verse):
        melody_line = li % 4
        notes = MELODY[melody_line]
        groups = groups_for(line, melody_line)
        # start and end time of each syllable
        spans, k = [], 0
        t = clock
        for g in groups:
            dur = sum(b for _, b in notes[k:k + g]) * BEAT
            spans.append((t, t + dur, g))
            t += dur
            k += g
        for pitch, beats in notes:
            samples += tone(FREQ[pitch], beats * BEAT)
        clock = t
        s = 0
        for w in line.split():
            n = syllables(w)
            mine = spans[s:s + n]
            s += n
            if any(g > 1 for _, _, g in mine):
                marks.append({'i': len(words), 'at': w, 'do': 'underline'})
            words.append({'word': w, 'line': li, 'start': round(mine[0][0], 3),
                          'end': round(min(mine[-1][1], mine[-1][0] + 2 * BEAT), 3)})
    return samples, words, marks


def main() -> None:
    """Build the guide audio, timing, marks and video for one verse."""
    md = Path(sys.argv[1]).resolve()
    number = int(sys.argv[2])
    stem = f'{md.stem}_v{number}'
    verse = read_verse(md, number)
    samples, words, marks = build(verse)

    wav = ROOT / 'audio' / 'guide' / f'{stem}.wav'
    align = ROOT / 'align' / 'guide' / f'{stem}.json'
    annot = ROOT / 'video' / 'scenes' / 'guide' / f'{stem}.json'
    mp4 = ROOT / 'video' / 'renders' / f'{stem}_guide.mp4'
    for p in (wav, align, annot, mp4):
        p.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(wav), 'wb') as fh:
        fh.setnchannels(1)
        fh.setsampwidth(2)
        fh.setframerate(RATE)
        fh.writeframes(b''.join(struct.pack('<h', int(max(-1.0, min(1.0, x)) * 32767))
                                for x in samples))
    align.write_text(json.dumps({
        'source': f'note grid of Amazing Grace at {BPM} BPM; not a measurement of singing',
        'words': words}, indent=1) + '\n')
    annot.write_text(json.dumps(marks, indent=1) + '\n')
    print(f'{stem}: {len(words)} words, {len(marks)} stretched, {len(samples) / RATE:.1f} s',
          flush=True)

    env = {'ALIGN': str(align), 'ANNOT': str(annot)}
    manim = ROOT / 'venv' / 'bin' / 'manim'
    import os
    subprocess.run([str(manim), '-ql', '--disable_caching', 'video/scenes/verse_annotate.py',
                    'VerseAnnotate'], cwd=ROOT, env={**os.environ, **env}, check=True,
                   stdout=subprocess.DEVNULL)
    silent = ROOT / 'media' / 'videos' / 'verse_annotate' / '480p15' / 'VerseAnnotate.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(silent), '-i', str(wav),
                    '-c:v', 'copy', '-c:a', 'aac', str(mp4)], check=True)
    print(f'wrote {mp4}', flush=True)


if __name__ == '__main__':
    main()
