"""
TP2 - Exercice 4 (question 4) : client en ligne de commande pour le blog JSONPlaceholder.

Utilisation :
    python blog.py lire 5
    python blog.py creer "Titre" "Contenu"
    python blog.py modifier 5 "Nouveau titre"
    python blog.py supprimer 5

Rappel : JSONPlaceholder simule les écritures (rien n'est réellement enregistré).
"""

import sys
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}

AIDE = """Utilisation :
  python blog.py lire <id>
  python blog.py creer "<titre>" "<contenu>"
  python blog.py modifier <id> "<nouveau titre>"
  python blog.py supprimer <id>"""


def lire(post_id):
    """GET : affiche un article."""
    reponse = requests.get(f"{BASE_URL}/posts/{post_id}")
    if reponse.status_code == 404:
        print(f"Article {post_id} introuvable (404).")
        return
    article = reponse.json()
    print(f"Article {article['id']} (auteur n°{article['userId']})")
    print("Titre   :", article["title"])
    print("Contenu :", article["body"])


def creer(titre, contenu):
    """POST : crée un nouvel article."""
    donnees = {"title": titre, "body": contenu, "userId": 1}
    reponse = requests.post(f"{BASE_URL}/posts", json=donnees, headers=HEADERS)
    print(f"Article créé (code {reponse.status_code}) :", reponse.json())


def modifier(post_id, nouveau_titre):
    """PATCH : modifie uniquement le titre (les autres champs sont conservés)."""
    reponse = requests.patch(f"{BASE_URL}/posts/{post_id}", json={"title": nouveau_titre}, headers=HEADERS)
    print(f"Article modifié (code {reponse.status_code}) :", reponse.json())


def supprimer(post_id):
    """DELETE : supprime un article."""
    reponse = requests.delete(f"{BASE_URL}/posts/{post_id}")
    print(f"Article {post_id} supprimé (code {reponse.status_code}).")


# ---------------------------------------------------------------------------
# Lecture des arguments de la ligne de commande
# sys.argv = liste des mots tapés : ["blog.py", "lire", "5"]
# ---------------------------------------------------------------------------
args = sys.argv[1:]   # on enlève le nom du script

if len(args) == 2 and args[0] == "lire":
    lire(args[1])
elif len(args) == 3 and args[0] == "creer":
    creer(args[1], args[2])
elif len(args) == 3 and args[0] == "modifier":
    modifier(args[1], args[2])
elif len(args) == 2 and args[0] == "supprimer":
    supprimer(args[1])
else:
    print(AIDE)
