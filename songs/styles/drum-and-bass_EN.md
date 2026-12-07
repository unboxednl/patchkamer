# Style guide: drum-and-bass

*Nederlandse versie (brontekst, leidend bij verschil): [drum-and-bass.md](drum-and-bass.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Fast broken beat with a heavy sub-bass; half-time feel on the bass.
- Two common flavors: liquid (melodic, warm) and neurofunk/roller (dark, technical).
- Lots of space in the rhythm section; sub and a wide, detuned bass provide energy.

## Tempo and time signature

- 4/4. Range 170 to 178 BPM; typically 172 to 174.
- Swing: 0 to 0.1 for liquid (sometimes 0.08), 0 for neuro.
- Keep in mind that the snare on beat 2 and 4 gives the half-time feel.

## Key and harmony

- Minor, often dorian (liquid) or phrygian (dark).
- Example F minor (F2 = 41): `i VI III VII` = Fm Db Ab Eb (53 56 60 / 49 53 56 / 56 60 63 / 51 55 58), or `i iv VII III`.
- Liquid: m7 and m9 chords with pads; neuro: one root with the bass in the lead role.
- Chord change every 2 or 4 bars.

## Rhythm

Two-step breakbeat (one bar):

```
kick       X.........x.....     (steps 0 and 10; vel 1.0 / 0.85)
snare      ....X.......X...     (steps 4 and 12; vel 1.0; 0.9)
hat closed x.x.x.x.x.x.x.x.     (eighths; vel 0.6 / 0.45)
ghost snr  ...g..g....g..g.     (vel 0.3; steps 3, 6, 11, 14)
```

Rolling variant (more kicks, ticking hats):

```
kick       X.......x.x.....     (steps 0, 8, 10)
snare      ....X.......X...
hat closed xoxoxoxoxoxoxoxo     (x 0.65 / o 0.4)
```

- Bass figure (F1 = 29): 2 to 3 notes per bar, long notes; for example `x.....x...x.....` (steps 0, 6, 10) with notes 29, 29, 32; gate 0.8; in neuro with glide and wobble.
- Microtiming: ghost snare 0.02 to 0.04 steps late; no swing on the kick.
- Fills: last bar of 4 or 8: snare roll in 1/32 with rising velocity (0.3 to 1.0), or a tom roll.
- Variations: every 4 bars shift the kick on step 10 to step 11 or 9.

## Bass

- Sub: note number 24 to 40 (C1 to E2). Liquid: round sub with short notes or long notes (gate 0.8 to 1).
- Neuro/roller: mono, detuned saw with filter and LFO on tempo; 1/4 or 1/8 notes with velocity accent.
- Pump on the pad or chords; the bass itself stays tight with the kick.

## Chords and pads

- Liquid: warm pads and electric piano (Fm7: 53 56 60 63, Dbmaj7: 49 53 56 60), 1 chord per 2 bars; velocity 0.45 to 0.6.
- Neuro: few chords; a thin drone or cluster; lots of room for the bass.
- Stabs on step 0 and 6 (short length) for rhythm.

## Melody and lead

- Liquid: long, flowing melody, 1 bar per phrase, density 30 to 50 percent, gate 0.8 to 1.2.
- Neuro: short staccato notes in the high register or no lead.
- Vocal-like pad or flute in quiet spots; echo (delay) is common.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 16 | pad, rhythmic percussion; no bass |
| Build-up | 8 | hats and kick, snare roll in the last 2 bars |
| Drop 1 | 32 | beat and bass; a variation every 8 bars |
| Break | 16 | no drums; pad and melody; riser |
| Build-up 2 | 8 | roll |
| Drop 2 | 32 | more energy, extra layer |
| Outro | 16 | fading out |

Total 128 bars, at 174 BPM about 2 minutes 55.

## Dynamics and nuance

- Recognizable: kick on step 0 and 10, snare 4 and 12, sub underpinning everything.
- Common mistakes: a kick on every beat (then it's techno); a bass fighting the kick in the low mids; too many ghost snares at equal velocity; no fill before the drop.
- Keep the bass mono below 150 Hz.

## Flavors and example songs (since 0.33.0)

The `drum-and-bass` folder has three songs, each in its own flavor; look at them when starting a new song for the layout of devices, tunes and channels.

| Flavor | Song | Tempo and key | What characterizes it |
|---|---|---|---|
| Dancefloor | [stadium-daybreak](../drum-and-bass/stadium-daybreak.patchkamer-song.json) | 174, A minor | Supersaw hook, vocal chops, mid-bass over a clean sub, snare roll plus riser before the drop, pump on the chords |
| Liquid, minimal | [amber-hours](../drum-and-bass/amber-hours.patchkamer-song.json) | 172, A dorian, swing 0.08 | Rhodes-like m9 chords, bass guitar plus sub, flute, strings, soft ghost snares, vinyl texture, long-evolving groove |
| Neurofunk | [iron-cathedral](../drum-and-bass/iron-cathedral.patchkamer-song.json) | 174, E phrygian | Morphing [Neuro Bass](../../devices/synths/NeuroBass/AGENTS.md), dry tight drums, drone and cluster instead of chords, hits, risers, stutter fills |

- New devices for this style: [Neuro Bass](../../devices/synths/NeuroBass/AGENTS.md) (tunes: Neurofunk, Detune Stack, Liquid, Jump Up, Dancefloor, Sub), [Transient Shaper](../../devices/effects/TransientShaper/AGENTS.md) and [Stutter](../../devices/effects/Stutter/AGENTS.md) (presets: map `Drum & Bass`).
- Many packs have had their own DnB maps since 0.33.0: `Neurofunk`, `Detune Stack`, `Liquid`, `Liquid DnB`, `Dancefloor DnB`, `Jump Up`, `Jungle`, `Halftime DnB`, `DnB Leads`, `DnB Keys`, `Neurofunk Atmospheres`, `DnB Risers and Impacts`, `Intro and Break Textures`. Find them in [tunes/AGENTS.md](../../tunes/AGENTS.md#de-packs).
- Drum kit tunes have `run: false` (see [tunes/AGENTS.md](../../tunes/AGENTS.md)): drive the drums with a sequencer.
- Watch the Master Chain: with the preset `Drum & bass` and a lot of energy, the limiter sits at the ceiling in the drops. Turn the channels down if the peak hits the ceiling every second.

## Jungle: break-chopping with Loop Slicer

Jungle is not a separate tempo or key within this guide, but a different rhythm technique: instead of a programmed two-step beat, a sample break is chopped into pieces and reordered.

- Render or import a break (for example from [break-loops](../../samples/break-loops.patchkamer-samples.json)) into [Loop Slicer](../../devices/samplers/LoopSlicer/AGENTS.md) (map `Jungle` in [loop-slicer-styles](../../tunes/loop-slicer-styles.patchkamer-tunes.json)); cut the break into equal slices.
- Drive the slices with [Pattern Tracker](../../devices/sequencers/PatternTracker/AGENTS.md) and the patterns from [loop-slicer-break-chops](../../tunes/loop-slicer-break-chops.patchkamer-tunes.json): reordering (stutter, skipping slices or rewinding) gives the characteristic rolling feel.
- Song tempo = tempo of the break; swing 0, the groove is already in the break, not in the grid.
- Example: [rolling-jungle](../jungle/rolling-jungle.patchkamer-song.json) (songmap `jungle`, alongside `drum-and-bass`).

## Matching devices, tunes and presets

- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) and [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md), map `Drum & Bass` in [drum-kit-styles](../../tunes/drum-kit-styles.patchkamer-tunes.json) and [drum-machine-styles](../../tunes/drum-machine-styles.patchkamer-tunes.json); [Loop Slicer](../../devices/samplers/LoopSlicer/AGENTS.md), map `Drum and Bass` in [loop-slicer-styles](../../tunes/loop-slicer-styles.patchkamer-tunes.json).
- Bass: [Low Bass](../../devices/synths/LowBass/AGENTS.md) (map `Drum & Bass`), [Sub Line](../../devices/synths/SubLine/AGENTS.md) (map `Drum & Bass`), [Cross Mod Mono](../../devices/synths/CrossModMono/AGENTS.md) (map `Drum & Bass`), [Patch Mono](../../devices/synths/PatchMono/AGENTS.md) (map `Drum & Bass`), [Duofone](../../devices/synths/Duofone/AGENTS.md) (map `Drum & Bass`).
- Sequencers: [Euclidean Rhythms](../../devices/sequencers/EuclideanRhythms/AGENTS.md) (map `Drum & Bass and Breakbeat` in [euclidean-rhythms](../../presets/euclidean-rhythms.patchkamer-presets.json)); [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (map `Bass Music`, [clip-arranger](../../presets/clip-arranger.patchkamer-presets.json)); [Pattern Playlist](../../devices/sequencers/PatternPlaylist/AGENTS.md) (map `Bass Music`).
- Pads: [Chord Poly](../../devices/synths/ChordPoly/AGENTS.md), [Mist](../../devices/synths/Mist/AGENTS.md).
- Liquid: [Funk Bass](../../devices/synths/FunkBass/AGENTS.md) for bass guitar; [Woodwinds](../../devices/synths/Woodwinds/AGENTS.md) and [Bowed Ensemble](../../devices/synths/BowedEnsemble/AGENTS.md) (both map `Liquid DnB`) for flute and strings; [Loop Slicer](../../devices/samplers/LoopSlicer/AGENTS.md), tune "Vinyl Stab" (map `Hip-hop` in [loop-slicer-styles](../../tunes/loop-slicer-styles.patchkamer-tunes.json)) for vinyl texture.
- Effects: [Room](../../devices/effects/Room/AGENTS.md), [Pump](../../devices/effects/Pump/AGENTS.md), [Grit](../../devices/effects/Grit/AGENTS.md).

## Minimal starting setup

1. Drum Kit (map `Drum & Bass`), BPM 174, swing 0.
2. Step Sequencer: bass (note 29, `len` 16 or 32), to Low Bass or Cross Mod Mono.
3. Chord Sequencer (track A pad, `minor7`, root 53) to Chord Poly or Mist.
4. Room on the pad, Pump on the pad.
5. Mixer, Master Chain, Speakers; sections via Pattern Playlist or Clip Arranger.
