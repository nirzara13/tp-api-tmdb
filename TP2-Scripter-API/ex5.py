"""
TP2 - Exercice 5 : Gérer les erreurs
Objectif : rendre un script robuste face aux ressources absentes,
aux coupures réseau et aux lenteurs.
API : JSONPlaceholder (https://jsonplaceholder.typicode.com)

Tableau demandé par le sujet, complété (il est aussi affiché à la fin du script) :

| Situation             | Exception ou code                          | Réaction du script                                         |
|-----------------------|--------------------------------------------|------------------------------------------------------------|
| Ressource introuvable | Code 404 -> requests.exceptions.HTTPError  | Message clair, renvoie None, PAS de nouvel essai           |
| Serveur injoignable   | requests.exceptions.ConnectionError        | Nouveaux essais après 1 s, 2 s, 4 s, puis abandon propre   |
| Réponse trop lente    | requests.exceptions.Timeout (timeout=2)    | Nouveaux essais après 1 s, 2 s, 4 s, puis abandon propre   |
| Erreur serveur        | Code 5xx -> requests.exceptions.HTTPError  | Nouveaux essais après 1 s, 2 s, 4 s, puis abandon propre   |
"""

import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2   # délai maximal (en secondes) appliqué à TOUTES les requêtes (question 4)


# ---------------------------------------------------------------------------
# Question 1 : appeler une ressource qui n'existe pas
# ---------------------------------------------------------------------------
print("=== Question 1 : /users/999 ===")

reponse = requests.get(f"{BASE_URL}/users/999", timeout=TIMEOUT)
print("Code de retour  :", reponse.status_code)   # 404 = Not Found
print("reponse.json()  :", reponse.json())        # {} = objet JSON vide
# On obtient 404 (ressource non trouvée) et un dictionnaire vide.
# Attention : requests ne lève PAS d'exception tout seul sur un 404.
# Sans vérification, le script continuerait avec un dictionnaire vide
# et planterait plus loin (par exemple KeyError sur ["name"]).


# ---------------------------------------------------------------------------
# Question 2 : get_user(user_id) renvoie None si l'utilisateur n'existe pas
# ---------------------------------------------------------------------------
print("\n=== Question 2 : get_user robuste ===")


def get_user(user_id):
    """Renvoie le dictionnaire de l'utilisateur, ou None en cas d'erreur."""
    try:
        reponse = requests.get(f"{BASE_URL}/users/{user_id}", timeout=TIMEOUT)
        # raise_for_status() lève une HTTPError si le code est 4xx ou 5xx
        reponse.raise_for_status()
        return reponse.json()
    except requests.exceptions.HTTPError:
        if reponse.status_code == 404:
            print(f"Erreur : l'utilisateur {user_id} n'existe pas (404).")
        else:
            print(f"Erreur HTTP {reponse.status_code} pour l'utilisateur {user_id}.")
        return None
    except requests.exceptions.Timeout:
        print("Erreur : le serveur met trop de temps à répondre.")
        return None
    except requests.exceptions.ConnectionError:
        print("Erreur : impossible de joindre le serveur.")
        return None


utilisateur = get_user(1)
print("get_user(1)   ->", utilisateur["name"] if utilisateur else None)
print("get_user(999) ->", get_user(999))


# ---------------------------------------------------------------------------
# Question 3 : simuler une panne réseau (adresse inexistante)
# ---------------------------------------------------------------------------
print("\n=== Question 3 : serveur injoignable ===")

try:
    requests.get("https://jsonplaceholder.invalid/users/1", timeout=TIMEOUT)
except requests.exceptions.ConnectionError as erreur:
    # Le nom de domaine .invalid n'existe pas : la connexion est impossible
    print("ConnectionError interceptée :", type(erreur).__name__)
    print("Le script continue au lieu de planter.")


# ---------------------------------------------------------------------------
# Question 4 : délai maximal (timeout) et interception de Timeout
# ---------------------------------------------------------------------------
print("\n=== Question 4 : réponse trop lente ===")

