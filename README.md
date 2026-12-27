# The Mentalist — Automated MLOps

Existing AML algorithms are preserved. The notebook is adapted for unattended execution and patient input logging is disabled. No clinical use or public deployment is intended.

## GitHub Actions
1. Create a private repository and upload all files, including `.github/workflows/mlops.yml`.
2. In Settings → Secrets and variables → Actions, configure `KAGGLE_USERNAME` and `KAGGLE_KEY` if needed for the original dataset downloader.
3. Open Actions → Mentalist MLOps → Run workflow. CI runs on pushes and pull requests; full training runs manually and Mondays at 02:00 UTC (03:00 Tunisia).
4. After successful training and acceptance tests, the delivery job builds Docker and checks the API health endpoint. Download the validated Docker image artifact. No public deployment is performed.

## Local execution
Use Python 3.11. `pip install -r requirements.txt`, then `python pipeline.py --check` or `python pipeline.py` for full training. Set DATASET_DIR to an existing dataset folder if desired. The notebook downloader otherwise retrieves the original datasets. Keep datasets and executed notebooks local; they may contain sensitive records.

## Limitations
CI checks syntax and notebook structure, not model quality. Full training requires all 17 datasets and may exceed hosted runner time limits. Dependencies are proposed pins, not a verified environment. Existing scientific comparisons and model selection methodology are unchanged. No automatic clinical promotion or external deployment is configured. The weekly schedule is a chosen default. The original monitoring script requires logs, which are disabled for privacy.
