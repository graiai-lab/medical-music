# Suno pronunciation notes

What Suno actually did with the Lungs lyrics, and what fixed it. Add to this
after every render.

| written | Suno sang | fix that was tried |
|---|---|---|
| bleomycin | mispronounced | `Blee-oh-MY-sin`; if it still breaks, spaces: `BLEE oh MY sin` |
| FiO2 | "Feye-O2" | avoid the abbreviation, or `F.I.O. two` / `eff-eye-oh-two` |
| ILD | "illed" | keep ILD (it is the payload, not filler): `I.L.D.`, fallback `eye-el-dee` |
| gemcitabine | gem-sit-a-bine | `Gem-SITE-uh-been` (blocks the short-i "citrus" reading) |
| atezolizumab / atezo | slurred | `ah-tez-oh`; regenerate two or three times before calling the line too dense |
| HER2 | unverified, may be "her two" / "hertz" | `H.E.R. two`, or reword |
| torsades | "tor-say-ds" | `tor-SAHDS` (cardiac verse 6) |
| DLCO, PFTs, RT | untested | `D.L.C.O.` / `dee-el-see-oh`, "lung function tests", `R.T.` or "radiation" |

Rules learned:
- Every abbreviation is read as a word unless letters are separated. Periods
  with spaces work better than hyphens.
- Capitalised syllables (`SITE`, `MY`) steer the vowel.
- One slurred word in a five-name line is as likely take-to-take variance as a
  real meter problem. Regenerate before rewriting.
- Dropping a syllable to give spelled letters room is a legitimate lever.

## Locked format for the chemo/immunotherapy set (settled in the chat, 2026-09)

Style prompt (positive-only; Suno strips negations entirely rather than
inverting them, tested by Grey with and without "Do not ..." lines, same output):

    folk rock, clear-diction male lead with tight gang-vocal harmonies,
    strummed acoustic guitar and upright bass, driving 130 BPM four-on-the-floor
    kick, one syllable per note, vocals every bar, consistent full-band energy

Suno normalises the prompt into its own description; artist-adjacent words
("British", "revival") get sanded off, mechanical descriptors survive. It adds
"subtle plate reverb" on its own. Exclude Styles is not a separate field in
the mode Grey uses and is not applied.

Meter: common meter 8-6-8-6, rhyme on every 6-syllable line, every 8-syllable
line strictly iambic and ending on a stressed syllable.

Titles: `Drug-Induced [Organ] Toxicity`, numbered if they should sort.

Respellings that worked: blee-oh-MY-sin, gem-SITE-uh-bean, BYOO-sul-fan,
em-TOR, ah-tez-oh; periods for abbreviations (I.L.D., R.T., P.F.T.).

Interlude control: end the lyrics with `[End]` on its own line; fill the
runtime (seven dense verses in ~2 min leaves no room for solos); crop the
intro with Suno's trim tool rather than regenerating.

For cardiac Grey wants the flavour nearer Mumford & Sons, Clumsy Lovers, sea
shanties, Flogging Molly. Artist names do not survive normalisation, so
translate to mechanical descriptors (banjo-forward, stomp-and-clap, call-and-
response gang vocals, accordion/fiddle, 6/8 or driving 4/4).

## Interference between songs (settled in the chat)

Eight songs on one melody means the melody cues eight destinations and the
strongest wins, worst where content overlaps (trastuzumab vs T-DXd,
checkpoints in both). So:
- Same meter every song (so verses stay shufflable), different TUNE and
  different GENRE per organ. Lungs = folk rock, cardiac = celtic punk stomp.
- Never the same drug or the same sentence shape in the same verse number
  across two songs. Checkpoints: lungs 5, cardiac 9. Trastuzumab: cardiac 2,
  T-DXd: lungs 6.