# Toutes les requêtes de ce fichier utilisent timeout=TIMEOUT (2 secondes).
# Pour provoquer un dépassement, on utilise ici un délai volontairement
# minuscule (0,001 s) : le serveur ne peut pas répondre aussi vite.
try:
    requests.get(f"{BASE_URL}/users/1", timeout=0.001)
except requests.exceptions.Timeout as erreur:
    print("Timeout intercepté :", type(erreur).__name__)
    print("Le script continue au lieu d'attendre indéfiniment.")
# Remarque : Timeout doit être testé AVANT ConnectionError dans un même try/except,
# car ConnectTimeout hérite des deux exceptions.


# ---------------------------------------------------------------------------
# Question 5 : appel_api avec nouvelles tentatives et attente croissante
# ---------------------------------------------------------------------------
print("\n=== Question 5 : appel_api avec nouvelles tentatives ===")


def appel_api(url, tentatives=3):
    """
    Envoie un GET vers url et renvoie le JSON, ou None en cas d'échec.
    - Erreur réseau (ConnectionError, Timeout) ou code 5xx : nouvel essai,
      avec une attente croissante de 1 s, 2 s, 4 s (jusqu'à `tentatives` nouveaux essais).
    - Code 4xx (ex : 404) : pas de nouvel essai, car réessayer ne changerait rien.
    """
    for essai in range(tentatives + 1):   # 1 essai initial + `tentatives` nouveaux essais
        try:
            reponse = requests.get(url, timeout=TIMEOUT)

            if reponse.status_code >= 500:
                # Erreur côté serveur : peut être temporaire -> on réessaie
                raise requests.exceptions.HTTPError(f"erreur serveur {reponse.status_code}")

            if reponse.status_code >= 400:
                # Erreur côté client (404...) : la requête est fausse -> inutile de réessayer
                print(f"  Erreur {reponse.status_code} : ressource introuvable, pas de nouvel essai.")
                return None

            return reponse.json()   # succès

        # Timeout est placé avant ConnectionError (voir remarque de la question 4)
        except (requests.exceptions.Timeout,
                requests.exceptions.ConnectionError,
                requests.exceptions.HTTPError) as erreur:
            print(f"  Essai {essai + 1} échoué ({type(erreur).__name__})")
            if essai < tentatives:
                attente = 2 ** essai   # 1 s, puis 2 s, puis 4 s
                print(f"  Nouvel essai dans {attente} s...")
                time.sleep(attente)

    print("  Abandon : le service est indisponible.")
    return None


print("Cas 1 : ressource existante")
resultat = appel_api(f"{BASE_URL}/users/1")
print("  Résultat :", resultat["name"] if resultat else None)

print("\nCas 2 : ressource introuvable (404, aucun nouvel essai)")
print("  Résultat :", appel_api(f"{BASE_URL}/users/999"))

print("\nCas 3 : serveur injoignable (nouveaux essais après 1 s, 2 s, 4 s)")
print("  Résultat :", appel_api("https://jsonplaceholder.invalid/users"))

print("\nCas 4 : erreur serveur 503 (nouveaux essais après 1 s, 2 s, 4 s)")
# httpbin.org/status/503 renvoie volontairement une erreur 503
print("  Résultat :", appel_api("https://httpbin.org/status/503"))


# ---------------------------------------------------------------------------
# Tableau récapitulatif demandé dans le rendu
# ---------------------------------------------------------------------------
print("\n=== Tableau récapitulatif ===")
tableau = [
    ("Situation", "Exception ou code", "Réaction du script"),
    ("Ressource introuvable", "404 -> HTTPError", "Message clair, renvoie None, pas de nouvel essai"),
    ("Serveur injoignable", "ConnectionError", "Nouveaux essais (1 s, 2 s, 4 s) puis abandon"),
    ("Réponse trop lente", "Timeout (timeout=2)", "Nouveaux essais (1 s, 2 s, 4 s) puis abandon"),
    ("Erreur serveur", "5xx -> HTTPError", "Nouveaux essais (1 s, 2 s, 4 s) puis abandon"),
]
for situation, code, reaction in tableau:
    print(f"{situation:<23} | {code:<20} | {reaction}")