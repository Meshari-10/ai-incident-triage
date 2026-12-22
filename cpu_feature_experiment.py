"""Aggregate synthetic telemetry into one feature row per incident."""

import pandas as pd


def build_incident_features(raw_metrics: pd.DataFrame, high_cpu_threshold: float = 90) -> pd.DataFrame:
    working_metrics = raw_metrics.assign(high_cpu=raw_metrics["cpu_usage"] >= high_cpu_threshold)
    return working_metrics.groupby("incident_id", as_index=False).agg(
        average_cpu_usage=("cpu_usage", "mean"),
        peak_cpu_usage=("cpu_usage", "max"),
        average_response_time_ms=("response_time_ms", "mean"),
        peak_response_time_ms=("response_time_ms", "max"),
        high_cpu_window_count=("high_cpu", "sum"),
    )


def main():
    metrics = pd.DataFrame({
        "incident_id": ["INC-001"] * 6 + ["INC-002"] * 6,
        "cpu_usage": [30, 30, 30, 30, 30, 90, 70, 80, 85, 90, 95, 90],
        "response_time_ms": [200, 210, 190, 205, 220, 900, 400, 600, 900, 1200, 1600, 2000],
    })
    print(build_incident_features(metrics).to_string(index=False))


if __name__ == "__main__":
    main()