- Each song has its own vocabulary for recurring concepts ("the pressure
  starts to..." was in both and got rewritten out of cardiac).
- Learn them spaced out; do not build all eight in a week.


## Forced alignment (chosen 2026-09-17, measured on a piper-spoken verse)

Three aligners were run on the same 12 s spoken clip of cardiac verse 1
(`audio/test/`), because we KNOW the words: this is forced alignment of a
known text, not transcription.

| aligner | what it is | result on the clip |
|---|---|---|
| torchaudio MMS_FA (`tool/align_mms.py`) | character CTC, no dictionary, takes our lyric text | 44/44 words in order; correct text scores mean 0.93, wrong text mean 0.35 with 70 % of words below 0.5, so the score flags a bad match |
| WhisperX (`tool/align.py`) | transcribes, then wav2vec2-aligns its own transcript; we map heard words back onto ours | onsets within 20 ms median, 58 ms max of MMS_FA; heard 3/44 words differently (Two-fifty, in, decline) |
| Montreal Forced Aligner 3.3.8, cochlea's `mfa_cpu` env, english_us_arpa | dictionary + GMM, what cochlea used for the YouTube captions | 0 unknown words on this clip; onsets median 25 ms, max 137 ms from MMS_FA |

Decision: MMS_FA is the scene's timing source. It takes the lyric as
written, so respellings like "blee-oh-MY-sin" and abbreviations like
"E.F." align as spelled with no dictionary, and its per-word score tells us
where Suno sang something else. WhisperX stays as the "what did Suno
actually sing" detector for the mispronunciation table above. MFA needs
every word in its dictionary (or a G2P model, which is not installed) and
is the one most likely to fail on sung drug names; kept only as a check.
Still unmeasured: all three on a real Suno vocal stem. Re-run the same
comparison the day the first stem lands (`align/test_aligner_comparison.md`).

Manim timing: the scene reads the renderer's clock before every word;
residual error is at most one frame (measured 66 ms at 15 fps preview,
1080p60 renders at 17 ms).

## Exclude Styles A/B (Pro plan, v6, 2026-09-17)

Pro Custom mode has an Exclude field under Advanced Options. First list
tried: instrumental intro/outro, guitar/fiddle/banjo solo, instrumental
break, sustained notes, vocal runs. Grey's report: wordless backing vocals
survived ("oooh-aaah" call-and-response harmonies, not the lyric). Extended
the list with oohs and aahs, wordless vocals, vocalise, vocal pads, ad-libs,
chanting. Next single change if they survive: style line "tight gang-vocal
harmonies" -> "gang vocals singing the lyric in unison". Intro/solo counts
with vs without the field: not yet reported.

Result of the extended exclude list (Grey, same day): lungs better, cardiac
still more filler than wanted, and on BOTH the gang vocals blur the drug
names. Diction is the point, so the next single change is the style line:
"tight gang-vocal harmonies" / "full gang-vocal chorus" replaced with
"single clear-diction male lead vocal, dry close-mic vocal with no backing
vocals" in both songs. Exclude list unchanged. If cardiac filler remains
after that, next single change: 140 -> 130 BPM.

Lungs single-lead render (Grey): diction clearer but beat, rhythm and
enunciation of the gang-vocal version were better overall. Lungs style
REVERTED to the gang-vocal line; the occasional overlapping voices are
accepted. Cardiac keeps the single-lead line until its render is judged.

## First real Suno renders aligned (2026-09-17, Pro, v6, full mixes downloaded as WAV)

Demucs htdemucs vocal stems, separated locally (no Suno credits). Stem vs
full-mix MMS_FA onsets: lungs median 0 ms, max 60 ms over 302 words;
cardiac median 0 ms over 386 words except the final line, where the mix
alignment smears into the outro. So the full mix aligns fine; the stem is
kept for the tail and for WhisperX. Suno's own "Extract Stems" is not
needed for alignment.

MMS_FA scores on sung audio are lower than on speech (lungs stem mean
0.67, cardiac stem 0.48, spoken test 0.93) but every word is placed in
order and frame checks on lungs verse 1 land the circle, underline and
notes on the sung word.

WhisperX on the lungs stem, what it heard vs what we wrote (its transcript
dropped the whole gemcitabine verse, which is why it is not the timing
source):
- tem-sir-OH-li-mus -> "Tanserolimus"; em-TOR -> "toward"
- Trastuzumab deruxtecan -> "Trastazumab Diroxacan"
- "five" (after ah-tez-oh, durva) and "HER2" not heard at all
- ev-er-OH-li-mus, BYOO-sul-fan heard correctly
Grey's own ear is the judge on these; the list says where to listen.

Cardiac stem, WhisperX: the final line IS sung, at 2:31-2:34, as "The heart
block gets done" (the "it" dropped). The zero MMS_FA scores on that line
were the aligner losing confidence at the tail, not a missing line; do not
read a zero-score run as "not sung" without the transcript. Heard
differently, worth Grey's ear:
- ipi-nivo -> "epinephrine" (a clinically confusable mishearing; respell
  or reword: "ipi with nivo")
- Bevacizumab -> "Babasazumab"; dasatinib -> "tacitinib"; Ponatinib ->
  "Potatinib"; lenvatinib -> "lenbatinib"; Capecitabine -> "Capacitabine"
- "Ibrutinib" and "M.I." not heard; lytes -> "lights"; lung -> "long"
- tor-SAHDS heard as "torsades": the respelling works
- E.F. heard as "F" three times: the letters may be running together
Which cardiac style this WAV came from (gang vocal or single lead) is not
recorded; Grey to say.

## Recall log (retrieval practice, lungs)

| date | trial | prior exposure | drugs recalled | missed |
|---|---|---|---|---|
| 2026-09-17 | 1 | 10+ passive listens | gemcitabine, methotrexate, busulfan, "something duroxican" (4/7) | bleomycin (v1), everolimus/temsirolimus (v2), the five checkpoints (v5) |

Inference, one trial only: the two multi-drug verses were both missed.
Same session, verse content: Grey can say nothing about what any verse
says about its drug. Zero content recall after 10+ passive listens of a
56-line song. Racette & Peretz 2007 predicts this for sung unfamiliar text
learned by listening. Next test: ONE verse, lyrics in hand, sung along
five times, then written recall of drug + payload.

## Format decision point (2026-09-17, after zero recall)

Wallace 1994, read via secondary sources: THREE verses of an unfamiliar
ballad, same melody each verse, FIVE listening sessions each followed by
written free recall. Same melody every verse gave the best verbatim recall;
a different melody per verse was worse than speech. So: keep the shared
meter and melody. What differs from Wallace in our set is the count (7 and
9 verses vs 3) and the method (passive listening vs recall after every
hearing). Decision pending Grey's one-verse test: split each organ song
into 3-verse songs, learn one at a time, recall after each play.

## Anatomy turn and the one-nerve-per-verse format (2026-12-29)

Grey on the chemo songs: "Those lyrics never seemed to work well for me. I
don't know if it was the draft, or the lyrics, or the content or what, but
I didn't really like it." The one-verse lungs test was not done. He turned
to anatomy and read the cranial nerves draft (two nerves per verse). His
objections to verse 2: "the fissure" does not say which fissure, and the
lines "When down and out with drooping lid / a wide one means it's pressed"
do not say whether they are about nerve three or four. His rule: start each
description with the name of the nerve, so that if the verse is broken up,
recalling the nerve first brings the rest of the lines.

Format now: one nerve per verse; the name opens line 1 and line 5; the
opening in the skull is named in full in line 3; four songs of three verses
(`lyrics/cranial_nerves_1.md` to `_4.md`). Grey on the first verse written
this way (nerve three): "Feels a little long, but we can try it." If length
is still the complaint after a render, the next single change is four lines
per nerve.

Two lines break the meter rule on purpose, for the full name: "Superior
orbital fissure" (weak ending; eight only with "superior" as three
syllables) and "Internal acoustic meatus" (nine). Styles for songs 2 to 4
(western swing, skiffle, zydeco) are Claude's picks, untried in Suno.

