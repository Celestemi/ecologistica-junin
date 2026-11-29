"""Calcula SUS únicamente a partir de respuestas completas suministradas."""

import csv
import json
import sys
from pathlib import Path


def score(responses: list[int]) -> float:
    if len(responses) != 10 or any(type(value) is not int or not 1 <= value <= 5 for value in responses):
        raise ValueError("Cada participante requiere diez enteros entre 1 y 5.")
    return sum(value - 1 if index % 2 == 0 else 5 - value for index, value in enumerate(responses)) * 2.5


def grade(value: float) -> str:
    return next(label for threshold, label in [(90, "A"), (80, "B"), (68, "C"), (51, "D"), (0, "F")] if value >= threshold)


def main(path: str):
    rows = list(csv.DictReader(Path(path).read_text(encoding="utf-8-sig").splitlines()))
    if not rows:
        raise ValueError("No hay respuestas reales para calcular SUS.")
    results = []
    identifiers = set()
    for row in rows:
        identifier = row.get("participante", "").strip()
        if not identifier or identifier in identifiers:
            raise ValueError("Cada participante necesita un identificador único y no vacío.")
        identifiers.add(identifier)
        result = score([int(row[f"q{index}"]) for index in range(1, 11)])
        results.append({"participante": identifier, "sus": result, "grado": grade(result)})
    mean = sum(row["sus"] for row in results) / len(results)
    print(json.dumps({"n": len(results), "resultados": results, "promedio": mean, "grado": grade(mean), "umbral_68": mean >= 68}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv[1])
