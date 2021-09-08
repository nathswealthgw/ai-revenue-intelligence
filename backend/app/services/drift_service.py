from dataclasses import dataclass

import numpy as np


@dataclass
class DriftReport:
    psi_score: float
    is_drifted: bool


class DriftService:
    @staticmethod
    def psi(expected: np.ndarray, actual: np.ndarray, buckets: int = 10) -> DriftReport:
        expected_percents = np.histogram(expected, bins=buckets)[0] / max(len(expected), 1)
        actual_percents = np.histogram(actual, bins=buckets)[0] / max(len(actual), 1)
        expected_percents = np.where(expected_percents == 0, 1e-6, expected_percents)
        actual_percents = np.where(actual_percents == 0, 1e-6, actual_percents)
        psi_val = np.sum((actual_percents - expected_percents) * np.log(actual_percents / expected_percents))
        return DriftReport(psi_score=float(psi_val), is_drifted=psi_val > 0.2)
