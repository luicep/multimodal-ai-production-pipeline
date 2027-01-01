# Configuration reference

## Recorded original production route

| Parameter | Recorded value |
|---|---|
| Speech engine | Speech generation (exact production selection withheld) |
| Image route | Cloud-generated assets (exact model configuration withheld) |
| Renderer | Single AMD Radeon AI PRO R9700 |
| Output | 1280 × 720, 60 fps |
| Captions | Off |
| Source images | 235 |
| Frames | 481,867 |
| Render elapsed time | 904 s |

See [production record](../evidence/current-production-status.json) for the accepted optimizations and source fingerprints. This is a recorded result, not a complete export of runnable private app settings. The independent local generation route has different qualification boundaries.

## Reuse the method

- Keep source text approved and versioned before generating media.
- Generate narration, certify the physical audio, and derive timestamps from measured alignment.
- Preserve immutable request identities and approve any paid image generation before sending requests.
- Validate image-pack compatibility and exact audio identity before rendering.
- Compare single and dual GPU routes at the same quality settings; the original production retained one GPU.
- Preserve encoded video while attaching derived audio when a separate sound-design pass is needed.
- Inspect [the production samples](../demo/README.md) for a short example of the rendered result. The complete production and proprietary instructions remain private.

Do not assume these values constitute a qualified local image-generation workflow or independent full playback review.
