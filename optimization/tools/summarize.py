#!/usr/bin/env python3
"""Recompute historical evidence figures only; no network, writes or hardware changes."""
import json
from pathlib import Path
E=Path(__file__).resolve().parents[2]/'evidence'
def load(name):return json.loads((E/name).read_text())
d=load('current-production-status.json')['current_production_configuration']
s=load('narration-screening.json')['batch_screening']['configurations']
fps=d['rendered_frames']/d['elapsed_seconds'];ratio=fps/d['fps']
gain=(s[2]['aggregateAudioPerWallSecond']/s[0]['aggregateAudioPerWallSecond']-1)*100
assert d['rendered_frames']>0 and d['elapsed_seconds']>0
print(json.dumps({'render_frames':d['rendered_frames'],'elapsed_seconds':d['elapsed_seconds'],'effective_fps':fps,'realtime_ratio':ratio,'batch_screening_improvement_pct':gain,'full_playback_independently_verified':False},indent=2))
