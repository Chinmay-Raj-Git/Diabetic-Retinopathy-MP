# Screening API v1

During scaffolding `GET /api/v1/health` returns HTTP 200 with `{"status":"ok","model_ready":false}`. `POST /api/v1/screenings` always returns HTTP 503 until model inference is available. The frontend can implement against the target contract below using fixtures.

## Submit a fundus photograph

`POST /api/v1/screenings` uses `multipart/form-data` with one field named `image`. Accept JPEG or PNG up to 10 MiB. Use relative `/api/v1` routes and add a Vite development proxy to `http://127.0.0.1:8000` during frontend implementation.

### Success, HTTP 200

| Field | Graded result | Ungradable result |
| --- | --- | --- |
| `status` | `graded` | `ungradable` |
| `grade` | Integer from 0 through 4 | `null` |
| `label` | No DR, Mild, Moderate, Severe or Proliferative DR, in grade order | `null` |
| `confidence` | Model score from 0 through 1 | `null` |
| `review_status` | `professional_review` or `manual_review` | `retake_or_review` |
| `explanation.status` | `available` or `unavailable` | `not_applicable` |
| `explanation.overlay_data_url` | PNG data URL when available, otherwise `null` | `null` |
| `message` | Short explanation and review guidance | Retake or request professional review |
| `model_version` | Version of the loaded inference bundle | Same version |

Assign `manual_review` for validated low-confidence rules and `professional_review` for other graded research results. A PNG overlay carries the orientation and aspect ratio of the decoded original, so it can replace the preview when toggled. Display confidence as a percentage with a model-score label.

### Errors

Errors use `{"detail":{"code":"MODEL_UNAVAILABLE","message":"The screening model is not available."}}` or the equivalent codes below.

| HTTP status | Code | UI response |
| --- | --- | --- |
| 413 | `IMAGE_TOO_LARGE` | Select a smaller image |
| 415 | `UNSUPPORTED_IMAGE_TYPE` | Select a JPEG or PNG |
| 422 | `INVALID_IMAGE` | Replace the missing or unreadable image |
| 503 | `MODEL_UNAVAILABLE` | Explain that screening is unavailable and preserve the selection |
