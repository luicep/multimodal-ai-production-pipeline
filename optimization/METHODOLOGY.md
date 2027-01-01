# Benchmark methodology

1. Use a neutral owned source excerpt. Freeze text, output settings, approved media identities and timed instructions. Separate authoring quality from image or render speed.
2. For prompt research, test one mechanism at a time (schema constraints, reference/position grounding, continuity, retry). Score adherence, quality and consistency with a fixed rubric; retain anonymized aggregate evidence, not production prompts.
3. For image models compare the same task, output dimensions and quality; record seed where supported, model/revision, precision, sampler, steps, VAE, conditioning, CPU/GPU runtime, retries and cost. Do not compare unlike model tiers as if identical.
4. For speech use identical source and settings, measure audio seconds/wall second and quality separately. Compare batch and attention individually.
5. For rendering pin audio duration, frame rate, exact source images, visual settings and encoder; report reconstruction/decoding/composition/cache/encode times where recorded. Test cold/warm cache and single/dual GPUs separately. Validate expected frame count, physical file, source identities, duration and audio-video alignment.
6. Inspect [production excerpts](../demo/README.md) to assess the rendered output. To reproduce the timing method, derive scene durations from measured narration boundaries and calculate frame counts at the target frame rate; compare cumulative boundaries against the encoded duration. The full historical media is not a distributed fixture. Verify exported records with `python3 verify_evidence.py` and record limitations.

Measure paid API requests only with explicit authorization; never use actual private content in a shared benchmark.
