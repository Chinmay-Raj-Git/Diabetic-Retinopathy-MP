# Architecture decision

Use a **parallel ResNet‑50 and ViT‑Base/16 with feature concatenation and Grad‑CAM**, served by a single local FastAPI application. Use React, TypeScript and Vite for the web interface and PyTorch/torchvision for model development and inference. Keep training and evaluation separate from the request path. Start with per-image, synchronous requests and an in-memory result flow. The project can later add persistence behind the API if report history becomes a requirement.

```mermaid
flowchart LR
    A[React upload and preview] --> B[FastAPI validation]
    B --> C[Shared preprocessing]
    C --> D[ResNet-50 spatial features]
    C --> E[ViT-Base/16 global embedding]
    D --> F[Pool and concatenate embeddings]
    E --> F
    F --> G[Linear head with five logits]
    D --> H[Grad-CAM on final convolutional stage]
    G --> H
    G --> I[Grade and calibrated score]
    H --> I
    I --> J[React results and overlay]
```

## Model and inference

1. Decode and orient JPEG or PNG to RGB. Isolate the retinal field, denoise, apply luminance CLAHE, resize with aspect ratio preserved and pad to 224 × 224, then apply ImageNet normalization. Record the geometry for overlay alignment. Version the pipeline and use it identically for evaluation and inference. Apply rotations, flips and brightness/color jitter only in training.
2. Initialize both branches from ImageNet weights. Use the ResNet‑50 final convolutional stage and global average pooling for a 2,048-dimensional local embedding. Use the ViT‑Base/16 final class-token embedding for a 768-dimensional global representation. Concatenate to a 2,816-dimensional vector and pass it through a linear head with five outputs. Start with class-weighted cross-entropy using weights from the training split.
3. Produce the grade from the fused logits. Fit temperature scaling on a separate validation partition and record calibration quality before presenting the model score. Package preprocessing, label order, model weights, calibration and version together. Refuse inference when the bundle is absent or incompatible.
4. Generate Grad‑CAM from the predicted **fused** class logit with respect to the ResNet final spatial feature maps. Reverse padding and cropping when projecting the heatmap back onto the image. Label the overlay as the CNN branch's contribution to the fused prediction. Retain the prediction if a heatmap fails and explicitly mark the explanation unavailable.
5. Keep the prototype local and use public research images. Reject files that cannot be decoded and keep image gradability and score thresholds configurable and subject to validation. Rejected or ungradable submissions show a review or retake state without a grade. A referral decision rule needs project-guide or eye-care review before activation.

## Datasets and experiment design

- Start with an APTOS 2019 training experiment and a reproducible split manifest. Add EyePACS, FGADR and IDRiD and verify each dataset's release, grade definition and access terms. For Messidor‑2, version the images and separately sourced reference grades, verify image-level matching and granularity, and report coverage. Include it in five-class evaluation only with compatible verified grades. [Messidor‑2 dataset provider](https://www.adcis.net/en/third-party/messidor2/)
- Keep both eyes and repeat visits together by patient where IDs exist. Preserve supplied split boundaries where required, record unavailable IDs, and check exact and near-duplicate overlap across partitions and datasets. Use a frozen manifest with dataset, image key, file hash, group ID when available, original label and mapped grade, split, and optional mask reference.
- Compare hybrid, ResNet‑50 only and ViT‑Base/16 only using identical splits. Compute QWK as the primary grading metric and report accuracy, per-grade precision/recall/F1, macro F1, one-vs-rest macro ROC AUC when defined, calibration and the confusion matrix. Report class support and Severe/Proliferative recall explicitly. Freeze settings before testing and rotate whole eligible datasets as holdouts.
- Use matched runs over at least five seeds or folds for the planned CNN and ViT comparisons. Report effect sizes and bootstrap 95% intervals using patient groups when available. Use paired Wilcoxon for QWK and Friedman with appropriate post-hoc comparisons across eligible holdouts when the tests' assumptions and data support them. Control multiplicity with Holm for families of comparisons. Use paired DeLong only for prespecified binary AUC comparisons with suitable paired data.
- Compare Grad‑CAM IoU and pointing-game hit rate with FGADR lesion masks and a random-map control. Select heatmap thresholds on validation data. Measure parameters and single-image latency on named hardware with and without Grad‑CAM. The latter comparison measures serving overhead since Grad‑CAM is post-hoc.

## How the sources informed this decision

- **IEEE_D23_Batch.docx**, Proposed Methodology and Expected Results, specifies the parallel design, ResNet‑50 plus ViT‑Base/16, shared five-class task, dataset holdouts and evaluation plan.
- **DR_Patent_Specification.docx**, Detailed Description and claims, resolves the fusion design as concatenation before classification. The transportation and LSTM paragraph is outside the DR scope established by the same document's claims and figure.
- **D23_FINAL REVIEW.pptx**, slides 8–12, confirms the grading and explainability flow. Slide 12 also depicts report history and patient data storage. Place those in a later persistence milestone. Slide 10's QWK 0.90 and AUC 0.97 are projected research targets.
- **literature review final Rubrics.docx** sets academic review criteria. Use it to organize project evidence, paper and presentation. It supplies no application behavior.

Implementation references: [Torchvision model catalog](https://docs.pytorch.org/vision/main/models.html), [ViT‑Base/16 weights and input dimensions](https://docs.pytorch.org/vision/main/models/generated/torchvision.models.vit_b_16.html), [FastAPI file uploads](https://fastapi.tiangolo.com/tutorial/request-files/), [Vite React and TypeScript setup](https://vite.dev/guide/).
