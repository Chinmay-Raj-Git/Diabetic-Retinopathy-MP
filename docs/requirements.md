# Phase II requirements

The project will let a screening operator submit one fundus photograph, inspect a five-stage research prediction and review a visual explanation. The first milestone builds the frontend with synthetic fixtures. A later integration milestone enables inference only after a trained and evaluated model is available.

| ID | Requirement | Acceptance check |
| --- | --- | --- |
| UI-01 | Accept one color retinal fundus JPEG or PNG up to 10 MiB. Show a preview and allow replacement before submission. | File picker and drag-and-drop work, the same file can be selected again, and invalid type or size has a clear message. |
| UI-02 | Show the grade, model score, explanation and review status. Provide an original/overlay toggle when an overlay is available. | All five labels render correctly. Low-quality, unavailable explanation, unavailable service, empty and pending states render without stale results. |
| UI-03 | Present the tool as a research screening aid. Distinguish fixture mode visibly. | The result clarifies that the score comes from the model and the overlay highlights areas that influenced it. A model grade alone never tells users to skip eye care. |
| API-01 | Expose health and versioned screening routes. Enforce upload limits at the server before decoding and validate decoded formats and safe pixel limits. | Contract checks cover readiness, valid input, wrong format, invalid bytes, oversize input and model unavailable. |
| ML-01 | Preprocess images once and run the parallel architecture on the same tensor. | A versioned training and inference transform passes a fixed-input parity check. Output is five finite logits in the agreed label order. |
| ML-02 | Version dataset manifests and prevent leakage. | Validate patient separation when possible, document missing IDs and duplicates, and confirm that a full holdout never contributes to training, tuning or calibration. |
| ML-03 | Return a calibrated score and an aligned Grad‑CAM overlay, with an explicit explanation status. | Model bundle records calibration and its held-out quality. Verify map and image geometry on a fixture and report overlay failures. |
| ML-04 | Support an ungradable result and configurable review rules. | An ungradable image returns no grade. Low-confidence review thresholds and any referral rule are validated and approved before use with operators. Until then, show professional review without grade-based referral logic. |
| EV-01 | Measure grading, cross-dataset generalization, explanation alignment and runtime. | Save frozen manifests, configuration, seeds, metric results and examples for hybrid and both single-branch baselines. Report actual results with comparisons and uncertainty. |
| NFR-01 | Keep the first demo local and use public research images. Keep uploads out of application storage and logs. | With logging enabled, verify that request logs omit file content and identifying details and that temporary upload files are closed promptly. |
| NFR-02 | Make the operator workflow usable from keyboard and on narrow screens. | Test upload, errors, overlay toggle and reset by keyboard. Announce status changes to assistive technology and communicate stage and errors with text. |

The model label order is **0 No DR, 1 Mild, 2 Moderate, 3 Severe, 4 Proliferative DR**. Image quality is a separate outcome. The slide figures and IEEE ranges are hypotheses for comparison with measured performance.

## Build sequence

1. **Frontend.** Build the upload, preview and result workflow with React + TypeScript + Vite. Use the shared contract and synthetic fixtures. Verify all UI states before connecting inference.
2. **API and inputs.** Implement bounded uploads, image decode and preprocessing. Test the API contract using public research images.
3. **Training and inference.** Prepare APTOS 2019 manifests and both baselines. Train the hybrid, calibrate the score, integrate Grad‑CAM, and connect the frontend to real responses.
4. **Evaluation and demo.** Add the external datasets, run the frozen evaluation plan, benchmark latency and package a reproducible local demo with the evaluation report.
5. **Later extension.** Report history and user accounts, persistent storage, offline deployment and hospital integration require their own review and implementation.
