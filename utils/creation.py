import random as r
from utils import dates as d
from utils import exception
from utils import validation as v
def create_people(i, prenom, nom, ville, mail):
    prenom = r.choice(prenom)
    nom = r.choice(nom)
    age = r.randint(18, 80)
    ville = r.choice(ville)
    end_mail = r.choice(mail)
    mail = f"{prenom.lower()}.{nom.lower()}@{end_mail}"
    return {"id":i,
            "nom":nom,
            "prenom":prenom,
            "ville":ville,
            "mail":mail,
            "argent":10000,
            "transaction":[]}
def creer_transaction(personnes, date_d, categorie):
    personne = r.choice(personnes)
    montant_transaction = r.randint(1, 1000)
    if personne["argent"] >= montant_transaction:
        personne["argent"] -= montant_transaction
    else:
        raise exception.SoldeInsuffisantError
    categorie_transaction = r.choice(categorie)
    date_d = v.StrToCalculableDate(date_d)
    date_transaction = d.generer_date_transaction(date_d)
    transaction={"categorie_transation" : categorie_transaction,"montant":montant_transaction, "date_transaction":date_transaction}
    personne["transaction"].append(transaction)
    transaction["nom"] = personne["nom"]
    transaction["prenom"] = personne["prenom"]
    return transaction