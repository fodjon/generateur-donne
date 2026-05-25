from utils import validation as v
class MiniFramework:
    def __init__(self, nom_app):
        self.nom = nom_app
        self.actions = {}

    def ajouter_action(self, numero, description, fonction):
        self.actions[numero] = {"description" : description, "fonction" : fonction}
    def afficher_menu(self):
        for numero, data in self.actions.items():
            print(f"[{numero}] - [{data['description']}]")
        print("[0] quitter")
    def executer(self):
        while True:
            self.afficher_menu()
            choix = v.int_verif("Entrez votre choix : ")
            if choix in self.actions:
                self.actions[choix]["fonction"]()
                break
            else:
                print("Choix invalide")
            if choix == 0:
                break