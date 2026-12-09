"""Report stock requiring replenishment from a local JSON inventory."""

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--sku-prefix", help="Only check SKUs starting with this prefix")
    args = parser.parse_args()
    records = json.loads(args.input.read_text())
    if not isinstance(records, list) or not all(
        isinstance(row, dict) and isinstance(row.get("sku"), str) and row["sku"]
        and all(type(row.get(key)) is int and row[key] >= 0 for key in ("quantity", "minimum"))
        for row in records
    ):
        parser.error("expected sku, nonnegative integer quantity and minimum")
    if len({row["sku"] for row in records}) != len(records):
        parser.error("inventory SKUs must be unique")
    if args.sku_prefix is not None:
        records = [row for row in records if row["sku"].startswith(args.sku_prefix)]
    low_stock = [
        {"sku": row["sku"], "needed": row["minimum"] - row["quantity"]}
        for row in sorted(records, key=lambda row: row["sku"]) if row["quantity"] < row["minimum"]
    ]
    print(json.dumps({"items": len(records), "low_stock": low_stock}, indent=2))


if __name__ == "__main__":
    main()
