"""
TP2 - Exercice 4 : Créer, modifier, supprimer
Objectif : envoyer des données à l'API avec POST, PUT, PATCH et DELETE.
API : JSONPlaceholder (https://jsonplaceholder.typicode.com)

Rappel : JSONPlaceholder SIMULE les écritures. La réponse est réaliste,
mais rien n'est réellement enregistré : un GET ultérieur ne montrera pas les modifications.
"""

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# En-tête envoyé explicitement avec chaque requête qui contient des données (question 5).
# Il indique au serveur que le corps de la requête est du JSON encodé en UTF-8.
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}


#J'ai mis des tirets pour séparer les questions et pour que ça soit plus lisible.

# ---------------------------------------------------------------------------
# Question 1 : créer un article avec POST
# ---------------------------------------------------------------------------
print("=== Question 1 : POST (création) ===")

nouvel_article = {"title": "Mon titre", "body": "Mon contenu", "userId": 1}
# json=... convertit le dictionnaire Python en JSON et le place dans le corps de la requête
reponse = requests.post(f"{BASE_URL}/posts", json=nouvel_article, headers=HEADERS)

print("Code de retour :", reponse.status_code)
print("Réponse        :", reponse.json())
print("Id attribué    :", reponse.json()["id"])

# Réponse : on obtient 201 (Created) et non 200 (OK).
# 201 signifie "requête réussie ET une nouvelle ressource a été créée".
# C'est plus précis que 200, qui signifie seulement "requête réussie".
# L'id attribué est 101, car il existe déjà 100 articles.


# ---------------------------------------------------------------------------
# Question 2 : PUT (remplacement complet) puis PATCH (modification partielle)
# ---------------------------------------------------------------------------
print("\n=== Question 2 : PUT et PATCH sur l'article 1 ===")

# Article 1 d'origine, pour comparer
print("Article 1 d'origine :", requests.get(f"{BASE_URL}/posts/1").json())

# PUT avec l'objet COMPLET : l'article est entièrement remplacé
article_complet = {"id": 1, "title": "Titre remplacé", "body": "Contenu remplacé", "userId": 1}
reponse_put = requests.put(f"{BASE_URL}/posts/1", json=article_complet, headers=HEADERS)
print("\nPUT complet      ->", reponse_put.status_code, reponse_put.json())

# PATCH avec SEULEMENT le titre : seul le titre change, les autres champs sont conservés
reponse_patch = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Nouveau titre"}, headers=HEADERS)
print("PATCH titre seul ->", reponse_patch.status_code, reponse_patch.json())

# PUT avec SEULEMENT le titre : l'article est remplacé par ce seul champ
reponse_put_titre = requests.put(f"{BASE_URL}/posts/1", json={"title": "Nouveau titre"}, headers=HEADERS)
print("PUT titre seul   ->", reponse_put_titre.status_code, reponse_put_titre.json())

# Comparaison :
# - PATCH ne modifie que les champs envoyés : body et userId sont conservés.
# - PUT remplace TOUTE la ressource : si on n'envoie que le titre,
#   les champs "body" et "userId" disparaissent (il ne reste que "title" et "id").
# => PUT = remplacement complet, PATCH = modification partielle.


# ---------------------------------------------------------------------------
# Question 3 : supprimer l'article 1 avec DELETE
# ---------------------------------------------------------------------------
print("\n=== Question 3 : DELETE ===")

reponse = requests.delete(f"{BASE_URL}/posts/1")
print("Code de retour :", reponse.status_code)   # 200 = suppression réussie
print("Corps          :", reponse.json())        # {} = objet vide (plus rien à renvoyer)


# ---------------------------------------------------------------------------
# Question 4 : le client en ligne de commande est dans le fichier blog.py
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# Question 5 : vérifier que l'en-tête Content-Type est bien envoyé
# ---------------------------------------------------------------------------
print("\n=== Question 5 : en-têtes réellement envoyés ===")

reponse = requests.post(f"{BASE_URL}/posts", json=nouvel_article, headers=HEADERS)
# reponse.request = la requête telle qu'elle a été envoyée au serveur
print("Content-Type envoyé :", reponse.request.headers["Content-Type"])
print("Tous les en-têtes   :", dict(reponse.request.headers))
