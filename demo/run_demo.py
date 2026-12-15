"""Run a local demo showing stage success and failure events."""

from ih_audit import StageAudit


def main() -> None:
    with StageAudit("demo-run-001", "CUSTOMER", "READ_BRONZE") as stage:
        stage.set_counts(records_in=125, records_out=125)

    try:
        with StageAudit("demo-run-001", "ORDERS", "COPY_STAGING") as stage:
            stage.set_counts(records_in=12, records_out=0)
            raise ValueError("synthetic data type failure")
    except ValueError:
        # The stage event records FAILED; the ETL caller still receives the error.
        pass


if __name__ == "__main__":
    main()
