# Style guide: deep-house

*Nederlandse versie (brontekst, leidend bij verschil): [deep-house.md](deep-house.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Calmer, warmer and darker than house. Round sub-bass, extended seventh and ninth chords, a lot of space.
- Muted kick, soft hats, pads and an atmospheric chord pattern with long reverb.
- Listens like one long, flowing loop; change is subtle.

## Tempo and time signature

- 4/4. Range 110 to 124 BPM; typically 118 to 122.
- Swing: 0.15 to 0.25 on hats and percussion; the kick stays straight.

## Key and harmony

- Minor, dorian or with jazz colors; lots of m7, m9, maj7, maj9.
- Example A minor (A3 = 57): Am9 = 57 60 64 67 71, Dm9 = 50 53 57 60 64, Fmaj7 = 53 57 60 64, Em7 = 52 55 59 62.
- Progressions: `i7 iv7` (Am7 Dm7: 57 60 64 67 / 50 53 57 60), `i7 VI maj7 III maj7 VII` (Am7 Fmaj7 Cmaj7 G: 57 60 64 67 / 53 57 60 64 / 48 52 55 59 / 55 59 62), `ii7 V7 Imaj7` in C (Dm7 G7 Cmaj7).
- Each chord 2 bars; cycle of 8 bars.

## Rhythm

```
kick       X...X...X...X...     (vel 0.9; softer than techno, low frequency)
clap       ....x.......x...     (vel 0.7; muted) or rim ....o.......o...
hat closed o.o.o.o.o.o.o.o.     (eighth notes; vel 0.4 / 0.5)
hat open   ..o...o...o...o.     (offbeat, vel 0.5; gate 0.6)
shaker     g.og.og.g.og.og.     (vel 0.3 to 0.5)
```

- Swing 0.2 on hats and shaker gives the lazy movement. Ghost kick on step 14 (`g`, vel 0.3) sometimes.
- Bass figure (A1 = 33): `x..x....x..x....` (steps 0, 3, 8, 11), notes 33, 33, 40, 36, gate 0.7.
- Microtiming: hat 0.03 to 0.06 step late; humanize `humT` 0.1 and `humV` 0.15.
- Variation: every 8 bars an extra percussion hit; a break bar without kick before the transition.

## Bass

- Round sub, sine-like with few overtones; note number 28 to 45.
- Long notes (gate 0.7 to 1) with occasional octave jumps; walking-like movement between root note and fifth.
- Sidechain from the kick (Pump) soft, 2 dB.

## Chords and pads

- Chord track with `minor7` or minor 9 at 1/4 or 1/8; pad under the chord track, vel 0.4 to 0.5.
- Voices: alternate inversions to keep the notes close together (voice leading, see [MUSIC-THEORY](../MUSIC-THEORY.md#3-akkoorden-omkeringen-en-voicings)).
- Electric-piano- or organ-like tone, filter half closed; long hall.

## Melody and lead

- Sparse: a soft motif of 3 to 6 notes, played high, pentatonic (A: 57 60 62 64 67 + octave), density 15 to 30 percent.
- Long notes (gate 0.9 to 1.2, 2 to 4 steps) with a lot of space; delay tails fill in.
- A vocal chop or flute-like sound on a single note per two bars works as a hook.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 16 | kick, pad and percussion; no bass |
| Build-up | 8 | bass in, chords in |
| Main section A | 32 | all layers; small change every 8 bars (percussion or filter) |
| Break | 16 | drums removed, pad and chords; melody alone |
| Main section B | 32 | bass and drums back, extra layer |
| Outro | 16 | layers removed, pad last |

Total 120 bars, at 120 BPM 4 minutes.

## Dynamics and nuance

- Recognizable: long notes, low density, a lot of space, subtle velocity differences (0.05 to 0.15).
- Common mistakes: too much energy in the hats; too little length in the chords; a bass that fights the kick; too many layers so the space disappears.
- Use filter automation over 16 to 32 bars (Multi-Segment Envelope) as progression.

## Matching devices, tunes and presets

- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) and [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md) (folder `House`), [Euclidean Rhythms](../../devices/sequencers/EuclideanRhythms/AGENTS.md) in [euclidean-rhythms](../../presets/euclidean-rhythms.patchkamer-presets.json), folder `House` (it contains a `Deep House` preset).
- Bass: [Low Bass](../../devices/synths/LowBass/AGENTS.md) (folder `Sub`), [Sub Line](../../devices/synths/SubLine/AGENTS.md) (folder `Deep House`), [Acid Stepper](../../devices/synths/AcidStepper/AGENTS.md) (folder `Deep House`).
- Chords: [Chord Poly](../../devices/synths/ChordPoly/AGENTS.md) (folder `Deep House`), [Poly Chorus](../../devices/synths/PolyChorus/AGENTS.md) (folder `Deep House`), [Bowed Ensemble](../../devices/synths/BowedEnsemble/AGENTS.md) (folder `Deep House`), [Stage Keys](../../devices/synths/StageKeys/AGENTS.md).
- Chord Sequencer: [presets](../../presets/chord-sequencer.patchkamer-presets.json), folder `Deep House`; [Chord Sequencer](../../devices/sequencers/ChordSequencer/AGENTS.md).
- Effects: [Room](../../devices/effects/Room/AGENTS.md), [Pump](../../devices/effects/Pump/AGENTS.md), [Chorus](../../devices/effects/Chorus/AGENTS.md); mastering: [Balance EQ](../../devices/mastering/BalanceEQ/AGENTS.md) has a `Deep house` preset in [balance-eq](../../presets/balance-eq.patchkamer-presets.json) in the folder `Club`.

## Minimal starting setup

1. Drum Kit or Drum Machine (folder `House`), BPM 120, swing 0.2.
2. Chord Sequencer: track A `minor7` on root 57 (pad/chord), track B `single` for the bass on root 33, to Chord Poly and Low Bass.
3. Room with long hall on the chords.
4. Pump soft on the bass.
5. Mixer, Master Chain, Speakers.

## Additional notes

- Check that the chords are sevenths or ninths and that the hall is long enough.
- Keep the density low: a note on every second to fourth step is enough.
- Make the filter automation last at least 16 bars.
