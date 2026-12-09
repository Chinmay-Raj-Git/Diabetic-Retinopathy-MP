# Model development

Implement dataset adapters, shared preprocessing, the two baselines and the hybrid described in the [architecture decision](../docs/architecture.md). Start with an APTOS 2019 manifest and a repeatable split before downloading pretrained weights or training. Use a GPU for model development when available and benchmark the eventual CPU demo separately.

Keep raw datasets in `ml/data/`, weights in `ml/checkpoints/` and private training logs in `ml/runs/`. The project ignores these paths. A repeatable run needs a recorded dataset release, split manifest, random seeds, preprocessing version, dependency versions, weights, and metrics. The serving bundle also needs the ordered label map and validation-fitted calibration.
