"""Score readings with loom-health model v1.

Tantuvi Textiles (fictional). Torodo AI & ML Task 4.

Model v1 is a multinomial logistic regression stored as plain numbers in model_v1.json, so you
can read exactly what it does. This scorer uses only the Python standard library.

Usage:
    python score_v1.py ../data/production_log.csv rescored.csv

The output keeps every input column and adds `pred_v1_rescored` and `conf_v1_rescored`.
Rows with a missing feature get `NO_SCORE`, the same as the live system.
"""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

MODEL_PATH = Path(__file__).with_name("model_v1.json")


def load_model(path: Path = MODEL_PATH) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def score_row(row: dict, model: dict) -> tuple[str, float | None]:
    """Return (predicted class, probability of that class) for one reading."""
    z = []
    for name, centre, scale in zip(model["features"], model["center"], model["scale"]):
        raw = row.get(name, "")
        if raw is None or str(raw).strip() == "":
            return "NO_SCORE", None
        v = float(raw)
        if model["transform"].get(name) == "log":
            v = math.log(max(v, 1e-6))
        z.append((v - centre) / scale)
    logits = [b + sum(w * x for w, x in zip(ws, z)) for ws, b in zip(model["coef"], model["intercept"])]
    top = max(logits)
    exps = [math.exp(l - top) for l in logits]
    total = sum(exps)
    k = max(range(len(exps)), key=lambda i: exps[i])
    return model["classes"][k], exps[k] / total


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 2
    model = load_model()
    with open(argv[1], encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        fields = list(reader.fieldnames or [])
    with open(argv[2], "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields + ["pred_v1_rescored", "conf_v1_rescored"])
        w.writeheader()
        for row in rows:
            pred, conf = score_row(row, model)
            row["pred_v1_rescored"] = pred
            row["conf_v1_rescored"] = "" if conf is None else f"{conf:.4f}"
            w.writerow(row)
    print(f"scored {len(rows)} rows -> {argv[2]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
