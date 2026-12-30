"""Crea dos archivos con personas inventadas: salud sin nombres y una lista pública de un torneo."""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

FOLDER = Path(__file__).parent
TOWNS = {"Tunja": 40, "Duitama": 25, "Sogamoso": 25, "Paipa": 8, "Nobsa": 2}
NAMES = ["Ana", "Luis", "Marta", "Pedro", "Rosa", "Iván", "Sara", "Juan", "Eva", "Raúl"]
ILLNESSES = ["asma", "diabetes", "migraña", "hipertensión", "ansiedad"]


def write(name: str, rows: list[dict]) -> None:
    with (FOLDER / name).open("w", newline="") as file:
        writer = csv.DictWriter(file, rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    generator = random.Random(1581)  # Con semilla fija, todos obtienen los mismos datos.
    people = [
        {
            "nombre": f"{generator.choice(NAMES)} {number:03}",
            "nacimiento": (date(1950, 1, 1) + timedelta(days=generator.randrange(20_000))).isoformat(),
            "sexo": generator.choice("FM"),
            "municipio": generator.choices(list(TOWNS), TOWNS.values())[0],
        }
        for number in range(600)
    ]
    write("salud.csv", [
        {**{key: person[key] for key in ("nacimiento", "sexo", "municipio")}, "diagnostico": generator.choice(ILLNESSES)}
        for person in people
    ])
    write("torneo.csv", generator.sample(people, 60))
    print("salud.csv: 600 filas sin nombre. torneo.csv: 60 inscritos con nombre.")
