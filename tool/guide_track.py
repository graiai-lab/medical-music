"""Make a sing-along guide for one verse: the tune played, the words lit on each note.

    venv/bin/python tool/guide_track.py <tune> lyrics/cranial_nerves_1.md 3

<tune> is a key of TUNES in tool/setting.py. Writes, for verse 3 of that song:
  audio/guide/<song>_v<N>_<tune>.wav          the melody alone, synthesised, with a count-in
  align/guide/<song>_v<N>_<tune>.json         word start and end times on the note grid
  video/scenes/guide/<song>_v<N>_<tune>.json  underline marks for words held over two notes
  video/renders/<song>_v<N>_<tune>.mp4        the lyric video with the melody under it

One pass of the tune carries four lines, so an eight-line verse takes two
passes. The times are the note grid, not a measurement of anybody singing.
tool/setting.py picks, for every line, the placement that puts each word's
main stress on a strong beat; this script plays and shows that placement.
"""
import json
import math
import struct
import subprocess
import sys
import wave
from pathlib import Path
from typing import Dict, List, Tuple

from setting import FREQ, TUNES, best_setting

ROOT = Path(__file__).resolve().parent.parent
RATE = 44100
BPM = {'amazing_grace': 80, 'auld_lang_syne': 96}


def read_verse(path: Path, number: int) -> List[str]:
    """Return the eight lines of one verse."""
    lines = path.read_text().splitlines()
    start = lines.index(f'[Verse {number}]')
    verse = lines[start + 1:start + 9]
    assert len(verse) == 8 and all(v.strip() for v in verse), verse
    return verse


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


def click(beat: float) -> List[float]:
    """A short count-in tick, padded to one beat."""
    n = int(beat * RATE)
    return [0.4 * math.exp(-60 * i / RATE) * math.sin(2 * math.pi * 1000 * i / RATE)
            for i in range(n)]


def build(verse: List[str], tune_name: str) -> Tuple[List[float], List[Dict], List[Dict]]:
    """Return the audio samples, the word timings and the hold marks for a verse."""
    tune = TUNES[tune_name]
    beat = 60 / BPM[tune_name]
    count_in = 2 * tune.beats_per_bar - 1       # one bar, then up to the pickup
    samples: List[float] = []
    for _ in range(count_in):
        samples += click(beat)
    clock = count_in * beat
    words: List[Dict] = []
    marks: List[Dict] = []
    for li, line in enumerate(verse):
        setting = best_setting(line, li % 4, tune_name)
        assert setting.groups, f'"{line}": {setting.faults}'
        notes, groups = setting.notes, setting.groups
        # start and end time of each syllable
        spans, k = [], 0
        t = clock
        for g in groups:
            dur = sum(b for _, b in notes[k:k + g]) * beat
            spans.append((t, t + dur, g))
            t += dur
            k += g
        for pitch, beats in notes:
            samples += tone(FREQ[pitch], beats * beat)
        clock = t
        s = 0
        for w, n in setting.words:
            mine = spans[s:s + n]
            s += n
            if any(g > 1 for _, _, g in mine):
                marks.append({'i': len(words), 'at': w, 'do': 'underline'})
            words.append({'word': w, 'line': li, 'start': round(mine[0][0], 3),
                          'end': round(min(mine[-1][1], mine[-1][0] + 2 * beat), 3)})
    return samples, words, marks


def main() -> None:
    """Build the guide audio, timing, marks and video for one verse."""
    tune_name = sys.argv[1]
    md = Path(sys.argv[2]).resolve()
    number = int(sys.argv[3])
    stem = f'{md.stem}_v{number}_{tune_name}'
    verse = read_verse(md, number)
    samples, words, marks = build(verse, tune_name)

    wav = ROOT / 'audio' / 'guide' / f'{stem}.wav'
    align = ROOT / 'align' / 'guide' / f'{stem}.json'
    annot = ROOT / 'video' / 'scenes' / 'guide' / f'{stem}.json'
    mp4 = ROOT / 'video' / 'renders' / f'{stem}.mp4'
    for p in (wav, align, annot, mp4):
        p.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(wav), 'wb') as fh:
        fh.setnchannels(1)
        fh.setsampwidth(2)
        fh.setframerate(RATE)
        fh.writeframes(b''.join(struct.pack('<h', int(max(-1.0, min(1.0, x)) * 32767))
                                for x in samples))
    align.write_text(json.dumps({
        'source': f'note grid of {TUNES[tune_name].title} at {BPM[tune_name]} BPM; '
                  'not a measurement of singing',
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
