# Automated Audiovisual Production Pipeline

I developed a workflow that takes source material through narration, time-aligned visual planning and video composition. It uses existing models and engines as dependencies rather than claiming original model development.

## Current technical production

The December 29 production checkpoint and Studio record document the completed original cloud-image route: 235 reconstructed images, 481,867 frames at 720p60, one R9700, 904 seconds elapsed. The separate sound pass attaches audio without re-encoding the original video. See [current production record](../evidence/current-production-status.json). The independent local visual path has its own qualification status.

## How it works

Source material → narration → measured timing → visual asset preparation → video composition → output verification.

I worked on source-bound scheduling, cache identity, GPU workload management, render integration and output validation.

## Results

| Workload | Collected evidence |
|---|---:|
| Initial test episode | 20,712 frames; 345.2 seconds |
| Initial test render | 144.64 seconds wall time (2.39× real time) |
| Verified image histories in earlier test | 30/30 |
| Dec 29 long render receipt | 481,867 frames; 8,031.12 seconds (2 h 13 min 51 s) |

The first render is corroborated by separate receipts matching the output hash. The Dec 29 receipt records frames and duration; the final MP4 was not located by the collector. A separate audio timing receipt and WAV metadata agree on approximately 8,031.12 seconds, but this does not prove a shared file identity. No full decode, visual review or release approval is implied.

[Long render receipt excerpts](../evidence/full-render-receipts.json) · [Earlier test and optimization evidence](../evidence/previous).

## Check the evidence
Run `python3 verify_evidence.py` from this directory. It checks the exported evidence and recalculates measurements, not the original workload. [Actual verifier output](../evidence/verification.txt).

## Investigation progression

The expanded presentation and [evidence index](../evidence/EVIDENCE_INDEX.md) document the intermediate experiments, interpretation, and remaining validation actions. Selected new excerpts are derived from the original private archive and identified by original file hash.

The early [narration screening](../evidence/narration-screening.json) was a single-run, listening-pending experiment. The later compact comparison reports initial listening required and the subsequent P07 qualification records owner listening approval without production release.

## Architecture and operation

The production workflow connects approved written text, generated speech, visual planning, generated images and deterministic GPU rendering. It measures the media timing and validates compatible inputs before rendering. A separate audio post-production pass can preserve the original encoded video.

Independent local generation was evaluated separately and has its own execution and validation requirements. Full independent end-to-end GPU requalification remains pending.

The estimated render GPU electricity example assumes 0.30 kW for 904 s at $0.12/kWh: **$0.00904**, calculated as 904/3600 × 0.30 × 0.12. This is a hypothetical GPU-only estimate, not a measured whole-system cost, actual invoice or complete production cost. API prices/settings, host power and labor are separate. No original full media or private prompts are embedded in the presentation.

### Architecture source references

- [Accepted-source and speech architecture](../evidence/recruiter-source-records.json)
- [Separate local model research](../evidence/recruiter-source-records.json)
- [Measured local-to-original handoff](../evidence/recruiter-source-records.json)
- [Cloud image operator](../evidence/recruiter-source-records.json)
- [Deterministic renderer](../evidence/full-render-receipts.json)
- [Dec 29 actual render and optimization record](../evidence/full-render-receipts.json)

The linked evidence contains sanitized summaries and original source fingerprints. The complete implementation remains private.
