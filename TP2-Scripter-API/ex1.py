"""
TP2 - Exercice 1 : Première requête GET
Objectif : envoyer une requête, vérifier la réponse et lire du JSON.
API : JSONPlaceholder (https://jsonplaceholder.typicode.com)
"""

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


#J'ai mis des tirets pour séparer les questions et pour que ça soit plus lisible.

# ---------------------------------------------------------------------------
# Question 1 : exécuter le code de départ et identifier le type renvoyé
# ---------------------------------------------------------------------------
print("=== Question 1 : code de départ ===")

reponse = requests.get(f"{BASE_URL}/users/1")   # requête GET vers /users/1
print(reponse.status_code)                      # 200 = succès
print(reponse.json())                           # le corps de la réponse, converti depuis le JSON


# reponse.json() transforme le texte JSON reçu en objet Python.
# Un objet JSON { ... } devient un dictionnaire Python (dict).
print("Type renvoyé par reponse.json() :", type(reponse.json()))
# =>  <class 'dict'>
# Remarque : pour /users (une liste JSON [ ... ]), on obtiendrait une list.


# ---------------------------------------------------------------------------
# Question 2 : afficher uniquement le nom, l'e-mail et la ville de l'utilisateur 1
# ---------------------------------------------------------------------------
print("\n=== Question 2 : nom, e-mail, ville ===")

utilisateur = reponse.json()
print("Nom    :", utilisateur["name"])
print("E-mail :", utilisateur["email"])
# La ville est imbriquée dans un sous-dictionnaire "address" :
# on accède d'abord à "address", puis à "city".
print("Ville  :", utilisateur["address"]["city"])


# ---------------------------------------------------------------------------
# Question 3 : fonction get_user(user_id)
# ---------------------------------------------------------------------------
def get_user(user_id):
    """Renvoie le dictionnaire de l'utilisateur dont l'id est user_id."""
    reponse = requests.get(f"{BASE_URL}/users/{user_id}")
    return reponse.json()


print("\n=== Question 3 : get_user(2) ===")
print(get_user(2)["name"])   # test de la fonction avec l'utilisateur n°2


# ---------------------------------------------------------------------------
# Question 4 : liste complète des utilisateurs, une ligne par utilisateur
# Format : [id] Nom – entreprise
# ---------------------------------------------------------------------------
print("\n=== Question 4 : liste des utilisateurs ===")

reponse = requests.get(f"{BASE_URL}/users")
utilisateurs = reponse.json()   # ici, une list de dict (un dict par utilisateur)

for u in utilisateurs:
    # Le nom de l'entreprise est imbriqué dans "company" -> "name"
    print(f"[{u['id']}] {u['name']} – {u['company']['name']}")
