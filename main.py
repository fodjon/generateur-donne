import random as r
import json
from datetime import datetime
import csv
prenom_liste = [
    "Lucas", "Emma", "Louis", "Jade", "Gabriel", "Louise", "Nathan", "Alice",
    "Arthur", "Lina", "Mathis", "Chloé", "Enzo", "Léa", "Hugo", "Mila",
    "Théo", "Manon", "Noah", "Sarah", "Antoine", "Inès", "Clément", "Camille",
    "Leo", "Clara", "Maxime", "Eva", "Alexandre", "Maëlys", "Thomas", "Zoé"
]
nom_de_famille_liste = [
    "Martin", "Bernard", "Thomas", "Petit", "Robert", "Richard", "Durand", "Dubois",
    "Moreau", "Laurent", "Simon", "Michel", "Garcia", "Lefebvre", "Roux", "Legrand",
    "Garnier", "Faure", "Rousseau", "Blanc", "Guerin", "Muller", "Lambert", "Fontaine",
    "Chevalier", "Robin", "Masson", "Sanchez", "Gerard", "Nguyen", "Boyer", "Denis"
]
villes_liste  = ["Genève", "Lausanne", "Zurich", "Berne", "Bâle", "Zofingen"]
mail_liste = [
    "gmail.com",
    "yahoo.com",
    "outlook.com",
    "hotmail.com",
    "icloud.com",
    "zoho.com",
    "proton.me",
    "mail.com"
]
categprie = [
    "Alimentation", "Loisirs", "Transport", "Santé", "Logement", "Factures", "Shopping", "Cadeaux"]

def create_people(i):
    prenom = r.choice(prenom_liste)
    nom = r.choice(nom_de_famille_liste)
    age = r.randint(18, 80)
    ville = r.choice(villes_liste)
    end_mail = r.choice(mail_liste)
    mail = f"{prenom.lower()}.{nom.lower()}@{end_mail}"
    return {"id":i,
            "nom":nom,
            "prenom":prenom,
            "ville":ville,
            "mail":mail,
            "argent":10000,
            "transaction":[]}
def creer_transaction(personnes, date_d):
    personne = r.choice(personnes)
    montant_transaction = r.randint(1, 1000)
    if personne["argent"] >= montant_transaction:
        personne["argent"] -= montant_transaction
    else:
        return None
    categorie_transaction = r.choice(categprie)
    date_transaction = generer_date_transaction(date_d)
    transaction={"categorie_transation" : categorie_transaction,"montant":montant_transaction, "date_transaction":date_transaction}
    personne["transaction"].append(transaction)
    transaction["nom"] = personne["nom"]
    transaction["prenom"] = personne["prenom"]
    return transaction
def generer_date_transaction(date_d):
    date_fin = datetime.now()
    date_random = datetime.fromtimestamp(r.randint(int(date_debut.timestamp()), int(date_fin.timestamp())))
    date_random = date_random.strftime("%d/%m/%Y")
    return date_random

while True:
    try:
        nb_personne = int(input("Nombre de personnes : "))
        nb_transaction = int(input("Nombre de transaction : "))
        break
    except ValueError:
        print("La valeur doit etre un nombre")
personnes = [create_people(i)for i in range(1, nb_personne+1)]
while True:
    try:
        date_d = input("à partir de quand commence les transactions (dd/mm/yyyy) : ")
        date_debut = datetime.strptime(date_d, "%d/%m/%Y")
        break
    except ValueError:
        print("La date est dans ce format dd/mm/yyyy")
transactions = [creer_transaction(personnes, date_d) for i in range(1, nb_transaction+1)]
while True:
    try:
        choix = int(input("Voulez générer un document json(1) ou csv(2)? : "))
        break
    except ValueError:
        print("La valeur doit etre un nombre")
if choix == 1:
    with open(f"personne{nb_personne}.json", "w", encoding="utf-8") as f:
        json.dump(personnes, f,indent=4)
    with open(f"transaction{nb_transaction}.json", "w",encoding="utf-8") as f:
        json.dump(transactions, f,indent=4)
elif choix == 2:
    colonnes_p=[]
    colonnes_t = []
    for i in personnes:
        for k in i.keys():
            colonnes_p.append(k)
        break
    for i in transactions:
        for k in i.keys():
            colonnes_t.append(k)
        break
    with open(f"personne{nb_personne}.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=colonnes_p)
        writer.writeheader()
        writer.writerows(personnes)
    with open(f"transaction{nb_transaction}.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=colonnes_t)
        writer.writeheader()
        writer.writerows(transactions)