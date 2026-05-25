from utils import exception
from utils import creation as c
from utils import validation as v
from utils import writing as w
from utils import framework

prenom_liste = [
    "Lucas", "Emma", "Louis", "Jade", "Gabriel", "Louise", "Nathan", "Alice",
    "Arthur", "Lina", "Mathis", "Chloé", "Enzo", "Léa", "Hugo", "Mila",
    "Théo", "Manon", "Noah", "Sarah", "Antoine", "Inès", "Clément", "Camille",
    "Leo", "Clara", "Maxime", "Eva", "Alexandre", "Maëlys", "Thomas", "Zoé"]
nom_de_famille_liste = [
    "Martin", "Bernard", "Thomas", "Petit", "Robert", "Richard", "Durand", "Dubois",
    "Moreau", "Laurent", "Simon", "Michel", "Garcia", "Lefebvre", "Roux", "Legrand",
    "Garnier", "Faure", "Rousseau", "Blanc", "Guerin", "Muller", "Lambert", "Fontaine",
    "Chevalier", "Robin", "Masson", "Sanchez", "Gerard", "Nguyen", "Boyer", "Denis"]
villes_liste  = ["Genève", "Lausanne", "Zurich", "Berne", "Bâle", "Zofingen"]
mail_liste = [
    "gmail.com",
    "yahoo.com",
    "outlook.com",
    "hotmail.com",
    "icloud.com",
    "zoho.com",
    "proton.me",
    "mail.com"]
categorie = ["Alimentation", "Loisirs", "Transport", "Santé", "Logement", "Factures", "Shopping", "Cadeaux"]
nb_personne = v.int_verif("Nombre de personnes : ")
nb_transaction = v.int_verif("Nombre de transaction : ")
personnes = [c.create_people(i, prenom_liste, nom_de_famille_liste, villes_liste, mail_liste) for i in range(1, nb_personne+1)]
date_debut = v.calculate_date_verif("à partir de quand commence les transactions (dd/mm/yyyy) : " )
transactions = []
for t in range (1, nb_transaction+1):
    try:
        transactions.append(c.creer_transaction(personnes, date_debut, categorie))
    except exception.SoldeInsuffisantError:
        print("solde insufisant")
        continue
colonne_p = w.DictCsvFieldname(personnes)
colonne_t = w.DictCsvFieldname(transactions)
print(personnes)
generator = framework.MiniFramework("generateur de donné")
generator.ajouter_action(1, "Creer en document json", lambda : (w.DictWriter_json(f"personne{nb_personne}.json", personnes) , w.DictWriter_json(f"transaction{nb_transaction}.json", transactions )))
generator.ajouter_action(2, "Creer document csv",lambda : (w.DictWriter_csv(f"personne{nb_personne}.csv",colonne_p, personnes), w.DictWriter_csv(f"transaction{nb_transaction}.csv",colonne_t, transactions)))
generator.executer()