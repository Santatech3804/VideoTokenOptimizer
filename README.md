# VideoTokenOptimizer

**Reduce the cost of sending video to multimodal AI models.**

> Status: Pre-release / Experimental · API: subject to change

Video-enabled AI applications can become expensive because providers commonly process video as sampled frames, image inputs, or tokens. Sending an entire video without understanding its visual structure can waste bandwidth and model budget.

**VideoTokenOptimizer** is an early-stage, provider-aware toolkit for preparing videos before they are sent to multimodal models. It aims to help developers select useful frames, avoid redundant visual information, tune image size, and estimate costs before upload.

## The problem

General-purpose video compression tools optimize file size and playback quality. They do not necessarily optimize for the way multimodal AI providers charge for video or image input.

This project explores that gap with:
- Configurable frame sampling
- Scene-change-aware sampling (planned)
- Near-duplicate frame detection (planned)
- Resolution and image-quality controls (planned)
- Provider-specific cost estimation (planned)
- A preview/report before upload

## Current status

This repository is a scaffold for active development. The first prototype includes a basic uniform frame-index sampler and a provider-neutral cost estimator interface. It does **not** upload videos or claim guaranteed savings.

## Quick start

Requires Python 3.10 or newer.

```bash
git clone https://github.com/Santatech3804/VideoTokenOptimizer.git
cd VideoTokenOptimizer
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1

pip install -e ".[dev]"
pytest
```

## Minimal example

```python
from video_token_optimizer import uniform_sample_indices, estimate_cost

indices = uniform_sample_indices(frame_count=900, every_n_frames=30)
print(indices)  # [0, 30, 60, ...]

estimate = estimate_cost(
    frame_count=len(indices),
    estimated_tokens_per_frame=250,
    price_per_million_tokens=3.0,
)
print(estimate)
```

The estimator is intentionally provider-neutral. Supply pricing and token assumptions from the provider/model you are using. Actual billing can vary by model, resolution, detail level, and provider rules.

## Design principles

1. **Cost transparency:** expose assumptions behind every estimate.
2. **Quality-aware optimization:** fewer frames should not silently mean loss of important events.
3. **Provider adapters:** keep provider pricing and input rules separate from core sampling logic.
4. **Local-first preparation:** analyze and prepare media locally before any optional upload integration.
5. **Reproducibility:** make sampling settings explicit and testable.

## Roadmap

See [ROADMAP.md](ROADMAP.md).

## Contributing

Early feedback, bug reports, benchmark ideas, and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Disclaimer

This project is experimental. Cost estimates are illustrative and are not billing guarantees. Always verify current provider pricing and input limits before using a model in production.

## License

MIT. See [LICENSE](LICENSE).