Meter checker fixes the same day: -red words no longer keep a sounded e
(spared was counted as two), -ied words no longer lose a syllable (implied
was counted as one). Lungs, cardiac and gut_liver counts are identical
before and after. Cardiac still shows three lines off meter (verses with
"five-F.U.", "rhythm every time", "Sunitinib and sorafenib"); they were
there before this change and are not touched.

## What the literature says helps (PubMed search, 2026-12-30)

Grey asked whether there is data on which songs or music help people
remember. Searched PubMed by E-utilities: 14 queries, no result set hit its
cap, known positive found (Racette & Peretz 2007, PMID 17645165). Abstracts
read for 14 papers; full text read only for the systematic review, sections
on young adults, melody, rhythm, participation, familiarity, other
variables and conflicting results. Wallace 1994 is not in PubMed (author
and title searches both returned 0); it is read here only through the
review. Not searched: PsycINFO, ERIC, Google Scholar (the review itself
searched PubMed and PsycINFO, 1970-2022).

Derks-Dijkman, Schaefer, Kessels. Neuropsychol Rev 2024;34:455-477 (PMID
37058191, PMC11166747). 37 studies. 28 reported a benefit of sung
presentation on some aspect of memory, 9 none. A vote count, not a
meta-analysis; no pooled effect size.

