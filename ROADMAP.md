# Roadmap

This roadmap is directional and may change as the project is validated with developers.

## v0.1 — Useful baseline
- [x] Uniform frame-index sampling
- [x] Provider-neutral token/cost estimate helper
- [x] Unit tests for baseline utilities
- [ ] Video decoding and frame extraction
- [ ] CLI preview report
- [ ] Documented benchmark fixtures

## v0.2 — Better visual coverage
- [ ] Scene-change detection
- [ ] Near-duplicate frame detection
- [ ] Configurable maximum frames and sampling budgets
- [ ] Resolution and image-quality controls
- [ ] Side-by-side sampling preview

## v0.3 — Provider awareness
- [ ] Provider/model pricing configuration
- [ ] Provider-specific image/video input estimation
- [ ] Cost comparison reports
- [ ] Clear warnings when pricing data is stale or incomplete

## v0.4 — Developer experience
- [ ] Command-line interface
- [ ] Python package documentation and examples
- [ ] JavaScript/TypeScript package exploration
- [ ] CI, release automation, and contribution templates

## Validation goals
- Compare frame-selection strategies on representative video types
- Measure estimated input cost alongside task accuracy
- Publish reproducible benchmarks with model, provider, and pricing assumptions
- Avoid claiming savings without a documented baseline
