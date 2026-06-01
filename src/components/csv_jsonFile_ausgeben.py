import csv
import json

def csvFile_ausgeben(csv_file, output_path_csv):
    header = ['productname', 'Nettoprice', 'TaxesPercentage', 'Bruttoprice']
    with open(output_path_csv, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file, delimiter=';')
        writer.writerow(header)
        for row in csv_file:
            writer.writerow(row)

def jsonFile_ausgeben(csv_file, output_path_json):
    header = ['Product', 'Nettoprice', 'TaxesPercentage', 'Bruttoprice']
    products = []
    for row in csv_file:
        product = dict(zip(header, row))
        products.append(product)
    with open(output_path_json, 'w', encoding='utf-8') as file:
        json.dump(products, file, ensure_ascii=False, indent=4)