#!/usr/bin/env python3
"""Genera le statistiche del calcolatore a partire da un catalogo CSV di Calibre."""

import argparse
import csv
import json
import re
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median
from unicodedata import normalize

REQUIRED = {"publisher", "#lunghezza", "#pages"}
UNKNOWN_PUBLISHERS = {"", "isbn", "unknown", "sconosciuto", "n/a", "none", "-"}
MIN_SAMPLE = 20


def clean(value):
    return " ".join(normalize("NFKC", value or "").split())


def positive_integer(value):
    value = clean(value)
    return int(value) if re.fullmatch(r"[0-9]+", value) and int(value) > 0 else None


def percentile(sorted_values, fraction):
    position = fraction * (len(sorted_values) - 1)
    lower = int(position)
    upper = min(lower + 1, len(sorted_values) - 1)
    return sorted_values[lower] + (sorted_values[upper] - sorted_values[lower]) * (
        position - lower
    )


def summarize(ratios):
    ordered = sorted(ratios)
    return {
        "n": len(ordered),
        "words_per_page": {
            "p25": percentile(ordered, 0.25),
            "median": median(ordered),
            "p75": percentile(ordered, 0.75),
        },
    }


def build_data(source):
    ratios = []
    publishers = defaultdict(list)
    labels = defaultdict(Counter)
    seen = set()
    counts = Counter()

    with source.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Colonne mancanti: {', '.join(sorted(missing))}")

        for row in reader:
            counts["rows"] += 1
            if None in row or any(row[field] is None for field in REQUIRED):
                counts["invalid"] += 1
                continue
            words = positive_integer(row["#lunghezza"])
            pages = positive_integer(row["#pages"])
            if words is None or pages is None:
                counts["invalid"] += 1
                continue

            label = clean(row["publisher"])
            publisher = label.casefold()
            title = clean(row.get("title")).casefold()
            author = clean(row.get("authors")).casefold()
            if title and author:
                key = (author, title, publisher, words, pages)
                if key in seen:
                    counts["duplicates"] += 1
                    continue
                seen.add(key)

            ratio = words / pages
            ratios.append(ratio)
            if publisher not in UNKNOWN_PUBLISHERS:
                publishers[publisher].append(ratio)
                labels[publisher][label] += 1
            else:
                counts["unknown_publisher"] += 1

    if not ratios:
        raise ValueError("Il CSV non contiene coppie valide di parole e pagine.")

    groups = []
    for publisher, values in sorted(publishers.items()):
        if len(values) >= MIN_SAMPLE:
            variants = labels[publisher]
            label = min(variants, key=lambda value: (-variants[value], value))
            if label.isupper() and len(label) > 4:
                label = label.title()
            groups.append({"id": publisher, "label": label, **summarize(values)})

    return {
        "schema_version": 1,
        "min_publisher_sample": MIN_SAMPLE,
        "overall": summarize(ratios),
        "publishers": groups,
    }, counts


def write_json(destination, data):
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=destination.parent, delete=False
        ) as handle:
            temporary = Path(handle.name)
            json.dump(data, handle, ensure_ascii=False, indent=2, allow_nan=False)
            handle.write("\n")
        temporary.replace(destination)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="Catalogo di Calibre in UTF-8")
    parser.add_argument("json", type=Path, help="Percorso del JSON da generare")
    args = parser.parse_args()
    try:
        if args.csv.resolve() == args.json.resolve():
            raise ValueError("CSV di origine e JSON di destinazione devono essere file distinti.")
        data, counts = build_data(args.csv)
        write_json(args.json, data)
    except (OSError, ValueError, csv.Error, ArithmeticError) as error:
        parser.exit(1, f"Errore: {error}\n")

    print(
        f"{counts['rows']} righe lette · {data['overall']['n']} libri inclusi · "
        f"{counts['invalid']} righe non valide · {counts['duplicates']} duplicati · "
        f"{counts['unknown_publisher']} senza editore riconosciuto · "
        f"{len(data['publishers'])} filtri disponibili",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
