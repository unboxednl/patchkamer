# SPDX-License-Identifier: AGPL-3.0-or-later
# Test: Vroeg/laat (balance) en Lengte (length) van de Convolution Reverb moeten live werken: geen nieuwe impulsrespons in een convolver (dat blokkeert de hoofdthread
# en laat de galmstaart wegvallen), wel een hoorbaar andere klank, zonder sprong in de uitvoer.
# Gebruik, vanuit de root:  python3 docs/tools/test-convolution-reverb-live.py   (exit 0 = groen; vraagt Playwright + Chromium)
import sys
import numpy as np
from playwright.sync_api import sync_playwright
SRC = open('devices/effects/ConvolutionReverb/convolution-reverb.patchkamer-device.js').read().replace('export default', 'window.DEV =', 1)
JS = '''async ([change, key, vals, burst]) => {
 let sets = 0; const desc = Object.getOwnPropertyDescriptor(ConvolverNode.prototype, 'buffer');
 Object.defineProperty(ConvolverNode.prototype, 'buffer', { get() { return desc.get.call(this); }, set(v) { if (v) sets++; desc.set.call(this, v); } });
 const sr = 48000, secs = 12, ctx = new OfflineAudioContext(2, sr * secs, sr), d = window.DEV.create(ctx, { lang: 'nl', ui: {} });
 const base = { ir: 'hall', mix: 1 }; d.setState(base);
 const o = ctx.createOscillator(); o.type = 'sawtooth'; o.frequency.value = 110; const g = ctx.createGain(); g.gain.value = 0.2; o.connect(g); g.connect(d.inputs.in); d.outputs.out.connect(ctx.destination); if (burst) { o.start(1); o.stop(1.5); } else o.start();
 const after = sets; const bal = vals;
 if (change) bal.forEach((b, k) => ctx.suspend(2 + k * 2.5).then(() => { d.setState({ ...base, [key]: b }); ctx.resume(); }));
 await new Promise(r => setTimeout(r, 300));
 const buf = await ctx.startRendering(); await new Promise(r => setTimeout(r, 700));
 return { extra: sets - after, L: Array.from(buf.getChannelData(0)) }; }'''
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.set_content('<html></html>'); pg.add_script_tag(content=SRC)
    r = pg.evaluate(JS, [True, 'balance', [0, -1, 1, 0.5]]); q = pg.evaluate(JS, [False, 'balance', []])
    rl = pg.evaluate(JS, [True, 'length', [12, 0.4, 3, 12]]); lk = pg.evaluate(JS, [True, 'length', [0.4], True]); lf = pg.evaluate(JS, [False, 'length', [], True]); b.close()
x = np.array(r['L']); sr = 48000; fail = 0
def t(name, ok, extra=''):
    global fail; fail += (not ok); print(('OK     ' if ok else 'FOUT   ') + name + extra)
t('balans-wissel zet geen nieuwe impulsrespons in een convolver', r['extra'] == 0, f' ({r["extra"]} extra)')
rms = lambda a, b: float(np.sqrt((x[int(a * sr):int(b * sr)] ** 2).mean()))
t('balans verandert de klank (vroeg -1 klinkt anders dan laat +1)', abs(rms(6.5, 7.4) - rms(9, 9.9)) > 0.002, f' ({rms(6.5,7.4):.4f} tegen {rms(9,9.9):.4f})')
j = float(np.abs(np.diff(x[3 * sr:])).max()); j0 = float(np.abs(np.diff(np.array(q['L'])[3 * sr:])).max())
t('balans-wissel geeft geen grotere sprong dan zonder wissel', j < 1.3 * j0, f' (met wissel {j:.3f}, zonder {j0:.3f})')
xl = np.array(rl['L']); rl_ = lambda a, b: float(np.sqrt((xl[int(a * sr):int(b * sr)] ** 2).mean()))
t('lengte-wissel zet geen nieuwe impulsrespons in een convolver', rl['extra'] == 0, f' ({rl["extra"]} extra)')
tl = lambda r_: float(np.sqrt((np.array(r_['L'])[int(3.5 * sr):int(4.5 * sr)] ** 2).mean()))
t('lengte 0,4 s (live gezet voor de noot) geeft een kortere uitklink dan volle lengte', tl(lk) < 0.5 * tl(lf), f' (staart 2 s na de noot: {tl(lk):.5f} tegen {tl(lf):.5f})')
jl = float(np.abs(np.diff(xl[3 * sr:])).max()); t('lengte-wissel geeft geen grotere sprong dan zonder wissel', jl < 1.3 * j0, f' (met wissel {jl:.3f}, zonder {j0:.3f})')
sys.exit(1 if fail else 0)