- Singing along vs listening: every study with active sung rehearsal found
  a benefit on some measure except Racette & Peretz 2007; of the
  listening-only studies, 17 of 25 did.
- Familiar tune: of 8 studies comparing familiar with unfamiliar melody or
  rhythm head to head, 4 favoured familiar, 4 found no difference, none
  favoured unfamiliar.
- Same simple melody repeated across verses: Wallace 1994, as the review
  reports it.
- Rhythm alone helps: Purnell-Webb & Speelman 2008 (PMID 18712216, two
  experiments, 100 each); Derks-Dijkman 2023 (PMID 35924747), where pitch
  and melody cues hurt older adults and rhythm helped both age groups.
- Rate: Kilgour 2000 (PMID 10983443), the sung advantage vanished once
  sung and spoken durations were equal. Ludke 2014 (PMID 23860945, 60
  adults, listen-and-repeat, Hungarian phrases) controlled rate and singing
  still beat speaking and rhythmic speaking.
- Slow start, better retention: Moussard 2014 (PMID 24881953; 7 healthy
  older adults, 8 with mild Alzheimer's), no sung advantage at immediate
  recall, an advantage at 10 minutes. Rainey & Larsen 2002, via the review:
  no effect at first learning, fewer trials to relearn a week later.
- Against: Racette & Peretz 2007, 36 students, an unfamiliar song, fewer
  words recalled when singing than speaking, sung vs spoken presentation
  made no difference. Tamminen 2017 (PMID 26712067), no recall or
  recognition benefit for novel words. Lehmann & Seufert 2018 (PMID
  29375429, 108 students): reading the text beat hearing it sung for
  recall, d = 0.78.
- Voice and backing: one group (Silverman & Schwartzberg, via the review)
  found a male voice with piano or no accompaniment recalled best, and
  added visuals worsened recall.
- Length: Crowther 2020 (PMID 32057265), 493 physiology students rating 10
  songs of 17-54 s; they preferred the shorter ones. Perception, not recall.
- Health education: one controlled trial found, Yilmaz & Polat 2026 (PMID
  42752859), 108 dental students, writing rap songs on peripheral nerve
  anatomy vs conventional teaching, no difference in test scores.
  Cirigliano 2013 (PMID 23110356) is a survey of 10 YouTube songs.
- Genre: nothing found comparing genres or instruments for recall beyond
  the Silverman & Schwartzberg result.

Claude's reading, not sourced: our verses are in common meter, which fits
tunes Grey already knows (Amazing Grace and many hymns). A familiar tune
sung by Grey himself is the format the evidence favours most, and Suno's
tune is unfamiliar by construction. Untested here.

## Three songs of four, one tune, practice sheet (2026-12-30)

Grey pasted OpenEvidence's design advice. Points taken: group the nerves
by brainstem level (I-IV, V-VIII, IX-XII); learn the core half of each
verse first and add the clinical half later; a tune already known; sing it
yourself; speak the words before singing; self-test from memory; quiz out
of order; check the next day, at 1 week, 3 weeks and 2 months. Its tempo
figure (80-100 BPM) is its own estimate.

Its citations checked against PubMed abstracts: 19 looked up, 16 support
the sentence they are attached to. Three do not: Chiang & Rich 2026 (monkey
prefrontal chunking, cited for "about four items"); Haginoya 2026 (police
interview training, cited for "relearning is easier", and it found no
difference in relearning savings); Rajan & Pandit 2022 (interactive module
vs web page, cited for clinical cases). Huffman & Hahn 2017 is not in
PubMed and was not read.

Grey's two objections, and what was done:
- "nerves often group together in a way that doesn't automatically make
  sense", with the eye nerves as his example. Number order stays as the
  spine; cross-cutting groups go on the quiz card as cold questions
  (`practice/cranial_nerves_quiz.md`).
- The three suggested tunes "seem kind of random too... they don't really
  go together". One tune for all twelve: Amazing Grace, one pass per half
  verse. Claude's pick; Wallace 1994 (via the systematic review) supports
  one repeated melody; nothing found tests one tune across twelve verses.

Files: lyrics regrouped into `cranial_nerves_1.md` to `_3.md`, verses
unchanged word for word; `practice/cranial_nerves.md` built by
`tool/practice_sheet.py`. Not verified by ear: how each line sits on the
tune. "Oculomotor" and "Superior orbital fissure" carry their natural
stress against the tune's beat.

### Recall log, cranial nerves

| date | check | group | passes sung before | recalled without the sheet | missed |
|---|---|---|---|---|---|

Grey, first try at the practice sheet (2026-12-30): "Its really hard to
sing to the tune of amazing grace, the syllables don't match easily in my
head, I may need to play it before I can sing it". Read from the note
grid: the tune has more notes than syllables. Its four lines take 9, 7, 12
and 7 notes for 8, 6, 8 and 6 syllables; line 3 holds four syllables over
two notes each. Where those holds fall is learned with the hymn's own
words. `tool/guide_track.py` now builds a guide per verse: the melody
synthesised at 80 BPM with a count-in, the words appearing on their notes,
words that hold over two notes underlined. Built for group 1 (four
videos in `video/renders/`). Not heard by anyone yet; the melody was
written out from its solfege, not checked against a score.

## Stress, not syllable count, was the misfit (2026-12-30)

Grey after playing the guide: "Are you sure you matched syllables? it
still seems pretty forced". Measured with the CMU pronouncing dictionary
(nltk) plus a table for the anatomy words it lacks:

- Syllable counts: the dictionary and our counter disagreed on 2 words in
  96 lines (superior, rippling). Counts were not the problem.
- Stress had never been checked; `meter_check.py` says so in its header.
  Against a strict iambic reading, 22 of 96 lines had a hard fault.
  Allowing the tune's own two-note holds, 12 of 96. The nerve names
  themselves were the offenders: Hypoglossal, Trochlear and Uvula opening
  a line on a stressed syllable where the tune has a pickup; Superior
  orbital fissure, Internal acoustic meatus, Stylomastoid foramen.
- Fix, two parts. `tool/setting.py` now searches every way of sharing a
  tune line's notes among the syllables, lets a long note split for an
  extra syllable, and keeps the placement with each main stress on a
  downbeat. Six lines were reworded (a leading "The", or word order).
  Result: 0 of 96 lines with a hard fault. 20 lines still put an
  unstressed syllable of a long word on a downbeat ("weak"), mostly the
  nerve names.
- `tool/stress_check.py` is the gate for the cranial songs from here on.
  The guide videos for group 1 are rebuilt on the new placement.

Limits: stress on paper, first dictionary pronunciation, one-syllable
words treated as free. Nobody has heard the new placement yet.

## Tune changed to Auld Lang Syne (2026-12-30)

Grey: "The other option is to use a different song". Measured both tunes
with `tool/stress_check.py <tune>` over the 96 lines, after rewording:

| tune | lines with a main stress off the beat | lines with a weak syllable on a beat | syllables held over 2+ notes | long notes split |
|---|---|---|---|---|
| Amazing Grace | 0 | 13 | 168 | 2 |
| Auld Lang Syne (verse) | 0 | 13 | 11 | 13 |

Before this round of rewording Auld Lang Syne had 7 lines with a main
stress off the beat, all of them the lines naming an opening. Those were
reworded to pass on both tunes: "Superior orbital fissure" became "The
fissure of the orbit, high" (4 verses; the full term would not sit on the
beat of a one-note-per-syllable tune); "The stylomastoid is its door";
"Acoustic meatus, inner one"; "The hypoglossal's own canal / is how it
leaves the bone". Thirteen lines reworded in all today, no clinical claim
changed, none re-sent to OpenEvidence.

Auld Lang Syne is the default tune (practice sheet, guides). The tune is
the verse melody, written from its scale degrees, at 96 BPM; a verse takes
44 s against 76 s on Amazing Grace. `tool/guide_track.py` takes the tune
as its first argument. Not heard by anyone yet.
