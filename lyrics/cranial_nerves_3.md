# Cranial Nerves 3: Nine to Twelve

Anatomy set, song 3 of 3 (IX glossopharyngeal, X vagus, XI accessory, XII hypoglossal). Grouped by brainstem level,
as OpenEvidence advised 2026-12-30. All four belong to the medulla; the spinal root of XI comes from the
upper cervical cord.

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

    skiffle, washboard and tea-chest bass, brisk strummed acoustic guitar,
    125 BPM, single clear-diction male lead vocal, dry close-mic vocal, one
    syllable per note, vocals every bar, consistent full-band energy

[Verse 1]
Glossopharyngeal is nine
back third of tongue, and throat
The jugular foramen out
and ten is in that boat
Glossopharyngeal: the gag
it feels it, that's its part
The vagus lifts the palate up
so touch each side apart

[Verse 2]
The vagus nerve is number ten
it wanders, long and far
The jugular foramen out
to where the organs are
The vagus lifts the palate up
and gives the voice its sound
The uvula pulls to the good side
a hoarse voice will be found

[Verse 3]
Accessory, eleven, shrugs
and turns the head away
The jugular foramen out
with nine and ten, same way
Accessory lost: shoulder drops
the arm won't lift up high
It's often cut in neck node work
so find the scar nearby

[Verse 4]
The hypoglossal, number twelve
it moves the tongue alone
The hypoglossal's own canal
is how it leaves the bone
The hypoglossal: tongue stuck out
it leans to the weak side
That half is wasted, rippling, thin
medulla, nerve: implied

[End]
