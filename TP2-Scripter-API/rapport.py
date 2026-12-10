"""
TP2 - Exercice 6 : Mini-projet - rapport d'activité des utilisateurs.

Interroge l'API JSONPlaceholder (via le module api.py) et génère :
    - rapport.csv  : une ligne par utilisateur, triée par commentaires reçus décroissants
    - rapport.json : les mêmes données, indentées et lisibles
    - un résumé dans le terminal

Contraintes respectées :
    - 5 requêtes HTTP (une par route : /users, /posts, /comments, /todos, /albums), donc au plus 6
    - aucun identifiant ni nombre d'utilisateurs écrit en dur : tout est déduit des données
    - arrêt propre avec un message si l'API est injoignable

Utilisation :
    python rapport.py                  -> rapport complet, CSV + JSON
    python rapport.py --user 3         -> rapport d'un seul utilisateur
    python rapport.py --format csv     -> uniquement le CSV (ou --format json)
"""

import argparse
import csv
import json
import sys
from pathlib import Path

import api   # notre module d'appel à l'API (api.py, dans le même dossier)

DOSSIER = Path(__file__).parent   # les fichiers sont créés à côté du script
COLONNES = ["id", "nom", "ville", "articles", "commentaires_recus", "taches", "taux_termine", "albums"]


def charger_donnees():
    """Récupère toutes les ressources nécessaires : une seule requête par route."""
    donnees = {}
    for route in ["/users", "/posts", "/comments", "/todos", "/albums"]:
        resultat = api.appel_api(route)
        if resultat is None:
            # Arrêt propre : message clair au lieu d'un plantage
            print(f"\nErreur : impossible de récupérer {route}. L'API est injoignable.")
            print("Le rapport n'a pas pu être généré.")
            sys.exit(1)
        donnees[route.strip("/")] = resultat
    return donnees


def calculer_statistiques(donnees):
    """Calcule les statistiques de chaque utilisateur et renvoie une liste de dictionnaires."""
    # Statistiques initialisées à 0 pour chaque utilisateur trouvé dans /users
    stats = {}
    for u in donnees["users"]:
        stats[u["id"]] = {
            "id": u["id"],
            "nom": u["name"],
            "ville": u["address"]["city"],
            "articles": 0,
            "commentaires_recus": 0,
            "taches": 0,
            "taches_terminees": 0,
            "albums": 0,
        }

    # Auteur de chaque article : {id_article: id_utilisateur}
    auteur_article = {a["id"]: a["userId"] for a in donnees["posts"]}

    # Articles écrits par chaque utilisateur
    for a in donnees["posts"]:
        if a["userId"] in stats:
            stats[a["userId"]]["articles"] += 1

    # Commentaires reçus : on remonte commentaire -> article -> auteur (jointure)
    for c in donnees["comments"]:
        auteur = auteur_article.get(c["postId"])
        if auteur in stats:
            stats[auteur]["commentaires_recus"] += 1

    # Tâches et tâches terminées
    for t in donnees["todos"]:
        if t["userId"] in stats:
            stats[t["userId"]]["taches"] += 1
            if t["completed"]:
                stats[t["userId"]]["taches_terminees"] += 1

    # Albums
    for al in donnees["albums"]:
        if al["userId"] in stats:
            stats[al["userId"]]["albums"] += 1

    # Taux de tâches terminées (en %, arrondi à 1 décimale)
    for s in stats.values():
        s["taux_termine"] = round(s["taches_terminees"] / s["taches"] * 100, 1) if s["taches"] else 0.0

    # Tri par commentaires reçus décroissants (puis par id en cas d'égalité)
    return sorted(stats.values(), key=lambda s: (-s["commentaires_recus"], s["id"]))


def exporter_csv(lignes):
    """Écrit rapport.csv avec le module csv (une ligne par utilisateur)."""
    chemin = DOSSIER / "rapport.csv"
    with open(chemin, "w", newline="", encoding="utf-8") as fichier:
        # extrasaction="ignore" : on n'écrit que les colonnes demandées
        writer = csv.DictWriter(fichier, fieldnames=COLONNES, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(lignes)
    print(f"Fichier créé : {chemin.name}")


def exporter_json(lignes):
    """Écrit rapport.json, indenté et lisible."""
    chemin = DOSSIER / "rapport.json"
    donnees = [{col: ligne[col] for col in COLONNES} for ligne in lignes]
    with open(chemin, "w", encoding="utf-8") as fichier:
        # indent=2 : indentation lisible ; ensure_ascii=False : garde les accents
        json.dump(donnees, fichier, indent=2, ensure_ascii=False)
    print(f"Fichier créé : {chemin.name}")


def afficher_resume(lignes):
    """Affiche le résumé demandé dans le terminal."""
    print("\n=== Résumé ===")

    # Utilisateur le plus actif : score = articles écrits + tâches terminées + albums créés
    # (les commentaires reçus ne sont pas comptés : ce sont des actions des autres)
    def score(s):
        return s["articles"] + s["taches_terminees"] + s["albums"]

    meilleur_score = max(score(s) for s in lignes)
    plus_actifs = [s["nom"] for s in lignes if score(s) == meilleur_score]
    if len(plus_actifs) == 1:
        print(f"Utilisateur le plus actif     : {plus_actifs[0]} (score {meilleur_score})")
    else:
        print(f"Utilisateurs les plus actifs  : {', '.join(plus_actifs)} (égalité, score {meilleur_score})")
    print("  (score = articles + tâches terminées + albums)")

    moyenne = sum(s["taux_termine"] for s in lignes) / len(lignes)
    print(f"Moyenne du taux de tâches terminées : {moyenne:.1f} %")
    print(f"Nombre total de requêtes HTTP envoyées : {api.nb_requetes}")


def main():
    # Options de la ligne de commande (partie "Pour aller plus loin")
    parser = argparse.ArgumentParser(description="Rapport d'activité des utilisateurs JSONPlaceholder")
    parser.add_argument("--user", type=int, help="id d'un utilisateur : rapport de cet utilisateur seulement")
    parser.add_argument("--format", choices=["csv", "json"], help="format d'export (par défaut : les deux)")
    args = parser.parse_args()

    donnees = charger_donnees()
    lignes = calculer_statistiques(donnees)

    if args.user is not None:
        lignes = [s for s in lignes if s["id"] == args.user]
        if not lignes:
            print(f"Erreur : l'utilisateur {args.user} n'existe pas.")
            sys.exit(1)

    # Affichage du tableau dans le terminal
    print(f"\n{'id':>3} {'nom':<26}{'ville':<16}{'articles':>9}{'comment.':>9}{'tâches':>8}{'taux %':>8}{'albums':>8}")
    for s in lignes:
        print(f"{s['id']:>3} {s['nom']:<26}{s['ville']:<16}{s['articles']:>9}{s['commentaires_recus']:>9}"
              f"{s['taches']:>8}{s['taux_termine']:>8}{s['albums']:>8}")
    print()

    if args.format in (None, "csv"):
        exporter_csv(lignes)
    if args.format in (None, "json"):
        exporter_json(lignes)

    afficher_resume(lignes)


if __name__ == "__main__":
    main()
