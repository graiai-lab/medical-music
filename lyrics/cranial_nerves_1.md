# Cranial Nerves 1: One to Four

Anatomy set, song 1 of 3 (I olfactory, II optic, III oculomotor, IV trochlear). Grouped by brainstem level,
as OpenEvidence advised 2026-12-30. I and II belong to the forebrain; III and IV leave the midbrain.

Format, set by Grey 2026-12-29: ONE nerve per verse. The nerve's name opens
line 1 and opens line 5 again. Lines 1-4 are the core pass (name, job,
opening in the skull, named in full). Lines 5-8 are the clinical pass
(name, one bedside sign). Either half can be sung alone.

Tune for singing it yourself: Auld Lang Syne (the verse), one pass of the
tune per half verse, the same tune for all twelve nerves. It has one note
per syllable; Amazing Grace, tried first, needs 171 held syllables over the
96 lines and Grey found it forced. Practice sheet: `practice/cranial_nerves.md`, built by
`tool/practice_sheet.py`.

Fit to the tune is checked by `tool/stress_check.py`: every word's main
stress must land on a strong beat of the tune (0 hard faults on Auld Lang
Syne and on Amazing Grace). The superior orbital fissure is sung as "The
fissure of the orbit, high": the full term cannot be put on the beat. A plain syllable count
(`tool/meter_check.py`) is no longer the test for these songs; the opening
lines run to nine syllables and the tune splits a long note for them.

Status: every verse is checked by OpenEvidence in its current wording
(rulings of 2026-12-29 and 2026-12-30 in `oe_closed_log.md`). The Suno
style below is Claude's pick; only song 1's bluegrass line has been
rendered, and that was with the earlier grouping (I to III).

Thirteen lines across the three songs were reworded on 2026-12-30 for
stress (a leading "The", word order, or a plainer name for an opening); no
clinical claim changed, and they were not sent back to OpenEvidence.

Style:

    upbeat bluegrass, banjo-forward, fiddle, 120 BPM, single clear-diction
    male lead vocal, dry close-mic vocal, acoustic guitar, upright bass, one
    syllable per note, vocals every bar, consistent full-band energy

[Verse 1]
Olfactory is number one
the smell nerve, and it goes
through cribriform plate's tiny holes
the roof above the nose
Olfactory can shear right off
from front or back, a blow
No coffee smell, no smoke, no gas
and flavour's first to go

[Verse 2]
The optic nerve is number two
it carries all your sight
The optic canal lets it through
and brings the pupil light
The optic nerve, the swinging light:
the bad eye's pupil grows
It should have shrunk, it opened up
the signal's weak, it shows

[Verse 3]
Oculomotor, number three
moves almost all the eye
The fissure of the orbit, high
is where it passes by
Oculomotor lifts the lid
and pulls the pupil tight
Third palsy: down and out, lid drooped
blown or not: scan tonight

[Verse 4]
The trochlear is number four
superior oblique
The fissure of the orbit, high
down, in: a nose-tip peek
The trochlear out: eye rides high
so stairs are seen as two
They tilt the head the other way
to bring one back in view

[End]
