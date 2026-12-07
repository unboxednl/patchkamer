# Style guide: house

*Nederlandse versie (brontekst, leidend bij verschil): [house.md](house.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Danceable, warm, groovy. Four on the floor with a clear offbeat hat and a swinging bass.
- Chord stabs or a piano- or organ-like chord pattern, often with sidechain pumping.
- Repeating loops of 4 or 8 bars; change by turning layers on and off.

## Tempo and time signature

- 4/4. Range 118 to 130 BPM; classic 122 to 126.
- Swing: 0.12 to 0.25 on hats and percussion; kick straight. Host swing 0.15 is a good starting point (watch out that you don't set swing twice via the sequencer).

## Key and harmony

- Minor or dorian; also major. Seventh chords (m7, maj7, dom7) give the warm color.
- Example C dorian/minor (C3 = 48): Cm7 = 48 51 55 58, Fm7 = 53 56 60 63, Bb = 46 50 53.
- Progressions: `i7 IV7` (Cm7 F7: 48 51 55 58 / 53 57 60 63), `ii7 V7` (Dm7 G7: 50 53 57 60 / 55 59 62 65), `I vi ii V` (C Am Dm G: 48 52 55 / 57 60 64 / 50 53 57 / 55 59 62).
- A two-chord pendulum (8 bars) is common; each chord 2 bars (or 1 bar for the stab).

## Rhythm

```
kick       X...X...X...X...     (steps 0,4,8,12; vel 1.0 / 0.95)
clap       ....X.......X...     (steps 4,12; vel 0.85; or snare)
hat open   ..X...X...X...X.     (offbeat; vel 0.8; gate 0.5 to 0.9)
hat closed xoxoxoxoxoxoxoxo     (x 0.6 / o 0.4)
shaker     .gog.gog.gog.gog     (g 0.3 / o 0.45)
```

- Bass figure (syncopated, C2 = 36): `x..x..x...x.x...` on notes 36 36 36 36 43 (octave or fifth added), gate 0.5.
- Groove: swing 0.15 on the hats; ghost percussion on steps 3, 11. Microtiming: the clap 0.02 to 0.05 step late (`mt` in Step Sequencer) for a laid-back feel.
- Variation: every 4 bars an extra percussion hit; every 8 bars a short tom or clap roll (1/32, rising velocity) or a single beat of silence.

## Bass

- Mono or sub, note number 36 to 48. Syncopated, octave jumps (36 / 48) or root-fifth (36 / 43).
- Gate 0.4 to 0.7, velocity 0.7 to 0.95, accent on the first note of the bar.
- Offbeat bass (steps 2, 6, 10, 14) lets the kick breathe; often follows the chord change (bar boundaries).
- [Pump](../../devices/effects/Pump/AGENTS.md) on bass and chords for the pumping effect.

## Chords and pads

- Stab pattern: short chord (gate 0.3 to 0.5) on step 3, 6, 10 or 3, 7, 10, 14 (`..x..x...x.x....`), vel 0.6 to 0.85, accent on the first.
- Piano- or organ-like sound with 7th and 9th; minor 9 (Cm9: 48 51 55 58 62) for warmth.
- Pad under the stab at vel 0.4 for fill; low in the mix (see section 11 of [MUSIC-THEORY](../MUSIC-THEORY.md#11-mixen-op-hoofdlijnen)).

## Melody and lead

- Short hook of 4 to 8 notes, often one bar, from minor pentatonic (C: 60 63 65 67 70) or dorian; call and response over two bars.
- Density 30 to 50 percent. Repeat the hook every 2 bars, vary the last note.
- Vocal-like chops (short, clipped notes) on steps 2, 3, 6, 11 give character.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 16 | kick and hats, then shaker and percussion |
| Build-up | 8 | bass added, filter of the stab opens slowly |
| Main section A | 16 | all layers: kick, bass, stab, clap, hat |
| Break | 8 | kick and bass removed, pad and hook; riser in the last 2 bars |
| Main section B | 16 | extra layer (lead or percussion), filter open |
| Outro | 16 | layers removed one by one |

Total 80 bars, at 124 BPM approximately 2 minutes 35.

## Dynamics and nuance

- Recognizable: swinging hats, a kick that never skips, a bass that contradicts the grid, stabs with reverb tails.
- Common mistakes: too tight hats (swing 0); bass and kick on exactly the same beats without sidechain; chords too dense and too low (below 48); too long a stab gate so it becomes a pad.
- Keep the pump subtle: 2 to 4 dB ducking.

## Matching devices, tunes and presets

- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) and [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md); tunes in [drum-kit-styles](../../tunes/drum-kit-styles.patchkamer-tunes.json) and [drum-machine-styles](../../tunes/drum-machine-styles.patchkamer-tunes.json), folder `House`. [Loop Slicer](../../devices/samplers/LoopSlicer/AGENTS.md) has the folder `House` in [loop-slicer-styles](../../tunes/loop-slicer-styles.patchkamer-tunes.json).
- Bass: [Sub Line](../../devices/synths/SubLine/AGENTS.md) (folder `House`), [Low Bass](../../devices/synths/LowBass/AGENTS.md) (folder `Techno & House`), [Basic Mono](../../devices/synths/BasicMono/AGENTS.md) (folder `House`).
- Stabs: [Chord Poly](../../devices/synths/ChordPoly/AGENTS.md) (folder `House`), [Stage Keys](../../devices/synths/StageKeys/AGENTS.md) (folder `House`), [Triple Osc Poly](../../devices/synths/TripleOscPoly/AGENTS.md) (folder `House`).
- Sequencers: [Euclidean Rhythms](../../devices/sequencers/EuclideanRhythms/AGENTS.md) in [euclidean-rhythms](../../presets/euclidean-rhythms.patchkamer-presets.json), folder `House`; [Pattern Playlist](../../devices/sequencers/PatternPlaylist/AGENTS.md) in [pattern-playlist](../../presets/pattern-playlist.patchkamer-presets.json), folder `Dance Floor`; [Scale Arpeggiator](../../devices/sequencers/ScaleArpeggiator/AGENTS.md) in [scale-arpeggiator](../../presets/scale-arpeggiator.patchkamer-presets.json), folder `House and Disco`.
- Effects: [Pump](../../devices/effects/Pump/AGENTS.md), [Room](../../devices/effects/Room/AGENTS.md), [Chorus](../../devices/effects/Chorus/AGENTS.md).

## Minimal starting setup

1. Drum Kit (tune from folder `House`), BPM 124, swing 0.15.
2. Step Sequencer for the bass (note 36, syncopations), to Sub Line or Low Bass.
3. Chord Sequencer for the stab: track A, `mode: chord`, `minor7`, `division: 1` or 2, to Chord Poly or Stage Keys.
4. Pump on bass and stab; Room on the stab.
5. Mixer, Master Chain, Speakers.

## Additional notes

- Check that the hats have swing but the kick doesn't, and that the stab doesn't last longer than an eighth note.
- Make a small change every 8 bars (extra percussion, filter step).
- Write the bass in its own register (36 to 48) below the stab (48 and higher).
