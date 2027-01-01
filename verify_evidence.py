#!/usr/bin/env python3
"""Verify packaged observations, not historical execution or original file authenticity."""
import json, hashlib, math
from pathlib import Path
E=Path(__file__).resolve().parent/'evidence'
def load(n):return json.loads((E/n).read_text())
def require(ok,label):
    if not ok:raise SystemExit('FAIL: '+label)
    print('PASS: '+label)
for n,h in load('integrity.json').items():
    if hashlib.sha256((E/n).read_bytes()).hexdigest()!=h:raise SystemExit('FAIL: '+n)
print('PASS: evidence integrity')
x=load('full-render-receipts.json')
f={r['field'][0]:r['value'] for r in x['render']['selected_fields']}
require(f['frames']==481867 and math.isclose(f['frames']/60,f['durationseconds']),'long render frame count and 60-fps equivalent duration')
a={r['field'][0]:r['value'] for r in x['audio_timing']['selected_fields']}
require(abs(a['durationseconds']-f['durationseconds'])<0.01,'separate audio receipt duration agrees within 10 ms')
m=load('previous/measurements.json')['render'];require(math.isclose(m['media_seconds']/m['elapsed_seconds'],m['media_per_wall_second']),'earlier render rate recomputed')
