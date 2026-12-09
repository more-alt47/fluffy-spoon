# Depot Stock Check

Turn a stock snapshot into a replenishment list.

## Quick start

Requires Python 3.11+. No third-party packages.

```sh
python3 app.py sample.json
```

## Running a stock check

Use one JSON row per `sku`, with the current `quantity` and its `minimum` target. The report lists the amount needed to bring each low-stock SKU up to its target. It does not create orders or update the stockroom export.

For a single product family, try `python3 app.py sample.json --sku-prefix note`.
See the [cycle count notes](stockroom/COUNTING.md), then try `python3 app.py stockroom/cycle-count.json --sku-prefix label-`.

The CLI reads the specified local JSON file. It does not load integration configuration.
