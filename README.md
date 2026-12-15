# ih_audit_framework

Starter repository for a stage-level ETL audit framework. This setup branch adds a local Python package, synthetic demo, tests, and VS Code workspace settings. The local writer prints JSON lines; production CloudWatch, Redshift, and S3 writers are not implemented yet.

DynamoDB is intentionally excluded. Do not commit credentials, AWS keys, Terraform state, or customer data.

## Open in VS Code

1. Clone the repository and open its folder in VS Code.
2. Install recommended extensions when prompted: Python, Pylance, AWS Toolkit, and Terraform.
3. Create and activate a virtual environment, then install the project:

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

4. Run checks and the local demo:

```bash
python -m pytest -q
python demo/run_demo.py
```

In VS Code, choose `.venv` as the Python interpreter and use **Run and Debug → Run local audit demo**.

## GitHub Actions

The repository includes a workflow template at `docs/github-actions-test.yml.example`. To enable it locally, copy it to `.github/workflows/test.yml` and commit that file. The GitHub integration used for this setup was not authorized to write under `.github/workflows`; the template runs tests, Python compilation, and the synthetic demo with read-only permissions and no AWS credentials.

## Starter behavior

`StageAudit` writes a START and terminal END JSON event around a stage, accepts safe count metrics, and re-raises stage failures. It intentionally omits exception text because errors may include PII or secrets. The current sink is local stdout only; it is not an AWS integration.

## Next implementation milestones

1. Add event model, stage/error catalogs, and schema/version tests.
2. Implement CloudWatch JSON logging and Redshift Data API writer behind an interface.
3. Add encrypted S3 spool/replay with `event_id` idempotency tests.
4. Add Redshift migrations/views and validate them in a non-production account.
5. Add Glue/Step Functions/Terraform only after account, IAM, network, tagging, and cost approvals.
