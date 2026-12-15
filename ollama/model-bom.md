# Ollama Model Bill of Materials

All models defined under `@ollama/modelfiles/`, excluding `-base` variants and anything under the `Excluded/` subfolder. Nothing deduped by context size — each remaining Modelfile appears as its own row. Vision status follows this rule: a `-vision` filename bundles the multimodal projector (includes vision); the same family without it does not. Context sizes are read directly from each Modelfile; `--` means no `num_ctx` was set and it falls back to Ollama's default of **8192**.

| Model | Type / Arch | Context | Vision?¹ | Decode (avg tok/s)² | Primary role | Main strength | Main weakness |
|---|---|---|---|---|---|---|---|
| fd-qwen3-coder-30b-bigC | MoE 30B-A3B · 48·128×top-8 | 81920 | No | 83.80 | Repo-sized code tasks | Huge context for whole-repo prompts; mature & reliable diff/JSON + tools+thinking | Slower prefill at that size on ~22 GB card; dense attention → big KV/token |
| fd-qwen3-coder-30b-smallC | MoE 30B-A3B · 48·128×top-8 | 32768 | No | 84.42 | Default coding agent | Balanced speed/context, "just works" | Less long-context headroom than bigC |
| fd-ornith1.5-35b-bigC | Hybrid MoE 35B-A3B · 40·256×top-8 | 98304 | No | 73.24 | Long-context / repo prompts | Tiny KV (~20 KB/token) → best long-context fit on one card | Novel arch, thinner ecosystem support |
| fd-ornith1.5-35b-smallC | Hybrid MoE 35B-A3B · 40·256×top-8 | 16384 | No | 79.47 | Default coding agent | Efficient, agentic RL recipe | Same novel-arch caveat; less context by default |
| fd-agents-A1-35B | qwen3_5_moe ~35B-A3B · ~40·256×top-8 | 16384 | No | 79.09 | Autonomous multi-step agents | Optimized for search→tool→verify chains | Narrow scope; weaker general knowledge |
| fd-agents-A1-35B-vision | qwen3_5_moe ~35B-A3B · ~40·256×top-8 | 16384 | **Yes** | 79.45 | Vision-enabled autonomous agents | Adds image input to chain reasoning | Smaller community than Qwen/Llama |
| fd-devstral-small-2-24b | Dense Ministral3 24B · 40 layers | 65536 | No | 27.13 | Single-card reliable coding agent | Predictable latency, strong diff precision | "Small" vs A3B MoEs; no expert-offload savings |
| fd-devstral-small-2-24b-vision | Dense Ministral3 24B · 40 layers | 65536 | **Yes** | 27.19 | Vision-enabled coding agent | Same reliability + image inputs | Larger KV (dense) than hybrid MoE at big context |
| fd-gpt-oss-20b | MoE MXFP4 · 24·32×top-4 | 65536 | No | 67.64 | Speed-first / tight-VRAM helper | Tiny (~12–13 GB) + big context, all-on-GPU fast | Less hard-reasoning breadth; offloading hurts it |
| fd-qwen3.8-27b-bigC | Dense ~27B | 98304 | No | 17.29 | Long-context mid-size coder | Big context, mature/stable ecosystem | Higher per-token cost than any A3B option |
| fd-qwen3.8-27b-smallC | Dense ~27B | 32768 | No | 17.26 | Simple dependable coder | Good general+code balance, stable | Longer contexts need downquantizing |
| fd-qwen3.5-9b | Dense ~9B | 32768 | No | 61.88 | Medium-complexity parallelizable helper | Fast (~6 GB base), lots of free space | Lower capacity than A3B MoEs |
| fd-qwen3.5-9b-vision | Dense ~9B | 32768 | **Yes** | 62.49 | Vision-enabled helper | Adds image input to a fast model | Same as dense 9B otherwise |
| fd-qwen3.5-4b | Dense ~4B | 16384 | No | 92.51 | Fast sub-agent / lightweight task | Very cheap & fast; ideal helpers | Limited capacity; hallucination-prone under pressure |
| fd-qwen3.5-4b-vision | Dense ~4B | 16384 | **Yes** | 92.57 | Fast vision sub-agent | Smallest/fastest with image support | Least capable option overall |
| fd-qwen4-35b | qwen4_moe ~A3B (arch unverified) | 32768 | No | 51.05 | Newer general MoE candidate | Efficient A3B footprint + Qwen ecosystem | ⚠️ Architecture/layer count unconfirmed — verify before relying |

## Notes on MoE offload (`LLAMA_ARG_N_CPU_MOE`)
This flag only affects genuine MoE models and is ignored by every dense model here:
- **Relevant:** `fd-qwen3-coder-*` (48 layers), `fd-ornith1.5-35b-*` (40 layers), `fd-agents-A1-*` (~40 layers, inferred from its Qwen3.5-35B-A3B base), `fd-gpt-oss-20b` (24 layers).
- **No-op (dense):** all `fd-devstral-small-2-*`, `fd-qwen3.8-27b-*`, `fd-qwen3.5-{4b,9b}` variants.
- Start near your total layer count to fully offload experts, then lower N until free VRAM drops below what your `num_ctx` needs plus a safety margin; that lowest-still-fits N is the throughput optimum. gpt-oss-20B should be left at 0 (all-on-GPU) since it already fits comfortably.
- The value is global per Ollama instance, so one setting over/under-tunes across this mix — consider separate instances or direct `llama-server` for true per-model control.

## Notes on context sizes
Context sizes read directly from each Modelfile file. All files set an explicit `num_ctx` except none — every model here has one defined (see the table).

## Notes on decode speed (`avg tok/s`)
Average generation rate ("Eval Rate", averaged across benchmark runs) pulled straight from `@ollama/benchmark_results.md`, not a relative estimate:

| Rank | Model | Avg tok/s |
|---|---|---|
| 🟢 Fastest | fd-qwen3.5-4b-vision | 92.57 |
| | fd-qwen3.5-4b | 92.51 |
| | fd-qwen3-coder-30b-smallC | 84.42 |
| | fd-qwen3-coder-30b-bigC | 83.80 |
| | fd-ornith1.5-35b-smallC | 79.47 |
| | fd-agents-A1-35B-vision | 79.45 |
| | fd-agents-A1-35B | 79.09 |
| | fd-ornith1.5-35b-bigC | 73.24 |
| | fd-gpt-oss-20b | 67.64 |
| | fd-qwen3.5-9b-vision | 62.49 |
| | fd-qwen3.5-9b | 61.88 |
| | fd-qwen4-35b | 51.05 |
| 🔴 Slowest | fd-devstral-small-2-24b-vision | 27.19 |
| | fd-devstral-small-2-24b | 27.13 |
| | fd-qwen3.8-27b-bigC | 17.29 |
| | fd-qwen3.8-27b-smallC | 17.26 |

Measured on **AMD Ryzen 5 5500 · 30 GiB RAM · Linux 6.17.0-41-generic · Intel Battlemage G21** (`100% GPU` for every model). Figures are per-model averages across the benchmark's runs; jitter (max−min token rate) is reported in the source and varies by model — e.g. `fd-ornith1.5-35b-bigC` shows ~15.6 tok/s jitter, so treat individual numbers as approximate. These reflect this card only and won't match a different GPU or VRAM headroom.

¹ Vision rule: `-vision` filename = bundled projector (includes vision); same family without it = text-only, no encoder. `fd-gpt-oss-20b`, all `fd-qwen3-coder-*`, and all `fd-qwen3.8-*` have no vision variant at all → every one is "No."
