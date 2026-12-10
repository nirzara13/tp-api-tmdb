"""
TP2 - Exercice 3 : Combiner plusieurs ressources
Objectif : relier des données issues de plusieurs routes, comme une jointure en base de données.
API : JSONPlaceholder (https://jsonplaceholder.typicode.com)

Liens entre les ressources :
    utilisateur (id)  <--  article (userId)  <--  commentaire (postId)

Version optimisée : chaque route n'est appelée qu'UNE seule fois.
    /users     -> 1 requête
    /posts     -> 1 requête
    /comments  -> 1 requête
    TOTAL      -> 3 requêtes HTTP pour tout l'exercice

Pourquoi c'est mieux :
On aurait pu utiliser les routes imbriquées de l'API, par exemple
/posts/1/comments pour obtenir les commentaires de l'article 1.
Mais il aurait alors fallu envoyer des requêtes article par article :
    - question 1 : 3 requêtes pour afficher UN seul article
      (l'article, puis son auteur, puis ses commentaires) ;
    - question 2 : 100 requêtes, une par article, pour compter ses commentaires.
Ici, on télécharge chaque liste complète une seule fois au début,
puis Python fait tous les calculs sur l'ordinateur, sans repasser par le réseau.
"""

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

nb_requetes = 0   # compteur de requêtes HTTP envoyées


def get(route):
    """Envoie une requête GET vers BASE_URL + route, compte l'appel et renvoie le JSON."""
    global nb_requetes
    nb_requetes += 1
    reponse = requests.get(f"{BASE_URL}{route}")
    return reponse.json()


# ---------------------------------------------------------------------------
# Chargement des données : une seule requête par route
# ---------------------------------------------------------------------------
utilisateurs = get("/users")      # 10 utilisateurs
articles = get("/posts")          # 100 articles
commentaires = get("/comments")   # 500 commentaires

# Index pour retrouver rapidement un élément par son id
# (comme une clé primaire en base de données)
utilisateurs_par_id = {u["id"]: u for u in utilisateurs}
articles_par_id = {a["id"]: a for a in articles}

# Nombre de commentaires par article : {postId: nombre}
nb_commentaires_par_article = {}
for c in commentaires:
    nb_commentaires_par_article[c["postId"]] = nb_commentaires_par_article.get(c["postId"], 0) + 1

#J'ai mis des tirets pour séparer les questions et pour que ça soit plus lisible.


# ---------------------------------------------------------------------------
# Question 1 : afficher_article(post_id)
# ---------------------------------------------------------------------------
def afficher_article(post_id):
    """Affiche le titre d'un article, le nom de son auteur et son nombre de commentaires."""
    article = articles_par_id[post_id]
    # "Jointure" article -> utilisateur grâce au champ userId
    auteur = utilisateurs_par_id[article["userId"]]
    # "Jointure" article -> commentaires grâce au champ postId
    nb_commentaires = nb_commentaires_par_article.get(post_id, 0)

    print("Titre   :", article["title"])
    print("Auteur  :", auteur["name"])
    print("Comment.:", nb_commentaires)


print("=== Question 1 : afficher_article(1) ===")
afficher_article(1)


# ---------------------------------------------------------------------------
# Question 2 : utilisateur dont les articles ont reçu le plus de commentaires
# ---------------------------------------------------------------------------
print("\n=== Question 2 : utilisateur le plus commenté ===")

# Total des commentaires reçus par utilisateur : {userId: total}
commentaires_par_utilisateur = {}
for a in articles:
    uid = a["userId"]
    commentaires_par_utilisateur[uid] = (
        commentaires_par_utilisateur.get(uid, 0) + nb_commentaires_par_article.get(a["id"], 0)
    )

for uid, total in commentaires_par_utilisateur.items():
    print(f"[{uid}] {utilisateurs_par_id[uid]['name']:<25} : {total} commentaires")

maximum = max(commentaires_par_utilisateur.values())
# On garde TOUS les utilisateurs qui atteignent le maximum (gestion des égalités)
meilleurs = [uid for uid, total in commentaires_par_utilisateur.items() if total == maximum]

if len(meilleurs) == 1:
    print(f"\nUtilisateur le plus commenté : {utilisateurs_par_id[meilleurs[0]]['name']} ({maximum} commentaires)")
else:
    noms = ", ".join(utilisateurs_par_id[uid]["name"] for uid in meilleurs)
    print(f"\nÉgalité entre {len(meilleurs)} utilisateurs avec {maximum} commentaires chacun : {noms}")


# ---------------------------------------------------------------------------
# Question 3 : domaines des e-mails des personnes ayant commenté les articles
# de l'utilisateur n°1 (sans doublon, triés par ordre alphabétique)
# ---------------------------------------------------------------------------
print("\n=== Question 3 : domaines des commentateurs de l'utilisateur 1 ===")

# Ids des articles écrits par l'utilisateur 1
ids_articles_user1 = {a["id"] for a in articles if a["userId"] == 1}

# Un set (ensemble) élimine automatiquement les doublons.
# "nom@domaine.com".split("@")[1] -> "domaine.com"
domaines = set()
for c in commentaires:
    if c["postId"] in ids_articles_user1:
        domaines.add(c["email"].split("@")[1].lower())

domaines_tries = sorted(domaines)   # tri alphabétique
print(f"{len(domaines_tries)} domaines différents :")
for d in domaines_tries:
    print(" -", d)


# ---------------------------------------------------------------------------
# Question 4 : optimisation, nombre de requêtes HTTP envoyées
# ---------------------------------------------------------------------------
print("\n=== Question 4 : optimisation ===")
# Chaque route (/users, /posts, /comments) est appelée une seule fois au début,
# puis toutes les questions sont calculées en mémoire avec des dictionnaires.
# Cette version finale envoie donc 3 requêtes HTTP au total.
print("Nombre total de requêtes HTTP envoyées :", nb_requetes)
