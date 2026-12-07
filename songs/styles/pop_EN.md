# Style guide: pop

*Nederlandse versie (brontekst, leidend bij verschil): [pop.md](pop.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Singable hook, clear structure (verse, chorus, bridge), simple harmony.
- A recognizable chorus that returns; contrast between verse (calm) and chorus (full).
- Clear mix: kick, snare, bass, chords, lead and pad, each with its own place.

## Tempo and time signature

- 4/4. Range 90 to 130 BPM; typically 100 to 120.
- Swing: 0 to 0.1.

## Key and harmony

- Major or minor, four chords per cycle.
- Example C major (C3 = 48): `I V vi IV` = C G Am F (48 52 55 / 55 59 62 / 57 60 64 / 53 57 60), each chord 1 bar, cycle 4 bars.
- Minor A: `i VI III VII` = Am F C G (57 60 64 / 53 57 60 / 48 52 55 / 55 59 62).
- Verse: `vi IV I V` (Am F C G); chorus: `I V vi IV`; bridge: `IV V iii vi`.
- End the chorus with V → I (authentic cadence) or IV → I.

## Rhythm

```
kick       X.......x.x.....     (steps 0, 8, 10; vel 1.0 / 0.8)
snare      ....X.......X...     (steps 4, 12; vel 0.95)
hat closed x.x.x.x.x.x.x.x.     (eighth notes; vel 0.65 / 0.45)
hat open   ..............o.     (step 14; vel 0.5)
```

- Verse: less kick/hats (only kick, rim, bass); chorus: full drums, claps on 2 and 4.
- Bass figure (C2 = 36): `x.....x.x.....x.` or eighths `x.x.x.x.x.x.x.x.` on the chord's root note; gate 0.5 to 0.8.
- Fill: snare roll or tom in the last bar before the chorus.
- Microtiming: straight; humanize `humV` 0.1.

## Bass

- Follows the chord root notes: C (36), G (31), A (33), F (29); note range 28 to 48.
- Eighths or quarter notes, gate 0.6, velocity 0.8; accent on beat 1.
- Octave jump on step 8 for movement in the chorus.

## Chords and pads

- Piano or chord synth: verse in long notes (gate 1) or quarter notes, chorus in eighths with accent on beat 1.
- Pad or strings under the chorus for volume (vel 0.5).
- Guitar-like strum with Karplus String or piano via Stage Keys.

## Melody and lead

- Hook of 4 to 8 notes from C major (C5 = 72: 72 74 76 79 76 74 72), density 50 to 70 percent.
- Verse melody calmer and lower, chorus melody higher and with longer notes.
- Repetition with variation: same rhythm, end note changes; call and response.
- Backing: a second voice a third below the lead (semitones: −3 or −4) on the end notes.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 4 | chords and hook |
| Verse 1 | 16 | kick, bass, chords; melody |
| Pre-chorus | 4 | hats, snare fill, rising velocity |
| Chorus | 16 | all layers, pad, backing |
| Verse 2 | 16 | like verse 1 with extra percussion |
| Chorus | 16 | like before |
| Bridge | 8 | drums gone, different chord pattern |
| Chorus | 16 | all layers, hook +12 |
| Outro | 4 | winding down |

Total 100 bars; at 112 BPM approximately 3 minutes 34. Shorten for a shorter song (cut verse 2 and one chorus: 68 bars).

## Dynamics and nuance

- Recognizable: clear verse/chorus contrast, a hook that returns, small velocity variation.
- Common mistakes: no contrast; too many chords; hook too complex; melody in the same register as the chords; chorus not full enough.
- Velocity: verse 0.6 to 0.75, chorus 0.8 to 1.

## Matching devices, tunes and presets

- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) and [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md) (folder `Pop`, tunes `Dance Pop` and `Backbeat`).
- Bass: [Basic Mono](../../devices/synths/BasicMono/AGENTS.md) (folder `Pop`), [Duofone](../../devices/synths/Duofone/AGENTS.md) (folder `Pop`).
- Chords and leads: [Chord Poly](../../devices/synths/ChordPoly/AGENTS.md) (folder `Pop`), [Poly Chorus](../../devices/synths/PolyChorus/AGENTS.md) (folder `Pop`), [Triple Osc Poly](../../devices/synths/TripleOscPoly/AGENTS.md) (folder `Pop`), [Stage Keys](../../devices/synths/StageKeys/AGENTS.md) (folder `Pop`), [Supersaw Swarm](../../devices/synths/SupersawSwarm/AGENTS.md) (folder `Pop`), [Bowed Ensemble](../../devices/synths/BowedEnsemble/AGENTS.md) (folder `Pop`), [Karplus String](../../devices/synths/KarplusString/AGENTS.md) (folder `Pop`).
- Sequencers: [Chord Sequencer](../../devices/sequencers/ChordSequencer/AGENTS.md) (folder `Pop` in [chord-sequencer](../../presets/chord-sequencer.patchkamer-presets.json)), [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (folder `Pop & Rock`, preset `Pop Verse-Chorus`), [Pattern Playlist](../../devices/sequencers/PatternPlaylist/AGENTS.md) (folder `Song Forms`, preset `Indie Pop Verse-Chorus`), [Step Sequencer](../../devices/sequencers/StepSequencer/AGENTS.md) (folder `Melodic Hooks`, preset `Pop Hook`).
- Effects: [Room](../../devices/effects/Room/AGENTS.md), [Chorus](../../devices/effects/Chorus/AGENTS.md), [Pump](../../devices/effects/Pump/AGENTS.md).

## Minimal starting setup

1. Drum Kit (folder `Pop`), BPM 112, swing 0.
2. Chords: the chord type of Chord Sequencer is fixed per track, so you write out `I V vi IV` (with a minor chord on the sixth degree) as `notes` in Clip Arranger or Pattern Playlist; or use `fifth` (open fifth) on root 48 with `progression` `[0,7,9,5]`.
3. Step Sequencer for the bass (root notes), to Basic Mono.
4. Step Sequencer 2 for the hook, to Poly Chorus or Triple Osc Poly.
5. Room on the lead; Mixer, Master Chain, Speakers; sections via Clip Arranger scenes.
