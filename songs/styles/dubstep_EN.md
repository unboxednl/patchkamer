# Style guide: dubstep

*Nederlandse versie (brontekst, leidend bij verschil): [dubstep.md](dubstep.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Half-time feel: the snare falls on beat 3, the bass moves in long, shifting waves.
- Heavy sub-bass plus a mid-bass with wobble and growl; lots of space between hits.
- Tension through silence, risers and a hard drop.

## Tempo and time signature

- Written in 4/4, 140 BPM felt as 70 BPM half-time. Range 138 to 142.
- Swing: 0 to 0.1; some productions use slight swing on the hats (0.1).

## Key and harmony

- Minor, phrygian or harmonic minor; few chords. One root with chromatic movement.
- Example F minor (F1 = 29): root 29, minor third 32, fifth 36, minor seventh 39, occasionally the b2 (30) for menace.
- Pad or drone under the intro: Fm (53 56 60), 4 to 8 bars per chord; in the drop usually only the bass.

## Rhythm

```
kick       X.........x.....     (steps 0 and 10; vel 1.0 / 0.85)
snare      ........X.......     (step 8; vel 1.0)
hat closed x.x.x.x.x.x.x.x.     (eighths; vel 0.55 / 0.4)
hat open   ......o.......o.     (steps 6, 14; vel 0.5)
```

- Half-time fill (last bar): snare roll in 1/32 in the last 4 steps, velocity 0.3 → 1.0; or a tom line.
- Bass rhythm: note on step 0, then wobbles in eighth or quarter triplets (LFO with the `Lfo` device synced to the clock) on notes 29 / 32 / 36; gate 0.8 to 1.
- Groove: keep the kick and snare on the grid; variation comes from the bass (LFO rate changes every 2 bars: 1/4, 1/8, 1/8 triplet, 1/16).
- Microtiming: the snare exactly on step 8; ghost hats with `humV` 0.1.

## Bass

- Two layers: sub (sine, note number 24 to 36) and mid (saw/waveform with filter + LFO, note number 36 to 53).
- Wobble: LFO on the filter in 1/4, 1/8 or 1/8 triplets, depth 0.6 to 1.
- Growl: FM or distortion on the mid layer; use [Grit](../../devices/effects/Grit/AGENTS.md).
- Velocity 0.85 to 1; long gate (0.8 to 1), silence before the next note.

## Chords and pads

- Pad or stab only in the intro and break: Fm (53 56 60) long notes, filter closed, vel 0.4.
- Cluster or drone accents: [Dissonant Cluster](../../devices/synths/DissonantCluster/AGENTS.md) for menacing textures.
- No chords in the drop; keep the space clear for the bass.

## Melody and lead

- Sparse: a short motif of 3 to 5 notes in the break (phrygian: 65 66 68 70), or a high stab.
- Lead synth with lots of delay in the intro and break; in the drop only the bass as the lead voice.
- Risers: rising pitch or filter over 4 to 8 bars.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 16 | pad, noise, hats; kick soft |
| Build-up | 8 | snare roll, riser, filter opens; vel rises |
| Drop 1 | 16 | kick, snare, sub and wobble; a new bass variation every 4 bars |
| Break | 8 | only pad and melody |
| Build-up 2 | 8 | roll, riser |
| Drop 2 | 16 | heavier, more bass |
| Outro | 8 | fading out |

Total 80 bars, at 140 BPM about 2 minutes 17.

## Dynamics and nuance

- Recognizable: silence before the drop (1 to 2 beats of nothing), snare on beat 3, bass variations every 2 bars.
- Common mistakes: snare on beat 2 and 4 (becomes a regular 140 bpm beat); sub and mid-bass in the same register; kick without sidechain on the sub; too many hats.
- Keep the sub strictly mono and below 120 Hz.

## Matching devices, tunes and presets

- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md), [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md) (map `Dubstep`, tunes `Half-Time` and `Heavy`) in [drum-kit-styles](../../tunes/drum-kit-styles.patchkamer-tunes.json) and [drum-machine-styles](../../tunes/drum-machine-styles.patchkamer-tunes.json).
- Bass: [Low Bass](../../devices/synths/LowBass/AGENTS.md) (map `Dubstep`), [Patch Mono](../../devices/synths/PatchMono/AGENTS.md) (map `Dubstep`), [Duofone](../../devices/synths/Duofone/AGENTS.md) (map `Dubstep`), [Dissonant Cluster](../../devices/synths/DissonantCluster/AGENTS.md) (map `Dubstep`), [Samplebank](../../devices/samplers/Samplebank/AGENTS.md) (map `Dubstep`).
- Modulation: [LFO](../../devices/modulators/Lfo/AGENTS.md) on the bass filter, on the clock; [Multi-Segment Envelope](../../devices/modulators/Mseg/AGENTS.md) for the build-up.
- Sequencers: [Step Sequencer](../../devices/sequencers/StepSequencer/AGENTS.md); [Wanderer](../../devices/sequencers/Wanderer/AGENTS.md) (map `Rolls and Ratchets`, [presets](../../presets/wanderer.patchkamer-presets.json)); [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (map `Bass Music`, [presets](../../presets/clip-arranger.patchkamer-presets.json)).
- Effects: [Grit](../../devices/effects/Grit/AGENTS.md), [Filter](../../devices/effects/Filter/AGENTS.md), [Room](../../devices/effects/Room/AGENTS.md).

## Minimal starting setup

1. Drum Kit, tune `Half-Time` (map `Dubstep`), BPM 140.
2. Step Sequencer for the bass (note 29, `len` 16, long notes), to Low Bass.
3. LFO (on the clock) to the bass filter via the modulation cable.
4. Chord Sequencer or Drone Synth for a pad in the intro.
5. Grit on the bass; Room on snare and pad.
6. Mixer, Master Chain, Speakers.
