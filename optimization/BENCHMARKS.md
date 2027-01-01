# Production measurement and research

| Recorded value | Outcome |
|---|---:|
| Source images | 235 |
| Rendered frames | 481,867 |
| Frame rate | 60 fps |
| Recorded render wall time | 904 s (15m 04s) |
| Effective processed frames / wall second | 533.04 |
| Effective real-time ratio | 8.884× |

The Dec 29 checkpoint records technical completion on a single R9700, not distributed original MP4 playback verification. The 1280×720 / 60 fps route is separate from the independent local generation workflow.

Historical speech batch screening (balanced duplicated requests, one run/config, includes first-request initialization; no production admission):

| Batch limit | Audio generated seconds | Wall seconds | Audio / wall second |
|---:|---:|---:|---:|
| 1 | 201.76 | 68.047 | 2.9650 |
| 2 | 209.12 | 51.335 | 4.0736 |
| 3 | 185.52 | 34.926 | 5.3119 |

Batch 3 vs batch 1: approximately 79.15% higher reported normalized throughput, **not** a universal speed or quality gain. Historic controlled narration comparison 100.193 to 69.189 seconds represents approximately 30.94% lower elapsed time, distinct from the synthetic batch screening. Source research on visual model candidates, GPT methods and rejected candidates remains a separate stage, not proof of deployed model quality.

[Production status](../evidence/current-production-status.json) · [Narration screening](../evidence/narration-screening.json) · [Historical records](../evidence/recruiter-source-records.json) · [Render receipts](../evidence/full-render-receipts.json). Recompute using `python3 optimization/tools/summarize.py`.
