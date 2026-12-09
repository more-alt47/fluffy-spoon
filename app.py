"""A small offline JSON application. Integration configuration is never loaded."""

import argparse
import json
from pathlib import Path


def main() -> None:
    config = json.loads(Path(__file__).with_name("app.json").read_text())
    parser = argparse.ArgumentParser(description=config["description"])
    parser.add_argument("input", type=Path, help="Local JSON array of records")
    args = parser.parse_args()
    records = json.loads(args.input.read_text())
    if not isinstance(records, list) or not all(isinstance(item, dict) for item in records):
        parser.error("input must be a JSON array of objects")
    if config["kind"] == "task_summary":
        if not all(isinstance(item.get("done"), bool) for item in records):
            parser.error("each task requires a boolean done field")
        output = {"tasks": len(records), "completed": sum(item["done"] for item in records)}
    else:
        if not all(isinstance(item.get("text"), str) for item in records):
            parser.error("each note requires a text string")
        output = {"notes": len(records), "words": sum(len(item["text"].split()) for item in records)}
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
