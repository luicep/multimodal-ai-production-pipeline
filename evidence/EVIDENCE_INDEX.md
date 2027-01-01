# Case study evidence

Current presentation navigation. The original detailed evidence register below retains its exhibit numbering.

| Slide | Topic |
|---:|---|
| 1 | Cover / introduction |
| 2 | A working end-to-end audiovisual pipeline |
| 3 | Turning long text into video is a coordination problem |
| 4 | Each model has a different role |
| 5 | Cloud and local execution use separate routes |
| 6 | GPT turns source text into usable instructions |
| 7 | How the instruction framework evolved |
| 8 | Narration requires continuity across large jobs |
| 9 | Speech quality depends on how text is authored |
| 10 | I grounded the timeline in actual audio |
| 11 | Cloud images require controlled API transactions |
| 12 | Compute location changes cost and control |
| 13 | The local route manages hardware stage by stage |
| 14 | Model research spans images and video |
| 15 | Visual research informed model selection |
| 16 | Iterative prompt engineering |
| 17 | Visual consistency required structured evaluation |
| 18 | Different visual models need different controls |
| 19 | Model research includes rejected approaches |
| 20 | Visual guidance still needed quality review |
| 21 | The renderer is a deterministic graphics pipeline |
| 22 | Different workloads use different resources |
| 23 | I rendered a complete short test before scaling |
| 24 | Narration was another performance constraint |
| 25 | I checked the candidate on real narration |
| 26 | Verification itself became a performance bottleneck |
| 27 | Two GPUs did not make the tested render faster |
| 28 | Sound design preserves the original video |
| 29 | Audio post-production is a separate operation |
| 30 | Compatible artifacts converge at rendering |
| 31 | The optimized pipeline completed a full render |
| 32 | Each stage has its own acceptance checks |
| 33 | GitHub turns instructions into reusable procedures |
| 34 | Sources and original evidence |

[Production samples and verification](../demo/README.md) · [Community references](../references/COMMUNITY-REFERENCES.md)

## Current production and governance

[Current production checkpoint summary](current-production-status.json) · [GitHub planning and versioned standards](workflow-governance.json).

## Detailed investigation exhibit register

# Evidence index

Presentation exhibits trace to selected sanitized records and source excerpts. Conceptual diagrams illustrate the tested architecture, rather than documenting an unrecorded live event. Original raw evidence remains private.

## E01 - The lab: each stage depends on the previous stage

**Observed result:** Earlier records contain source-unit counts, measured PCM frames, verified image histories and rendering receipts.

**Interpretation and next step:** Start by demonstrating that the timing is tied to actual sound rather than invented timestamps.

**Evidence:** [evidence/previous/source-excerpts.json](previous/source-excerpts.json)

## E02 - Ground the timeline in measured narration

**Observed result:** The source alignment record reported a completed run with no synthetic timing generation. Listening and production approval were still false.

**Interpretation and next step:** Use the time-aligned units to verify the visuals that will be assigned to the timeline.

**Evidence:** [evidence/previous/measurements.json](previous/measurements.json)

## E03 - Verify visual identities before composition

**Observed result:** The collected evidence verifies 30 image histories. It does not certify artistic quality or that every future image will match.

**Interpretation and next step:** With source timing and asset identity accounted for, render both segments into a complete test output.

**Evidence:** [evidence/previous/source-excerpts.json](previous/source-excerpts.json)

## E04 - Render a complete timed test before scaling

**Observed result:** The final frame count was 20,712, or 345.2 seconds at 60 fps. The renderer took 144.64 seconds, roughly 2.39 times real time.

**Interpretation and next step:** Check independent receipts for a matching output identity, rather than trusting one progress message.

**Evidence:** [evidence/previous/render-log-excerpt.txt](previous/render-log-excerpt.txt), [evidence/previous/measurements.json](previous/measurements.json)

## E05 - Cross-check the rendered result

**Observed result:** The earlier records agree on output hash and frame count, and an audio-source hash matches the alignment record. The test was not a release approval.

**Interpretation and next step:** The full render path has evidence. Improve the narration workload without changing the intended source or approval boundary.

**Evidence:** [evidence/previous/source-excerpts.json](previous/source-excerpts.json)

## E06 - Screen two ways to process speech generation

**Observed result:** The SDPA configuration produced 10.66% more audio per elapsed second in this screening test. Audio durations differed; listening and kernel-level qualification were pending.

**Interpretation and next step:** Use the screening result as a candidate, then evaluate whether grouping requests improves throughput.

**Evidence:** [evidence/narration-screening.json](narration-screening.json)

## E07 - Increase batch size in a controlled experiment

**Observed result:** In the original screening, batch 3 produced 1.79 times the audio per wall second of batch 1. One run per configuration, and generated audio durations differed.

**Interpretation and next step:** The synthetic screening is useful, but an actual multi-request narration test is needed to assess the next candidate.

**Evidence:** [evidence/narration-screening.json](narration-screening.json)

## E08 - Test a larger batch on a real narration excerpt

**Observed result:** The candidate took 30.94% less elapsed time. The initial report required listening; a later linked qualification record states owner listening approved, production release false.

**Interpretation and next step:** Retain separate quality and release gates. Next, examine how far the later long render progressed.

**Evidence:** [evidence/previous/source-excerpts.json](previous/source-excerpts.json)

## E09 - December 29: examine a much longer render record

**Observed result:** The later video receipt and separate audio timing receipt agree to within 0.01 seconds. No final MP4 was recovered or linked by hash to that audio.

**Interpretation and next step:** A full media decode and visual/audio review are still needed before treating that longer run as release-qualified.

**Evidence:** [evidence/full-render-receipts.json](full-render-receipts.json), [evidence/previous/measurements.json](previous/measurements.json)

## Verification
Run `python3 verify_evidence.py` to check the retained exported evidence. This does not replay the original workload. Additional selected screening and design records include the original source SHA-256 where available.

- [Actual versioned prompt and model research excerpts](prompt-and-research-records.json): selected GitHub materials, exact source paths and Git blob SHAs, historical and candidate status included.
