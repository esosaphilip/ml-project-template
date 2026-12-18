# Production Checklist

Tick each item when it is really done. Delete items that do not apply to this project.

## 1. Basics
- [ ] Core flow works end to end (raw data → prediction), including edge cases
- [ ] Code in `src/`, not only in notebooks
- [ ] Dependencies pinned in `requirements.txt`, dev tools in `requirements-dev.txt`
- [ ] Code formatted and linted (ruff, pre-commit)
- [ ] Tests written and passing (pytest)
- [ ] CI runs lint + tests on every push (GitHub Actions)
- [ ] Config and secrets in `.env`, never in code (`.env.example` provided)
- [ ] Logging instead of print statements
- [ ] Runs in Docker
- [ ] README explains: problem, data source, how to run, results

## 2. Security
- [ ] No secrets, API keys or personal data in the repo or its git history
- [ ] Dependencies scanned for vulnerabilities (pip-audit / Dependabot)
- [ ] Personal data anonymised or pseudonymised before training (GDPR)
- [ ] Model files loaded only from trusted sources (no unknown pickle files)
- [ ] Prediction API validates input (Pydantic) and has auth + rate limiting

## 3. Data
- [ ] Raw data never edited by hand; processed data created by code
- [ ] Data source and how to get it documented
- [ ] Data validated with a schema (Pandera)
- [ ] Data versioned or snapshotted (DVC or dated copies)
- [ ] Random seeds fixed (train/test split and model)

## 4. Model
- [ ] Simple baseline model built and beaten
- [ ] Metric chosen to match the business goal (not just accuracy)
- [ ] Evaluated on a held-out test set the model never saw
- [ ] Checked for bias across important groups
- [ ] Preprocessing inside an sklearn Pipeline (same code in training and serving)
- [ ] Experiments tracked (MLflow)
- [ ] Model versioned in a registry (MLflow Model Registry)
- [ ] Predictions explainable where needed (SHAP)

## 5. Serving & Monitoring
- [ ] Model served as an API (FastAPI) or batch job
- [ ] Health check endpoint
- [ ] Prediction inputs and outputs logged
- [ ] Data drift monitored (Evidently)
- [ ] Live performance compared with real outcomes
- [ ] Retraining process defined (manual steps or automated pipeline)
- [ ] Rollback to the previous model version possible
