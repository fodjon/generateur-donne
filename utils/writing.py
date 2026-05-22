import json
import csv

def DictWriter_csv(file_name, fieldname, dictionary):
    with open(file_name, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldname)
        writer.writeheader()
        writer.writerows(dictionary)
def DictWriter_json(file_name,dictionary):
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(dictionary, f, indent=4)
#recupere les clé du dictionnaire pour en faire une liste/fieldname pour les csv
def DictCsvFieldname(dictionary):
    colonne = []
    for key in dictionary[0].keys():
        colonne.append(key)
    return colonne