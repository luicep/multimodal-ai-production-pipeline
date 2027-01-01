# Troubleshooting

| Symptom | Check | Safe next test |
|---|---|---|
| Misaligned audio/visuals | Measured timestamp and frame-rate identity | Rebuild timing from approved physical audio; preserve source |
| Slow rendering | Stage timings, CPU decode, GPU memory, I/O | Compare same-quality cold/warm, one vs two devices |
| Cache false hit | Content digest and runtime/settings identity | Invalidate stale result; never skip physical verification |
| Low prompt adherence | Single mechanism vs baseline and rubric | Refine neutral instruction example, then verify output |
| Higher image API costs | Model ID, batch/tier, resolution, retries | Compare equal-quality fixtures and billed usage; request authorization |
| Missing or invalid media | Input identity, format and completion receipts | Stop and reconcile; don't invent replacement timing |

Do not share creative content, full proprietary prompts, media, provider keys or private queues. Do not turn on paid generation or remote workers just to run a benchmark.
