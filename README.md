# DR Project

Research prototype for five-stage diabetic retinopathy (DR) grading from a single retinal fundus photograph. This is a Phase II project for screening decision support and offline evaluation.

## Project layout

| Path | Purpose |
| --- | --- |
| [docs/requirements.md](docs/requirements.md) | Requirements, acceptance criteria, and build sequence |
| [docs/architecture.md](docs/architecture.md) | Selected model, application design, and evaluation protocol |
| [contracts/screening.md](contracts/screening.md) | Frontend and API contract |
| [frontend/README.md](frontend/README.md) | Next milestone and fixture instructions |
| `backend/` | Runnable FastAPI service shell |
| [ml/README.md](ml/README.md) | Dataset, training, inference, and evaluation handoff |

## Run the service shell on Windows

From the project directory in PowerShell with Python 3.12 available:

```powershell
python -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
& .\.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8000
```

Open [API docs](http://127.0.0.1:8000/docs) or check readiness from a second terminal.

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/v1/health
```

The health response reports `model_ready: false`. The screening endpoint responds with HTTP 503 until a trained model is integrated. Frontend work can start using the synthetic fixture in `frontend/fixtures/`.
