from pathlib import Path

from components.csvFile_auslesen import csv_auslesen
from components.csvFile_analysieren import brutto_calculation
from components.csv_jsonFile_ausgeben import csvFile_ausgeben, jsonFile_ausgeben

BASE_DIR = Path(__file__).resolve().parent.parent

INPUTFILEPATH = BASE_DIR / "resources" / "csv" / "input" / "produkte.csv"
OUTPUTFILEPATH = BASE_DIR / "resources" / "csv" / "output" / "produkte_ergebnis.csv"
OUTPUTJSONFILEPATH = BASE_DIR / "resources" / "json" / "output" / "produkte_ergebnis.json"

def main():
    raw_lines = csv_auslesen(INPUTFILEPATH)
    calculated_lines = brutto_calculation(raw_lines)
    csvFile_ausgeben(calculated_lines, OUTPUTFILEPATH)
    jsonFile_ausgeben(calculated_lines, OUTPUTJSONFILEPATH)
    print("Done!")


if __name__ == "__main__":
    main()