"""
TP2 - Exercice 2 : Paramètres de requête et filtrage
Objectif : filtrer côté serveur avec des paramètres d'URL, puis côté script.
API : JSONPlaceholder (https://jsonplaceholder.typicode.com)
"""

import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

#J'ai mis des tirets pour séparer les questions et pour que ça soit plus lisible.



# ---------------------------------------------------------------------------
# Question 1 : afficher l'URL réellement appelée (reponse.url)
# ---------------------------------------------------------------------------
print("=== Question 1 : URL construite par requests ===")

# On passe les paramètres dans un dictionnaire via l'argument params.
# requests construit lui-même la partie "?userId=3&completed=true" de l'URL.
# Remarque : on écrit "true" (texte) et non True (booléen Python),
# sinon requests enverrait "True" avec une majuscule, que l'API ne reconnaît pas.
reponse = requests.get(f"{BASE_URL}/todos", params={"userId": 3, "completed": "true"})
print("URL appelée :", reponse.url)
print("Tâches terminées de l'utilisateur 3 :", len(reponse.json()))


# ---------------------------------------------------------------------------
# Question 2 : tâches de l'utilisateur 5 (terminées / non terminées)
# ---------------------------------------------------------------------------
print("\n=== Question 2 : tâches de l'utilisateur 5 ===")

reponse = requests.get(f"{BASE_URL}/todos", params={"userId": 5})
taches = reponse.json()   # liste de dict : {"userId", "id", "title", "completed"}

# On compte les tâches dont le champ "completed" vaut True
terminees = 0
for tache in taches:
    if tache["completed"]:
        terminees += 1
non_terminees = len(taches) - terminees

print("Nombre total de tâches :", len(taches))
print("Terminées              :", terminees)
print("Non terminées          :", non_terminees)


# ---------------------------------------------------------------------------
# Question 3 : pourcentage de tâches terminées pour chaque utilisateur,
# de deux façons, avec comparaison des temps d'exécution
# ---------------------------------------------------------------------------
print("\n=== Question 3 : pourcentage de tâches terminées par utilisateur ===")

# On récupère la liste des utilisateurs pour connaître leurs id et leurs noms
# (cet appel est fait avant les chronomètres : il n'est compté dans aucune méthode).
utilisateurs = requests.get(f"{BASE_URL}/users").json()


# --- Méthode a) : une requête filtrée par utilisateur (10 appels) ---------
debut = time.perf_counter()   # démarrage du chronomètre

pourcentages_a = {}
for u in utilisateurs:
    # Filtrage côté SERVEUR : l'API ne renvoie que les tâches de cet utilisateur
    taches_u = requests.get(f"{BASE_URL}/todos", params={"userId": u["id"]}).json()
    nb_terminees = sum(1 for t in taches_u if t["completed"])
    pourcentages_a[u["id"]] = nb_terminees / len(taches_u) * 100 if taches_u else 0

duree_a = time.perf_counter() - debut   # temps écoulé, en secondes


# --- Méthode b) : une seule requête /todos + regroupement en Python ------
debut = time.perf_counter()

toutes_les_taches = requests.get(f"{BASE_URL}/todos").json()   # 200 tâches d'un coup

# Filtrage / regroupement côté SCRIPT :
# compteurs[user_id] = [nombre de tâches terminées, nombre total de tâches]
compteurs = {}
for t in toutes_les_taches:
    uid = t["userId"]
    if uid not in compteurs:
        compteurs[uid] = [0, 0]
    compteurs[uid][1] += 1
    if t["completed"]:
        compteurs[uid][0] += 1

pourcentages_b = {}
for uid, (nb_terminees, total) in compteurs.items():
    pourcentages_b[uid] = nb_terminees / total * 100

duree_b = time.perf_counter() - debut


# --- Affichage des résultats ---------------------------------------------
print(f"{'Utilisateur':<30} {'Méthode a':>10} {'Méthode b':>10}")
for u in utilisateurs:
    nom = f"[{u['id']}] {u['name']}"
    print(f"{nom:<30} {pourcentages_a[u['id']]:>9.1f}% {pourcentages_b.get(u['id'], 0):>9.1f}%")

print(f"\nMéthode a (10 requêtes) : {duree_a:.3f} s")
print(f"Méthode b (1 requête)   : {duree_b:.3f} s")
print(f"La méthode b est environ {duree_a / duree_b:.1f} fois plus rapide.")

# Explication de l'écart (deux phrases) :
# Chaque requête HTTP a un coût fixe (aller-retour réseau, établissement de la
# connexion, traitement par le serveur), donc 10 requêtes paient ce coût 10 fois
# alors que la méthode b ne le paie qu'une fois.
# Le regroupement en Python de 200 tâches est quasi instantané, car il se fait
# en mémoire sur l'ordinateur, sans passer par le réseau.


# ---------------------------------------------------------------------------
# Question 4 : pagination avec _limit et _page (articles 11 à 20)
# ---------------------------------------------------------------------------
print("\n=== Question 4 : articles 11 à 20 (page 2, 10 par page) ===")

# _limit = nombre d'éléments par page, _page = numéro de la page
reponse = requests.get(f"{BASE_URL}/posts", params={"_limit": 10, "_page": 2})
print("URL appelée :", reponse.url)

for article in reponse.json():
    print(f"[{article['id']}] {article['title']}")
