# Reference benchmarking environment

Historical inventory and owner-reported physical components; not a live health or security attestation. Benchmarks may predate the latest inventory. Match each receipt's date and actual settings.

| Component | Recorded configuration | Evidence status |
|---|---|---|
| Motherboard | ASRock X870E Taichi (AM5) | Dec 27 inventory |
| BIOS | 4.60 | Historical Dec 27 readback; current patch state not asserted |
| CPU | Ryzen 7 9800X3D, 8 cores / 16 threads | Dec 15 lab identity and Dec 27 inventory |
| GPUs | 2 × Gigabyte Radeon AI PRO R9700 AI TOP 32G, GV-R9700AI TOP-32GD | Owner identified; board revisions not confirmed |
| Architecture | RDNA 4 / gfx1201; 32 GB GDDR6 per card | Manufacturer specification; 64 GB aggregate is not unified VRAM |
| RAM | 64 GiB, 2 × 32 GiB DDR5, configured 6000 MT/s | Dec 27 inventory; exact vendor/model not recovered |
| Power supply | Super Flower LEADEX Titanium 1700 W (SF-1700F14HT reported) | Owner confirmed brand/wattage; label not independently inspected |
| Case | Lian Li O11 Dynamic EVO XL, inverted | Reported physical configuration |
| CPU cooling | Thermalright Frozen Warframe 360 Black, left-mounted 360 mm AIO reported | Exact variant not independently inspected |
| Storage | 2 × HP FX900 Pro 2 TB NVMe; one CPU-side and one chipset-side | Dec 27 inventory; no serials or mount paths disclosed |
| OS and compute | Fedora KDE (45 in Dec 15 receipt); ROCm active | Historical identity; precise ROCm, driver and framework builds must be captured per test |

The motherboard has two physical x16 slots, but the vendor specifies x8/x8 electrical operation with two graphics cards. Do not infer negotiated widths from advertised capability. Inspect link width/speed under workload and record only aggregate topology. Do not publish device bus identifiers, MACs or serials.

## Adapt your own environment

- Use usable memory **per device**, not just the sum of advertised VRAM. Reserve space for the runtime, temporary activations and cache.
- Distinguish model parallelism (one model spread across devices) from replication (independent jobs). Measure transfer overhead and actual device utilization.
- Separate model-load time, compute time, storage I/O and output processing. An NVMe upgrade only helps an I/O-bound stage.
- Measure GPU and whole-system power separately. PSU rating does not equal consumption. Do not assume the same thermal or voltage settings transfer between cards or cooling layouts.
- Verify GPU runtime/driver compatibility against the exact vendor matrix before installing; use supported defaults and a reversible test environment.

## Manufacturer references

- [ASRock motherboard specification and manual](https://www.asrock.com/MB/AMD/X870E%20Taichi/)
- [Gigabyte R9700 board](https://www.gigabyte.com/us/Graphics-Card/GV-R9700AI-TOP-32GD-rev-10)
- [Super Flower LEADEX Titanium](https://www.super-flower.com.tw/products-detail/LEADEX-TI/)
- [Lian Li chassis](https://lian-li.com/product/o11-dynamic-evo-xl/)
- [Thermalright cooler](https://www.thermalright.com/product/frozen-warframe-360-black/)
- [AMD ROCm documentation](https://rocm.docs.amd.com/)
