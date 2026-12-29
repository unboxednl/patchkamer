# SPDX-License-Identifier: AGPL-3.0-or-later
# Test: Cinematic Synth mag bij veel overlappende noten met lange uitklink geen harde sprong geven bij het afkappen van stemmen.
# Gebruik, vanuit de root:  python3 docs/tools/test-cinematic-voice-steal.py   (exit 0 = groen; vraagt Playwright + Chromium)
import json, sys
import numpy as np
from playwright.sync_api import sync_playwright
SRC = open('devices/synths/CinematicSynth/cinematic-synth.patchkamer-device.js').read().replace('export default', 'window.DEV =', 1)
JS = '''async (a) => {
 const sr = 48000, secs = 24, ctx = new OfflineAudioContext(1, sr * secs, sr);
 const d = window.DEV.create(ctx, { lang: 'en', ui: {}, audio: { oversample: 'none' } });
 d.setState(a.state); d.outputs.out.connect(ctx.destination);
 const step = 60 / 130 / 4; let i = 0, maxV = 0;
 const sched = up => { while (i * step < up) { d.onEvent('notes', { type: 'note', note: 33 + (i % 4 ? 0 : 12), vel: 0.8, time: Math.max(i * step, ctx.currentTime), dur: step * 0.35 }); i++; } };
 sched(0.5); for (let t = 0.25; t < secs - 1; t += 0.25) ctx.suspend(t).then(() => { sched(ctx.currentTime + 0.5); ctx.resume(); });
 const buf = await ctx.startRendering(); return Array.from(buf.getChannelData(0)); }'''
# Night Texture (Dark Hero): aanval 2 s, uitklinken 4 s, bij 16e noten ruim boven de 32 stemmen
STATE = {'wave': 'saw', 'unison': 3, 'layerWave': 'tri', 'layerMix': 0.4, 'sub': 0.2, 'noise': 0.4, 'cutoff': 900, 'attack': 2, 'decay': 1.5, 'sustain': 0.8, 'release': 4, 'reverbMix': 0.2, 'level': 0.485}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.set_content('<html></html>'); pg.add_script_tag(content=SRC)
    x = np.array(pg.evaluate(JS, {'state': STATE})); b.close()
x = x[48000 * 8:]  # eerst de opbouw voorbij laten gaan
jump = float(np.abs(np.diff(x)).max()); peak = float(np.abs(x).max())
ok = jump < 0.05
print(('OK     ' if ok else 'FOUT   ') + f'grootste sprong tussen twee samples {jump:.3f} (grens 0,05; piek {peak:.2f})')
sys.exit(0 if ok else 1)
