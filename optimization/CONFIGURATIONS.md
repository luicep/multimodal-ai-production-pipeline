# Configuration and model usage

| Capability | Model families evaluated or used in workflows |
|---|---|
| Language and reasoning | GPT, Qwen, Gemma, Inkling, Magidonia |
| Speech synthesis | MOSS-TTS, VoxCPM2, Kokoro, Pocket TTS |
| Image generation | Gemini / Nano Banana, Anima, FLUX, Qwen Image Omni, ERNIE-Image, MiniMax H3 Image, Ideogram, Krea, Z-Image Turbo, Illustrious XL, MOSS Image, Kromoss |
| Video generation | LTX 2.5, MiniMax H3 Video, Wan 2.2 Animate |
| Visual refinement | Resolution and quality optimization; implementation withheld |

This inventory covers practical research and workflow development reported by the project owner. It does not identify which model generated a published excerpt or establish production qualification for every model.

## Recorded rendering benchmark

The December 29 render used one AMD Radeon AI PRO R9700 at 1280 × 720, 60 fps, with 235 input images and 481,867 frames. The input assets had already been generated. The measured 904 seconds covers video rendering, not model generation. Exact creative model configurations remain private.

Hardware-adaptive: compare CPU-bound and GPU-bound stages separately. Hold dimensions, frame rate, encoder and quality requirements constant; measure elapsed time, VRAM and resource use. When evaluating a local generation model, choose an upstream-supported configuration appropriate to available VRAM and validate it on neutral inputs. For cloud APIs, measure latency, cost, output quality and retry behavior independently.

[Benchmark records](BENCHMARKS.md) · [Recorded settings](../configs/recorded-production-settings.json) · [Model research](../evidence/prompt-and-research-records.json)

[ComfyUI](https://docs.comfy.org/) · [MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) · [FFmpeg](https://ffmpeg.org/ffprobe.html)
