"""Generate reproducible CPU readings for two fictional incidents."""

import numpy as np
import pandas as pd


def generate_cpu_readings(rng, mean, spread, count):
    return rng.normal(loc=mean, scale=spread, size=count).clip(0, 100).round(2)


def generate_saturation_cpu(rng):
    baseline = int(rng.integers(0, 8))
    remaining = 10 - baseline
    saturation = int(rng.integers(3, remaining + 1))
    recovery = remaining - saturation
    return np.concatenate([
        generate_cpu_readings(rng, 60, 10, baseline),
        generate_cpu_readings(rng, 88, 7, saturation),
        generate_cpu_readings(rng, 70, 8, recovery),
    ])


def generate_synthetic_data(seed=42):
    rng = np.random.default_rng(seed)
    normal_cpu = generate_cpu_readings(rng, 60, 10, 10)
    saturation_cpu = generate_saturation_cpu(rng)
    return pd.DataFrame({
        "incident_id": ["INC-001"] * 10 + ["INC-002"] * 10,
        "minute": list(range(10)) * 2,
        "cpu_usage": np.concatenate([normal_cpu, saturation_cpu]),
    })


if __name__ == "__main__":
    print(generate_synthetic_data().to_string(index=False))
