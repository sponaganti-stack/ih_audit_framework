# ih_audit_framework

Starter repository for a stage-level ETL audit framework. This initial README-only commit bootstraps the empty repository; add the VS Code settings, local package, tests, and CI workflow in a follow-up feature branch.

## Local setup

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

DynamoDB is intentionally excluded. Do not commit credentials, AWS keys, Terraform state, or customer data.
