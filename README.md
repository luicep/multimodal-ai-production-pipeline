# Automated Audiovisual Production Pipeline

Designed and optimized an end-to-end AI production system that transforms written text or manuscripts into fully generated audiovisual content: narration, illustrations, cinematic movement, visual effects and synchronized video.

The modular architecture combines language models, speech synthesis, image-generation APIs, local GPU infrastructure and automated rendering. It is designed to adapt to different genres, narration styles, visual aesthetics, production lengths and client requirements, with an emphasis on consistency, repeatability and efficient resource use.

## System at a glance

![Manuscript to language-model direction, speech generation and illustrations, composition and GPU rendering; 8.88 times real-time rendering](assets/engineering-overview.png)

GitHub maintains versioned instructions, engineering standards, approved decisions and QA procedures throughout the workflow. The pipeline supports interchangeable model families and is designed to accommodate different creative and hardware requirements.

Rendering time excludes upstream text, speech and image generation. The December 29 run used cloud-generated image assets; independent local generation has separate qualification requirements. The full original MP4 is not distributed or independently playback-verified; the published samples are short excerpts.

<details>
<summary>Recorded measurements and benchmark scope</summary>

| Recorded result | Meaning |
|---|---|
| **2 h 13 m 51 s** | Recorded rendered media |
| **15 m 04 s** | Video rendering time on one Radeon AI PRO R9700 |
| **8.88× real time** | Recorded video rendering speed at 720p60 |
| **481,867 frames** | Recorded long render |
| **30.94% less elapsed time** | Separate controlled narration comparison |

</details>

## Model research and integration

| Capability | Model families evaluated or used in workflows |
|---|---|
| Language and reasoning | GPT, Qwen, Gemma, Inkling, Magidonia |
| Speech synthesis | MOSS-TTS, VoxCPM2, Kokoro, Pocket TTS |
| Image generation | Gemini / Nano Banana, Anima, FLUX, Qwen Image Omni, ERNIE-Image, MiniMax H3 Image, Ideogram, Krea, Z-Image Turbo, Illustrious XL, MOSS Image, Kromoss |
| Video generation | LTX 2.5, MiniMax H3 Video, Wan 2.2 Animate |
| Visual refinement | Resolution and quality optimization; implementation withheld |

This inventory covers practical research and workflow development reported by the project owner. It does not identify which model generated a published excerpt or establish production qualification for every model.

## Project presentation

<p align="center">
  <a href="presentation/multimodal-ai-pipeline-case-study.pdf"><img src="assets/previews/01-cover.png" width="62%" alt="Open the project case study (PDF)"></a>
</p>

<p align="center"><a href="presentation/multimodal-ai-pipeline-case-study.pdf"><strong>Read the full case study (PDF)</strong></a></p>

## Production Samples

These excerpts come from a client project with specific requirements for narration style, visual aesthetics, pacing and cinematic effects. I adapted and optimized the pipeline to meet those requirements while maintaining consistent output and production efficiency.

The creative style reflects this client's brief, not a limitation of the pipeline.

### Research — 17 seconds
Narration-led visual progression and detailed illustrations.

[Open or download Research](demo/research.mp4)

https://github.com/user-attachments/assets/8aeb7145-67cd-44f3-93bd-ba412f505ad3

### Experimentation — 19 seconds
Narration, visual effects and sustained scene composition.

[Open or download Experimentation](demo/experimentation.mp4)

https://github.com/user-attachments/assets/ffb19262-2c7f-413c-a6ab-33e390d7d67b

## Engineering contributions

| Engineering area | Contribution |
|---|---|
| **Model integration** | Cloud and local model integrations; comparative multimodal research and workflow development. |
| **Prompt and context engineering** | Iterative model-specific instructions, structured output, source fidelity and visual continuity. |
| **Pipeline automation** | Source-bound timing, asset identity, recovery, composition and rendering. |
| **Performance engineering** | Compare workload configurations, measure throughput, optimize decoding and cache reuse. |
| **Quality assurance** | Validate audio and visual compatibility, output receipts and reusable GitHub-controlled standards. |

## Technical resources

| Purpose | Resources |
|---|---|
| **Reproduce and tune** | [Hardware-adaptive guide](optimization/README.md) · [Benchmarks](optimization/BENCHMARKS.md) · [Test methodology](optimization/METHODOLOGY.md) |
| **Configure and operate** | [Practical configuration](docs/CONFIGURATION.md) · [Configuration reference](optimization/CONFIGURATIONS.md) · [Engineering workflow and QA](docs/WORKFLOW.md) |
| **Inspect evidence** | [Technical results](findings/PROJECT_RESULTS.md) · [Evidence index](evidence/EVIDENCE_INDEX.md) · [Demonstration and verification](demo/README.md) |

I maintain planning, engineering standards and accepted decisions in GitHub. Each change is scoped against current requirements, validated and documented for reuse.

<details>
<summary>Detailed investigation, source references and supporting records</summary>

- [Detailed investigation (PDF)](presentation/technical-investigation.pdf)
- [Clickable sources and evidence links](references/SOURCES.md)
- [Community references and engineering decisions](references/COMMUNITY-REFERENCES.md)
- [Model and prompt research](evidence/prompt-and-research-records.json)
- [Current completed production record](evidence/current-production-status.json)
- [Long render evidence](evidence/full-render-receipts.json)

Run the packaged evidence check with Python 3:

```sh
python3 verify_evidence.py
```

This checks exported evidence, not an independent rerun of the historical production workload. The excerpts show rendered output, not an independent model or rendering benchmark. Private project content and exact proprietary instructions are withheld.

</details>
