import json
import os
from datetime import datetime

REPORT_DIR = "reports"


def save_report(username, results):
    os.makedirs(REPORT_DIR, exist_ok=True)

    filename = (
        f"{REPORT_DIR}/{username}_"
        f"{datetime.now():%Y%m%d_%H%M%S}.json"
    )

    report = {
        "username": username,
        "date": datetime.now().isoformat(),
        "results": results
    }

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print(f"\n[+] Informe guardado: {filename}")


def list_reports():
    os.makedirs(REPORT_DIR, exist_ok=True)

    files = sorted(
        f for f in os.listdir(REPORT_DIR)
        if f.endswith(".json")
    )

    if not files:
        print("[!] No hay informes.")
        return

    for number, filename in enumerate(files, 1):
        print(f"[{number}] {filename}")


def read_report():
    files = sorted(
        f for f in os.listdir(REPORT_DIR)
        if f.endswith(".json")
    ) if os.path.isdir(REPORT_DIR) else []

    if not files:
        print("[!] No hay informes disponibles.")
        return

    list_reports()

    try:
        choice = int(input("Selecciona un informe: "))

        if not 1 <= choice <= len(files):
            print("[!] Opción inválida.")
            return

        path = os.path.join(REPORT_DIR, files[choice - 1])

        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        print(json.dumps(data, indent=4, ensure_ascii=False))

    except (ValueError, OSError, json.JSONDecodeError):
        print("[!] No se pudo abrir el informe.")