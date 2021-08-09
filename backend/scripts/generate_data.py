from pathlib import Path

import numpy as np
import pandas as pd


def main(rows: int = 3000) -> None:
    rng = np.random.default_rng(42)
    industries = ["SaaS", "Fintech", "Healthcare", "Retail", "Manufacturing"]
    df = pd.DataFrame(
        {
            "lead_score": rng.normal(60, 18, rows).clip(0, 100),
            "engagement_level": rng.uniform(0.05, 1.0, rows),
            "deal_size": rng.lognormal(10.2, 0.6, rows),
            "touchpoints_last_30d": rng.poisson(8, rows),
            "response_time_hours": rng.gamma(2.2, 6.0, rows),
            "meetings_booked": rng.poisson(3, rows),
            "industry": rng.choice(industries, rows),
        }
    )

    raw_score = (
        0.035 * df["lead_score"]
        + 2.2 * df["engagement_level"]
        + 0.00003 * df["deal_size"]
        + 0.08 * df["touchpoints_last_30d"]
        - 0.03 * df["response_time_hours"]
        + 0.1 * df["meetings_booked"]
        + rng.normal(0, 0.4, rows)
    )
    prob = 1 / (1 + np.exp(-raw_score + 4.0))
    df["closed_won"] = (prob > rng.uniform(0, 1, rows)).astype(int)
    df["churn_label"] = ((1 - prob + rng.normal(0, 0.08, rows)) > 0.55).astype(int)

    root = Path(__file__).resolve().parents[1]
    out = root / "data" / "crm_synthetic.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
