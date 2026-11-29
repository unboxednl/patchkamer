# MUSIC-THEORY_EN.md: music theory for Patchkamer

*Nederlandse versie (brontekst, leidend bij verschil): [MUSIC-THEORY.md](MUSIC-THEORY.md).*

This file is for AI agents that compose songs for Patchkamer. It is not written for people. It belongs with [AGENTS.md](AGENTS.md) in this folder (the entry point, in Dutch); read that first. Here you find the theory you need, translated into the values Patchkamer uses: MIDI note numbers, sixteenth steps, velocity 0 to 1 and bars. The style guides in [styles/](styles/README.md) (Dutch; English versions follow) build on this.

You cannot listen. So everything below is meant to add up on paper: intervals, note numbers, counting. Whether something sounds beautiful is not something you can test; stick to the rules and to the patterns from the style guides.

## Contents

1. [Notes and note numbers](#1-notes-and-note-numbers)
2. [Scales and modes](#2-scales-and-modes)
3. [Chords, inversions and voicings](#3-chords-inversions-and-voicings)
4. [Chord progressions](#4-chord-progressions)
5. [Functional harmony and cadences](#5-functional-harmony-and-cadences)
6. [Melody](#6-melody)
7. [Rhythm](#7-rhythm)
8. [Dynamics and articulation](#8-dynamics-and-articulation)
9. [Song structure and bar lengths](#9-song-structure-and-bar-lengths)
10. [Arranging](#10-arranging)
11. [Mixing basics](#11-mixing-basics)
12. [Converting to Patchkamer](#12-converting-to-patchkamer)
13. [Checklist](#13-checklist)

## 1. Notes and note numbers

Patchkamer uses MIDI note numbers (0 to 127). **60 is C4** (middle C); that is how the sequencer AGENTS.md files state it. An octave is 12 semitones, so C3 = 48, C2 = 36, C5 = 72.

| Note | C | C#/Db | D | D#/Eb | E | F | F#/Gb | G | G#/Ab | A | A#/Bb | B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Semitones above C | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| Octave 2 (bass range) | 36 | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 |
| Octave 3 | 48 | 49 | 50 | 51 | 52 | 53 | 54 | 55 | 56 | 57 | 58 | 59 |
| Octave 4 | 60 | 61 | 62 | 63 | 64 | 65 | 66 | 67 | 68 | 69 | 70 | 71 |
| Octave 5 | 72 | 73 | 74 | 75 | 76 | 77 | 78 | 79 | 80 | 81 | 82 | 83 |

Formula: note number = 12 × (octave + 1) + semitones above C. A4 = 12 × 5 + 9 = 69. A2 = 12 × 3 + 9 = 45. E1 = 12 × 2 + 4 = 28.

**Ranges per role** (guideline, not law):

| Role | Note range | Remark |
|---|---|---|
| Sub and bass | 28 to 55 (E1 to G3) | Below 36 (C2) mainly root notes; no chords |
| Chords and pads | 48 to 79 (C3 to G5) | Keep the lowest note of a chord above 48, otherwise it turns muddy |
| Lead and melody | 60 to 91 (C4 to G6) | A melody of at most two octaves sounds singable |
| Arpeggio and pluck | 60 to 84 | Often two to three octaves of the chord notes |
| Drums (note number of the sound) | 36 to 51 | See [section 12](#12-converting-to-patchkamer) |

Intervals in semitones: minor second 1, major second 2, minor third 3, major third 4, fourth 5, tritone 6, fifth 7, minor sixth 8, major sixth 9, minor seventh 10, major seventh 11, octave 12.

## 2. Scales and modes

A scale is a series of distances in semitones that together fill an octave (12). The table uses **C** as its root (60 = C4), so you have the note numbers straight away. For another root you shift all numbers by the same amount (to D: +2; to A3 as root: 57 instead of 60, so −3, or +9 from C3 = 48; see the A minor rule below).

| Scale | Distances (semitones) | Notes in C (MIDI from 60) | Character |
|---|---|---|---|
| Major (Ionian) | 2-2-1-2-2-2-1 | C D E F G A B = 60 62 64 65 67 69 71 | open, cheerful, stable |
| Natural minor (Aeolian) | 2-1-2-2-1-2-2 | C D Eb F G Ab Bb = 60 62 63 65 67 68 70 | dark, serious, the default for a lot of dance music |
| Dorian | 2-1-2-2-2-1-2 | C D Eb F G A Bb = 60 62 63 65 67 69 70 | minor with a bright major sixth; funk, jazz, house |
| Phrygian | 1-2-2-2-1-2-2 | C Db Eb F G Ab Bb = 60 61 63 65 67 68 70 | dark, menacing because of the minor second |
| Lydian | 2-2-2-1-2-2-1 | C D E F# G A B = 60 62 64 66 67 69 71 | floating, cinematic, hopeful |
| Mixolydian | 2-2-1-2-2-1-2 | C D E F G A Bb = 60 62 64 65 67 69 70 | major with a minor seventh; funk, blues, rock |
| Locrian | 1-2-2-1-2-2-2 | C Db Eb F Gb Ab Bb = 60 61 63 65 66 68 70 | unstable (diminished fifth); rarely used as a root |
| Harmonic minor | 2-1-2-2-1-3-1 | C D Eb F G Ab B = 60 62 63 65 67 68 71 | minor with a leading tone (major seventh); tension, drama |
| Melodic minor (ascending) | 2-1-2-2-2-2-1 | C D Eb F G A B = 60 62 63 65 67 69 71 | jazz, smooth going up |
| Minor pentatonic | 3-2-2-3-2 | C Eb F G Bb = 60 63 65 67 70 | five notes, no friction; riffs, leads |
| Major pentatonic | 2-2-3-2-3 | C D E G A = 60 62 64 67 69 | five notes, open and melodic |
| Blues | 3-2-1-1-3-2 | C Eb F Gb G Bb = 60 63 65 66 67 70 | minor pentatonic plus the "blue note" (tritone) |
| Whole tone | 2-2-2-2-2-2 | C D E F# G# A# = 60 62 64 66 68 70 | floating, without any sense of a root |
| Japanese (as Wanderer defines it) | 1-4-2-1-4 | C Db F G Ab = 60 61 65 67 68 | five notes with a minor second |

Check: every row adds up to 12. The names `minor`, `major`, `dorian`, `phrygian`, `lydian`, `mixolydian`, `harmonic minor`, `minor pentatonic`, `major pentatonic`, `blues`, `whole tone` and `japanese` are the values of the `scale` field in [Wanderer](../devices/sequencers/Wanderer/AGENTS.md).

**Relative keys.** C major and A minor use the same notes (no sharps or flats). A minor (natural) with A3 = 57 as its root: A B C D E F G = 57 59 60 62 64 65 67. A minor is therefore C major with the root a minor third (3 semitones) lower.

**Scale degree.** Degree 1 is the root, degree 5 the fifth. Roman numerals (I to VII) are the degree a chord stands on. In Wanderer, `deg` is a scale degree relative to `root` (0 = the root), not a note number.

**Choosing.** One key per song is enough. If you want contrast, use a modulation of a minor third or major second upward for the last chorus (+2 or +3 semitones), or switch from major to the parallel minor (same root, different scale).

## 3. Chords, inversions and voicings

A chord consists of stacked thirds. Distances from the root in semitones:

| Chord | Distances | Example on C (60) | On C3 (48) |
|---|---|---|---|
| Major | 0 4 7 | 60 64 67 | 48 52 55 |
| Minor | 0 3 7 | 60 63 67 | 48 51 55 |
| Diminished | 0 3 6 | 60 63 66 | 48 51 54 |
| Augmented | 0 4 8 | 60 64 68 | 48 52 56 |
| Sus2 | 0 2 7 | 60 62 67 | 48 50 55 |
| Sus4 | 0 5 7 | 60 65 67 | 48 53 55 |
| Fifth chord (power chord) | 0 7 | 60 67 | 48 55 |
| Major 7 | 0 4 7 11 | 60 64 67 71 | 48 52 55 59 |
| Dominant 7 | 0 4 7 10 | 60 64 67 70 | 48 52 55 58 |
| Minor 7 | 0 3 7 10 | 60 63 67 70 | 48 51 55 58 |
| Half-diminished 7 | 0 3 6 10 | 60 63 66 70 | 48 51 54 58 |
| Minor 9 | 0 3 7 10 14 | 60 63 67 70 74 | 48 51 55 58 62 |
| Major 9 | 0 4 7 11 14 | 60 64 67 71 74 | 48 52 55 59 62 |
| Add9 | 0 4 7 14 | 60 64 67 74 | 48 52 55 62 |

**Chords in the key** (diatonic). In C major from C3 = 48 (all notes from the scale C D E F G A B):

| Degree | Chord | Notes | MIDI |
|---|---|---|---|
| I | C (maj) | C E G | 48 52 55 |
| ii | Dm | D F A | 50 53 57 |
| iii | Em | E G B | 52 55 59 |
| IV | F | F A C | 53 57 60 |
| V | G | G B D | 55 59 62 |
| vi | Am | A C E | 57 60 64 |
| vii° | Bdim | B D F | 59 62 65 |

With four notes: Cmaj7 = 48 52 55 59, Dm7 = 50 53 57 60, Em7 = 52 55 59 62, Fmaj7 = 53 57 60 64, G7 = 55 59 62 65, Am7 = 57 60 64 67.

**A minor** (natural, notes A B C D E F G; root positions around A3 = 57):

| Degree | Chord | Notes | MIDI |
|---|---|---|---|
| i | Am | A C E | 57 60 64 |
| ii° | Bdim | B D F | 59 62 65 |
| III | C | C E G | 60 64 67 |
| iv | Dm | D F A | 62 65 69 |
| v | Em | E G B | 64 67 71 |
| VI | F | F A C | 65 69 72 |
| VII | G | G B D | 67 71 74 |

In a minor song the dominant is often made major (E = E G# B = 64 68 71, also E7 = 64 68 71 74) from the harmonic minor. That gives you a strong cadence (section 5). Note: that G# (68) is not in the natural scale.

**Inversions.** Move the lowest note up an octave (12).

| Inversion | C major | Name |
|---|---|---|
| Root position | 60 64 67 | Root at the bottom |
| 1st inversion | 64 67 72 | Third at the bottom |
| 2nd inversion | 67 72 76 | Fifth at the bottom |

This is exactly what the `inversion` field of [Chord Sequencer](../devices/sequencers/ChordSequencer/AGENTS.md) does: that many times the lowest note goes up an octave (0 to 3).

**Voicing** is how you spread the notes across the range.
- **Close voicing**: all notes within one octave (60 64 67). Compact, for stabs and piano-like work.
- **Open voicing**: the root an octave lower, or the fifth left out and placed higher (48 55 64 = C, G, E). Fuller, for pads.
- **Voice leading**: at every chord change, pick the inversion that makes the notes jump the least. From C (60 64 67) to F: take 60 65 69 (F in 2nd inversion) instead of 65 69 72; the C stays put and the other two move up a step. That sounds smoother than every chord in root position.
- Keep the lowest note of a chord at 48 or higher when a bass is playing too; let the bass play only the root or the fifth.
- More than 4 notes at once on a single synth is rarely needed; the chord synths are polyphonic (see the README of the [synths](../devices/synths/README.md)).

## 4. Chord progressions

Roman numerals are key-independent. Below, per progression, concrete chords in **C major** and in **A minor**, with MIDI notes (octave 3, root positions; for minor the chords around A3). Each chord lasts one bar or two bars by default.

### Major

| Progression | Numerals | In C major | MIDI per chord | Use |
|---|---|---|---|---|
| Pop four | I V vi IV | C G Am F | 48 52 55 / 55 59 62 / 57 60 64 / 53 57 60 | pop, choruses, trance |
| Doo-wop | I vi IV V | C Am F G | 48 52 55 / 57 60 64 / 53 57 60 / 55 59 62 | ballad, retro |
| Classic | I IV V I | C F G C | 48 52 55 / 53 57 60 / 55 59 62 / 48 52 55 | simplicity, funk, rock |
| Jazz ii-V-I | ii7 V7 Imaj7 | Dm7 G7 Cmaj7 | 50 53 57 60 / 55 59 62 65 / 48 52 55 59 | jazz, soul |
| Mixolydian | I bVII IV I | C Bb F C | 48 52 55 / 46 50 53 / 53 57 60 / 48 52 55 | funk, rock |
| Gospel vamp | I IV | C F | 48 52 55 / 53 57 60 | house, disco (two chords) |
| Twelve-bar blues | I I I I IV IV I I V IV I V | C7 F7 G7 | 48 52 55 58 / 53 57 60 63 / 55 59 62 65 | blues (see [jazz-blues](styles/jazz-blues.md)) |

### Minor

| Progression | Numerals | In A minor | MIDI per chord | Use |
|---|---|---|---|---|
| Epic minor | i VI III VII | Am F C G | 57 60 64 / 53 57 60 / 48 52 55 / 55 59 62 | film, trance, synthwave |
| Sad | i VII VI VII | Am G F G | 57 60 64 / 55 59 62 / 53 57 60 / 55 59 62 | techno melody, synthwave |
| Andalusian | i VII VI V | Am G F E | 57 60 64 / 55 59 62 / 53 57 60 / 52 56 59 | drama, latin |
| Classic minor | i iv V i | Am Dm E Am | 57 60 64 / 50 53 57 / 52 56 59 / 57 60 64 | ballad, classical (E with G#) |
| Vamp | i VII | Am G | 57 60 64 / 55 59 62 | techno, dub |
| Minor four | i iv v iv | Am Dm Em Dm | 57 60 64 / 50 53 57 / 52 55 59 / 50 53 57 | dark dance music |
| Jazz minor | iiø7 V7 i7 | Bm7b5 E7 Am7 | 47 50 53 57 / 52 56 59 62 / 57 60 64 67 | jazz |

In this table the chords lie in octave 3 and lower (Am = 57 60 64 and so on), which works well on almost any synth for minor; for a low bass you use the root two octaves lower (A1 = 33, A2 = 45).

### Progressions with Chord Sequencer

[Chord Sequencer](../devices/sequencers/ChordSequencer/AGENTS.md) shifts the root per bar with `progression` (four numbers in semitones); the **chord type is fixed per track**. So you have to choose type and progression together:

- `minor` with `progression: [0,-4,-9,-2]` (i, bVI, bIII, bVII from Am) gives Am, Fm, Em, Gm: only the first one is right here. So for the epic minor cycle (Am F C G) use `fifth` or `sus` (no third) so every chord fits the scale, **or** write the chords out with `mode: "notes"`.
- `minor` with `[0,5,7,5]` gives i iv v iv: fits natural minor exactly.
- `major` with `[0,5,7,5]` gives I IV V IV.
- A note number in `progression` is a distance: bVII from the root is −2 (or +10), IV is +5, V is +7, VI (minor) is −4 or +8.

For chords with a changing type per bar (Am F C G) the safest route is: a [Pattern Tracker](../devices/sequencers/PatternTracker/AGENTS.md), [Pattern Playlist](../devices/sequencers/PatternPlaylist/AGENTS.md) or [Clip Arranger](../devices/sequencers/ClipArranger/AGENTS.md) track in which you write the chords out as `notes: [57,60,64]`, or a Step Sequencer per chord note.

## 5. Functional harmony and cadences

Chords have a function in the key:

| Function | Degree(s) | Role |
|---|---|---|
| Tonic (rest) | I, vi (major); i, III (minor) | home; this is where you start and end |
| Subdominant (leaving) | IV, ii (major); iv, VI (minor) | movement, preparation |
| Dominant (tension) | V, vii° (major); V or v, VII (minor) | wants to go back to the tonic |

**Tension and release.** A song lives on the alternation: tonic (rest) → subdominant (away) → dominant (tension) → tonic (release). Dissonances (minor second, tritone, sevenths) ask to be resolved to a consonant chord, usually one step lower or higher.

**Cadences** (closes):

| Cadence | Numerals | In C major | Effect |
|---|---|---|---|
| Authentic (perfect) | V → I | G → C (55 59 62 → 48 52 55) | definitive, the end of a sentence |
| Plagal | IV → I | F → C (53 57 60 → 48 52 55) | soft, church-like; ends calmly |
| Half cadence | ... → V | F → G | open ending, asks for a continuation (the end of a first phrase) |
| Interrupted (deceptive) | V → vi | G → Am | surprise; postpones the ending |
| Phrygian half | iv6 → V (minor) | Dm → E | dramatic in minor |

**Leading tone.** The seventh degree, a semitone below the root (B = 59 or 71 to C), pulls towards the tonic. That is why the dominant in minor is often major (E with G#).

**Building tension without a chord change.** Add a seventh or a sus chord, let the bass carry on on the root (pedal note, "drone"), rise in velocity or raise the filter frequency. This is what a lot of dance music does: the harmony stays put and the tension sits in sound and rhythm.

**Recurring cycle.** Pop and dance usually use 4 chords lasting 1 or 2 bars each, so a cycle of 4 or 8 bars. That fits the building blocks of section 9 (8, 16 or 32 bars).

## 6. Melody

- **Motif.** A short core of 2 to 8 notes (1 to 2 beats up to a bar) with a recognisable rhythm. You recognise the rhythm more than the pitches.
- **Repetition.** Repeat the motif at least twice. Repetition makes listeners know it; without repetition it sounds like randomness.
- **Variation.** On repetition, change one thing: the last note, the octave, the length, a pitch one degree up (sequence), or the rhythm with an extra note. Never change everything at once.
- **Call and response.** A question (ending high or open, often on the fifth or the third) is followed by an answer (ending calmly on the root). Together four bars: two question, two answer.
- **Arc of tension.** Start lower, rise to a high point around 2/3 of the sentence, fall to a resting point. The highest point comes once per phrase.
- **Chord notes on strong beats.** Put the root, third or fifth of the current chord on beats 1 and 3 (step 0 and 8 of a bar); scale notes and passing notes on the beats in between. That avoids friction with the harmony. Wanderer does this via `chord`.
- **Leaps and steps.** Steps (1 or 2 semitones) are singable; a leap (a fourth or larger) is an accent and is best followed by a step back in the other direction.
- **Rest.** Leave room: a lead that plays 60 percent of the steps sounds calmer and more professional than 100 percent. Density per style is in the style guides.
- **Phrase length.** Phrases last 2 or 4 bars; with a short rest at the end the listener gets to breathe.
- **Octave.** A melody that rises an octave at the chorus sounds like a lift.

Example, a motif of eight steps in A minor pentatonic (A3 = 57; notes 57 60 62 64 67), on a 1/16 grid, vel 0.7 to 1:

```
step:   0   1   2   3   4   5   6   7   8 ... 15
note:  64   -  64  67   -  64  62   -  60  ...
vel:   0.9  .  0.6 0.8  .  0.6 0.7  .  0.8
```

Repeat it, and in the second half let the last note fall from 62 to 57 (A3): that is a variation with a close.

## 7. Rhythm

**Bar and beat.** 4/4 is the standard: 4 beats per bar, a beat = a quarter note, 16 sixteenth notes per bar. Patchkamer counts in sixteenths: **step 0 to 15 per bar**.

| Step | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Count | 1 | e | and | a | 2 | e | and | a | 3 | e | and | a | 4 | e | and | a |
| Weight | strong | weak | medium | weak | medium | weak | medium | weak | strong | weak | medium | weak | medium | weak | medium | weak |

- **Downbeat** = step 0, 4, 8, 12 (the beats). **Offbeat** = step 2, 6, 10, 14 (the "and", the eighths between the beats).
- **Backbeat** = beats 2 and 4 = step 4 and 12 (snare, clap).
- Other time signatures: 3/4 = 12 sixteenths per bar, 6/8 = 12 sixteenths (two groups of three eighths), 5/4 = 20, 7/8 = 14. The Patchkamer clock keeps counting in 16 sixteenths per bar; for another time signature you set pattern lengths to 12, 14 or 20 steps (see section 12).

**Subdivisions.** 1/4 (the beat), 1/8 (two per beat), 1/16 (four per beat), 1/32 (eight per beat), 1/64 (sixteen per beat). Triplets: 1/8 triplet (three per beat) and 1/16 triplet (six per beat). The `div` field of Wanderer and Euclidean Rhythms and `rate` of Scale Arpeggiator know these grids.

**Swing.** The second sixteenth of every pair (step 1, 3, 5, ...) comes later. Patchkamer: `swing` of the host (0 to 0.5) moves every odd sixteenth back, as a fraction of a sixteenth. So 0 is straight, about 0.33 is a triplet swing (the odd step falls on 2/3 of the pair), 0.5 is a hard shuffle (3:1). The default value of the host is 0.08.

| Swing | Feel |
|---|---|
| 0 | straight (techno, trance, chiptune) |
| 0.08 | barely audible (host default) |
| 0.15 to 0.25 | human, hip-hop, house, funk |
| 0.3 to 0.35 | triplet swing, jazz, shuffle |
| 0.5 | hard shuffle |

**Syncopation.** An emphasis on a weak spot, or a note on an offbeat that holds over the next beat. Example `x..x..x.` (3 + 3 + 2 over eight sixteenths, tresillo): hits on step 0, 3, 6.

**Polyrhythm and polymeter.** Two patterns with different lengths running at the same time. A pattern of 12 steps against one of 16 only lines up again after 48 steps (3 bars). A length of 5 or 7 steps against 16 gives an evolving pattern (the cycle is 80 and 112 steps respectively). Use it sparingly, on one layer.

**Euclidean rhythms.** Spread `p` hits as evenly as possible over `s` steps; according to the formula in [Euclidean Rhythms](../devices/sequencers/EuclideanRhythms/AGENTS.md), hit `i` sounds when `(i × p) mod s < p`:

| Hits / steps | Pattern (x = hit) | Occurs as |
|---|---|---|
| 4 / 16 | `x...x...x...x...` | four on the floor |
| 3 / 8 | `x..x..x.` | tresillo |
| 5 / 8 | `x.x.xx.x` | cinquillo-like |
| 5 / 16 | `x...x..x..x..x..` | broken kick pattern |
| 7 / 16 | `x..x.x.x..x.x.x.` | busy hat |
| 9 / 16 | `x.x.x.x.xx.x.x.x` | rolling hat |
| 2 / 16 with `rot` 4 | `....x.......x...` | backbeat (step 4 and 12) |

**Reading rule for drum grids in the style guides.** A pattern of 16 characters is one bar in 1/16:

| Character | Meaning | Velocity |
|---|---|---|
| `X` | strong (accent) | 0.95 to 1 |
| `x` | normal | 0.7 to 0.85 |
| `o` | weak | 0.45 to 0.6 |
| `g` | ghost note | 0.25 to 0.4 |
| `.` | rest | no note |

## 8. Dynamics and articulation

**Velocity.** In Patchkamer, velocity is a number from 0 to 1 (not 0 to 127). Never use 0 for a note that has to sound, and nothing above 1. Guideline, as the sequencer AGENTS.md files hold to as well:

| Marking | Velocity | Use |
|---|---|---|
| Accent | 0.95 to 1 | beat 1, accents, the kick hit |
| Normal | 0.7 to 0.85 | main notes |
| Soft | 0.5 to 0.6 | in-between notes, pads under a lead |
| Ghost note | 0.25 to 0.45 | quiet in-between notes in a snare or bass figure |
| Whisper-quiet | 0.05 to 0.2 | only for effects or ambient |

**Natural rhythm.** Beat 1: 1.0; beat 3: 0.85; beats 2 and 4: 0.75; the "and": 0.7; the "e"/"a": 0.5 to 0.6. A variation of 0.05 to 0.15 between repetitions sounds livelier than everything the same.

**Crescendo / decrescendo.** Rising (or falling) velocities over 8 to 16 steps, for example 0.3 → 1.0. A snare roll at 1/32 with velocities `0.25 0.3 0.34 ... 1` is a classic build-up. Many devices have their own fields for it: `contour` (Wanderer), `curve` (Euclidean Rhythms), `vpat` (Scale Arpeggiator).

**Articulation, note length.**

| Term | Length | Gate (fraction of the grid step) |
|---|---|---|
| Staccato | short | 0.2 to 0.4 |
| Normal | medium | 0.5 to 0.7 |
| Legato | up to the next note | 0.9 to 1 |
| Overlapping | running into each other | 1.05 to 1.5 (only on a polyphonic synth or with glide) |
| Long (pad, drone) | 1 bar or more | 4 to 16 steps |

**How to express that per sequencer.** Consult the AGENTS.md of the device for the exact fields and ranges; these are the fields that matter for dynamics and length:

| Sequencer | Velocity | Length | Extra |
|---|---|---|---|
| [Step Sequencer](../devices/sequencers/StepSequencer/AGENTS.md) | `vel` per step (0 = automatic: 0.7, or 1 with `acc`); `humV` | `ln` in grid steps (0 = the global `gate`); `gate` 0.1 to 1 | `mt` micro timing, `swing`, `humT` |
| [Chord Sequencer](../devices/sequencers/ChordSequencer/AGENTS.md) | `t0velocity`...`t3velocity`; `vel` per step (16 numbers, multiplied) | `t0gate`...; `len` per step (16 numbers, multiplied) | `probability`, `ratchet`, `division` |
| [Wanderer](../devices/sequencers/Wanderer/AGENTS.md) | `vel`, `accent`, `ghost`, `contour`, `human`; `vel` per motif step | `gate`, `gvar`; `gate` per step | `rat` (roll), `ratchet` |
| [Scale Arpeggiator](../devices/sequencers/ScaleArpeggiator/AGENTS.md) | `velocity`, `vpat` + `plen`, `accent`, `ghost`, `human` | `gate`, `gpat` | `repeat`, `chance` |
| [Euclidean Rhythms](../devices/sequencers/EuclideanRhythms/AGENTS.md) | `vel`, `acc`, `accVel`, `softVel`, `ghost`, `ghostVel`, `curve`, `human` | `gate` | `prob`, `fill`, `mut` |
| [Pattern Tracker](../devices/sequencers/PatternTracker/AGENTS.md) and [Pattern Playlist](../devices/sequencers/PatternPlaylist/AGENTS.md) | `vel` per cell, `velocity` per track | `len` in rows, `gate` per track, effect `CUT` | effects `ARP`, `RAT`, `DEL`, `PRB`, `CC` |
| [Clip Arranger](../devices/sequencers/ClipArranger/AGENTS.md) | `vel` per note, `velocity` per track | `len` in sixteenths (can be multiplied by 0.25), `gate` per track | `prob`, `ratchet`, CC lanes |

## 9. Song structure and bar lengths

A bar lasts `240 / BPM` seconds (4/4). 128 BPM gives 1.875 s per bar; 120 BPM gives 2 s; 90 BPM gives 2.67 s. A block of 8 bars therefore lasts 15 s at 128 BPM, 16 s at 120 BPM.

**Building blocks** (bars; 8 and 16 are the standard):

| Part | Purpose | Typical length (bars) |
|---|---|---|
| Intro | the start, setting tempo and mood; often only drums or a pad | 4, 8 or 16 |
| Verse | the story, calmer, fewer layers | 8 or 16 |
| Pre-chorus / build | letting tension rise | 4 or 8 |
| Chorus | the high point, the hook, all layers | 8 or 16 |
| Bridge | contrast: other chords or another sound | 4 or 8 |
| Break / breakdown | drums and bass gone, only chords or a pad | 8 or 16 |
| Build-up | rising tension: a roll, the filter opening, noise, velocity up | 4, 8 or 16 |
| Drop | the release after a build-up: everything back, bass and kick | 8 or 16 |
| Outro | winding down or letting it run out | 4, 8 or 16 |

**Rule of thumb**: change something every 8 bars. After 16 or 32 bars without a change a listener loses the thread.

**Example structures** (bars):

- Pop song (4/4, 3 minutes at 100 BPM ≈ 72 bars): intro 4, verse 16, chorus 16, verse 16, chorus 16, bridge 8, chorus 16, outro 4 = 96 bars, a good 3.8 minutes; shorten it to 72 bars by dropping a verse and the bridge.
- Dance track (4 minutes at 126 BPM ≈ 126 bars): intro 16, build-up 8, drop 16, break 16, build-up 8, drop 16, outro 16 = 96 bars ≈ 3 min.
- Ambient (6 minutes at 70 BPM ≈ 105 bars): no sections, slowly layer on layer, 16 bars per layer.

**Time in bars.** `bars × 240 / BPM` seconds. A song of 2 to 4 minutes is 60 to 120 bars at 120 BPM.

**Pattern and cycle.** Let the basic loop last 1, 2 or 4 bars (the chord cycle), the melody 4 or 8, and the song changes sections by switching layers on and off (section 10).

## 10. Arranging

**Layers.** Every role has its own range and task. More layers at once is not better; every layer must have a place of its own.

| Role | Task | Frequency space | Typical note range |
|---|---|---|---|
| Kick | the pulse | sub up to 100 Hz, click around 2 to 4 kHz | note number 36 |
| Bass | the foundation | 40 to 200 Hz | 28 to 52 |
| Snare / clap | backbeat | 200 Hz to 5 kHz | note number 38, 39 |
| Hi-hats / percussion | pulse, energy | 5 to 15 kHz | note number 42, 46, 70 |
| Chords | harmony | 200 Hz to 3 kHz | 48 to 72 |
| Pad | filling, space | 200 Hz to 6 kHz | 48 to 79 |
| Lead / melody | the main voice | 500 Hz to 6 kHz | 60 to 91 |
| Arpeggio / pluck | movement | 500 Hz to 8 kHz | 60 to 84 |
| FX (risers, impacts, noise) | transitions | wide | no pitch |

(The frequency ranges are guidelines from common mixing practice; you cannot hear them, so keep roles in separate note ranges and pan positions.)

**Rules.**
- One thing at a time in the foreground: the lead or the hook, not both.
- Give the bass and the kick each their own rhythm: the kick on the beats, the bass in between or on the same spot but with a different weight.
- Do not put two synths in the same note range with the same rhythm; separate them (one low, one high) or let them alternate.
- **Contrast.** Vary density: a verse with 3 layers, a chorus with 6. Vary register: a low verse bass, a high chorus lead.
- **Breathing room.** Before every big section (a drop, a chorus) leave a bar or two of silence, a break, or thinner layers. A filter that closes and opens does the same. Put FX (a riser, an impact) 1 to 2 bars before the drop.
- **Development in layers.** Start with drums and bass, add a layer every 4 or 8 bars (hats, chords, pad, lead). Take them away again in the break.
- **Repetition and variation.** Vary something small every four bars (a fill in the last bar, an extra note, a different velocity) and something bigger every eight bars.
- **Transitions.** A fill (a snare roll, a tom fill), a riser (a rising filter or pitch), or a short silence of one beat before the first beat of the new section.

## 11. Mixing basics

You cannot hear it, so work with proportions. Patchkamer has a [Mixer](../devices/mixer/README.md) with channels for level, pan, EQ and sends; see the [user manual](../docs/mixer/USER-MANUAL_EN.md).

| Role | Relative level | Pan | Space (reverb/delay) |
|---|---|---|---|
| Kick | high (the reference) | centre | none or very little |
| Bass | high, just below the kick | centre | none |
| Snare / clap | high | centre or slight | short to medium |
| Hats / percussion | low to medium | slightly left/right | little |
| Chords | medium | wide (stereo synth) or slight | medium |
| Pad | low | wide | a lot (deep) |
| Lead | medium to high | centre or slight | medium, delay |
| Arp / pluck | low to medium | wide | delay |
| FX | low | wide | a lot |

- **Centre**: kick, bass, snare, lead. **Wide**: pads, chords, background. Keep everything below 200 Hz in the centre (mono) so the bass stays solid.
- Do not let the master clip: aim for a peak of about -6 dB at most before a limiter and let [Master Chain](../devices/mastering/MasterChain/AGENTS.md) or [Master Director](../devices/mastering/MasterDirector/AGENTS.md) do the last step after that. See the [mastering manual](../docs/mastering/USER-MANUAL_EN.md).
- **Sidechain pumping.** [Pump](../devices/effects/Pump/AGENTS.md) makes a source duck along with the kick; often on bass, pad or chords in house, trance and techno.
- **Space.** [Room](../devices/effects/Room/AGENTS.md) is delay and reverb in one. Keep the reverb short for fast music (tight) and long for slow music (ambient).
- Levels are relative: set the kick and bass first, then add each layer, and turn something down when it gets full.

## 12. Converting to Patchkamer

**Clock and tempo.** The clock of the studio counts sixteenth notes: step 0 to 15 per bar (4/4). Tempo (`bpm`) runs from 40 to 200 (default 126). A sixteenth lasts `60 / bpm / 4` seconds (0.125 s at 120 BPM). Swing (`swing`, 0 to 0.5, default 0.08) delays every second sixteenth. Both are in the workspace of a song as `bpm` and `swing`.

**Choose the sequencer.** All sequencers send notes to other devices; they make no sound themselves. An overview is in the [sequencer overview](../devices/sequencers/README.md) and in the [user manual](../docs/sequencers/USER-MANUAL_EN.md#which-device-for-which-purpose) ("Which device for which purpose").

| You want | Use | Why |
|---|---|---|
| A bass figure, melody or drum trigger in fixed steps | [Step Sequencer](../devices/sequencers/StepSequencer/AGENTS.md) | one voice per sequencer, note/velocity/length/timing per step, up to 64 steps |
| Chords and bass in a progression, scenes | [Chord Sequencer](../devices/sequencers/ChordSequencer/AGENTS.md) | four tracks, four scenes, a root shift per bar |
| A generative melody in a scale | [Wanderer](../devices/sequencers/Wanderer/AGENTS.md) | a motif that varies by itself, follows a chord |
| Arpeggiating the chord from a keyboard or sequencer | [Scale Arpeggiator](../devices/sequencers/ScaleArpeggiator/AGENTS.md) | nine patterns, velocity and length patterns |
| A drum rhythm with euclidean spreading, polyrhythm | [Euclidean Rhythms](../devices/sequencers/EuclideanRhythms/AGENTS.md) | eight rows, accent, ghost, fills |
| A complete song with different layers on a timeline | [Pattern Playlist](../devices/sequencers/PatternPlaylist/AGENTS.md) | patterns and blocks, up to 32 tracks |
| Notes in rows (tracker), an effect column, an order of patterns | [Pattern Tracker](../devices/sequencers/PatternTracker/AGENTS.md) | `ARP`, `RAT`, `DEL`, `PRB`, `CUT`, `CC`; `order` |
| Clips, scenes and an arrangement | [Clip Arranger](../devices/sequencers/ClipArranger/AGENTS.md) | clips (patterns of 1 to 64 bars), 1 to 24 scenes (8 by default), songs with an `arrangement` of sections |

Many sound sources (drums and a few synths) have a **step pattern of their own** and play along with the clock; then you do not need a sequencer for that layer. Check the AGENTS.md of the device to see whether that is the case.

**Grid per bar.** One bar = 16 steps on a 1/16 grid (Step Sequencer `res: 16, len: 16`). Two bars = `len: 32`, four bars = `len: 64`. At 1/32 a bar is 32 steps, at 1/64 it is 64 steps (see the table in the Step Sequencer AGENTS.md: if you want the same music on a finer grid, write the steps again). In [Pattern Tracker](../devices/sequencers/PatternTracker/AGENTS.md), `rowsPerBeat` 4 (1/16) is the default: a bar is 16 rows. In [Clip Arranger](../devices/sequencers/ClipArranger/AGENTS.md), `step` is a position in sixteenths within the clip and `bars` is the number of bars (1 to 64).

**Note-in-grid notation.** Write a bar like this, the note number per step (a rest as `.`), with the velocity underneath:

```
step:  0   1   2   3   4   5   6   7   8   9  10  11  12  13  14  15
note: 45   .  45  48   .  45  52   .  45   .  43  45   .  48   .  52
vel:  1.0  . 0.6 0.7   . 0.9 0.7   . 0.8   . 0.6 0.7   . 0.6   . 0.7
length(steps):  1  .  1   1   .  1   1   .  1   .  1   1   .  1   .  1
```

Translate this into the fields of the chosen device. For [Step Sequencer](../devices/sequencers/StepSequencer/AGENTS.md) those are `n` (64 numbers, `-1` for a rest), `vel`, `ln` and `len`, always with 64 places per list:

```json
{ "len": 16, "res": 16, "gate": 0.5,
  "n":   [45,-1,45,48,-1,45,52,-1,45,-1,43,45,-1,48,-1,52, ... (up to 64, the rest -1)],
  "vel": [1,0,0.6,0.7,0,0.9,0.7,0,0.8,0,0.6,0.7,0,0.6,0,0.7, ... (the rest 0)] }
```

A pattern of 12 steps gives 3/4 (or 6/8) and a pattern of 7 or 5 steps an evolving polyrhythm; see the Step Sequencer AGENTS.md for `len` and `res`.

**Connecting.** A song is a workspace with devices and cables. Note cables (kind `event`) go from the output of a sequencer to the note port of a synth or drum machine; audio cables (kind `audio`) from a synth to an effect, the [Mixer](../devices/mixer/README.md) and finally [Speakers](../devices/mixer/README.md); modulation cables (kind `mod`) from a modulator to a controllable parameter. The exact song file and the method are in [AGENTS.md](AGENTS.md); you do the check with the script [check-song.py](../docs/tools/check-song.py).

**Choosing a sound.** A synth or drum machine gets its sound through a **tune** (the complete setting, [tunes/](../tunes/README.md)); sequencers, effects and mixers get **presets** ([presets/](../presets/README.md)). Use the tunes and presets from the repo (CC0-1.0) rather than making up values yourself. The matching packs and folders per style are in the guide.

**Licences.** Songs are CC-BY-4.0, tunes and presets CC0-1.0, devices AGPL-3.0-or-later.

## 13. Checklist

Check before you deliver:

1. Every note number is within the range of its role (section 1) and in the scale (section 2), apart from deliberate passing notes.
2. The chord progression matches the chord type of the track (section 4, especially with Chord Sequencer).
3. Every velocity is between 0.05 and 1; accents on the beats, ghost notes on the places in between.
4. Every list has the full length the device asks for (Step Sequencer: 64 places).
5. A pattern of `len` steps fits the chosen `res` (a bar = 16 steps at 1/16).
6. Every section is 4, 8 or 16 bars and something changes every 8 bars (section 9).
7. There is a place of its own for every role (section 10) and a silence or break before the drop.
8. All note ports are connected to a sound source and all sound sources to an output.
9. Nothing is made up: the fields exist in the AGENTS.md of the device.
