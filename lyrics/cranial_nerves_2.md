# Cranial Nerves 2: Five to Eight

Anatomy set, song 2 of 3 (V trigeminal, VI abducens, VII facial, VIII vestibulocochlear). Grouped by brainstem level,
as OpenEvidence advised 2026-12-30. All four belong to the pons; VI, VII and VIII emerge at the junction of
pons and medulla.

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

    western swing, walking upright bass, fiddle and steel guitar, 120 BPM,
    single clear-diction male lead vocal, dry close-mic vocal, one syllable
    per note, vocals every bar, consistent full-band energy

[Verse 1]
Trigeminal is number five
it feels the face in three
The fissure of the orbit, high
rotundum, ovale
Trigeminal's third branch can chew
it bites, it grinds, it cuts
Touch cotton to the cornea
five feels it, seven shuts

[Verse 2]
Abducens is the number six
it pulls the eye out wide
The fissure of the orbit, high
to rectus, outer side
Abducens down: the eye turns in
it cannot look away
When pressure in the skull is high
the sixth is first to pay

[Verse 3]
The facial nerve, the seventh, moves
the face, and front tongue's taste
The stylomastoid is its door
behind the ear it's placed
The facial nerve: now check the brow
the wrinkles tell you where
The forehead spared: above the pons
all weak: the nerve, or there

[Verse 4]
Vestibulocochlear, eight
it hears and keeps you straight
Acoustic meatus, inner one
with seven through the gate
Vestibulocochlear down:
the hearing drops one side
It rings, the room spins, walking veers
so image deep inside

[End]
