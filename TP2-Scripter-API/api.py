"""
TP2 - Exercice 6 : module api.py
Regroupe les fonctions d'appel à l'API JSONPlaceholder, avec timeout
et gestion des erreurs (reprise de l'exercice 5). Ce module est importé par rapport.py.
"""

import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2          # délai maximal (en secondes) pour chaque requête

nb_requetes = 0      # compteur de toutes les requêtes HTTP envoyées (nouveaux essais compris)


def appel_api(route, tentatives=3):
    """
    Envoie un GET vers BASE_URL + route et renvoie le JSON, ou None en cas d'échec.
    - Erreur réseau (ConnectionError, Timeout) ou code 5xx : nouvel essai
      avec une attente croissante de 1 s, 2 s, 4 s.
    - Code 4xx (ex : 404) : pas de nouvel essai.
    """
    global nb_requetes
    url = f"{BASE_URL}{route}"

    for essai in range(tentatives + 1):   # 1 essai initial + `tentatives` nouveaux essais
        try:
            nb_requetes += 1
            reponse = requests.get(url, timeout=TIMEOUT)

            if reponse.status_code >= 500:
                raise requests.exceptions.HTTPError(f"erreur serveur {reponse.status_code}")

            if reponse.status_code >= 400:
                print(f"Erreur {reponse.status_code} sur {route} : pas de nouvel essai.")
                return None

            return reponse.json()

        # Timeout est placé avant ConnectionError (ConnectTimeout hérite des deux)
        except (requests.exceptions.Timeout,
                requests.exceptions.ConnectionError,
                requests.exceptions.HTTPError) as erreur:
            print(f"Essai {essai + 1} échoué sur {route} ({type(erreur).__name__})")
            if essai < tentatives:
                attente = 2 ** essai   # 1 s, 2 s, 4 s
                print(f"Nouvel essai dans {attente} s...")
                time.sleep(attente)

    return None
