import csv

def csv_auslesen(INPUTFILEPATH):
    lines = []
    with open(INPUTFILEPATH, newline='', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=';')
        for row in reader:
            lines.append(row)
    return lines