# TP API & Web Services : TMDB (Postman) et JSONPlaceholder (Python)

### **Étudiante :** Nirzara BARUA

Travaux pratiques réalisés dans le cadre du cours **API et Web Services**.

Les deux TP se trouvent dans ce même dépôt, chacun dans son dossier :

| TP | Sujet | Dossier |
|---|---|---|
| TP1 | Utilisation d'une API (TMDB) avec Postman | [`TP1-Utilisation-API`](./TP1-Utilisation-API) |
| TP2 | Scripter avec une API REST (JSONPlaceholder) en Python | [`TP2-Scripter-API`](./TP2-Scripter-API) |

---

## TP1 : Utilisation de l'API TMDB avec Postman

### Documentation publiée
**Lien de la documentation Postman :** https://documenter.getpostman.com/view/42818534/2sBYPy1WYV

### Contenu du dossier
| Fichier | Description |
|---|---|
| `TP1_TMDB.postman_collection.json` | Export de la collection Postman (format v2.1), à importer dans Postman |
| `captures/ex6-runner-1.png` et `captures/ex6-runner-2.png` | Résultats de l'exécution du dossier Ex 6 (Collection Runner) |
| `captures/ex7-doc-navigation-privee.png` | Documentation publiée ouverte en navigation privée |

### Configuration
- **URL de base :** `https://api.themoviedb.org/3` (variable `{{base_url}}`)
- **Authentification :** clé API TMDB passée en paramètre `api_key` (variable `{{api_key}}`), définie au niveau de la collection et héritée par toutes les requêtes
- **Méthode HTTP :** GET uniquement (lecture de données, aucune modification côté serveur)

> 🔒 La clé API n'est pas incluse dans ce dépôt. Pour utiliser la collection, importez-la dans Postman puis créez un environnement contenant `base_url` et votre propre `api_key` (marquée comme *sensitive*).

### Exercices réalisés
| Exercice | Endpoint | Objectif |
|---|---|---|
| 1.1 | `GET /search/movie` | Rechercher un film par titre ("Inception" → ID 27205) |
| 1.2 | `GET /discover/movie` | Rechercher des films avec filtres (année 2010, note ≥ 7, ≥ 1000 votes, tri par note) |
| 2 | `GET /movie/{id}` | Détails d'un film (+ casting avec `append_to_response=credits`) |
| 3 | `GET /search/person` | Rechercher un acteur (Leonardo DiCaprio → ID 6193) |
| 4 | `GET /person/{id}/movie_credits` | Filmographie d'un acteur |
| 5 | `GET /movie/popular` | 30 films les plus populaires (pages 1 et 2, 20 résultats par page) |
| 6 | `GET /movie/{id}` (x6) | Comparer les notes TMDB de 6 films de Leonardo DiCaprio |
| 7 | Publication | Génération et publication de la documentation Postman |

### Exercice 6 : réponse
Quels sont les trois films avec les meilleures notes TMDB ?

| Rang | Film | ID | Note TMDB | Votes | Popularité |
|---|---|---|---|---|---|
| 1 | Inception | 27205 | 8.373 | 40965 | 58.78 |
| 2 | Django Unchained | 68718 | 8.194 | 29128 | 24.49 |
| 3 | Shutter Island | 11324 | 8.194 | 26980 | 22.25 |
| 4 | Les Infiltrés | 1422 | 8.16 | 17067 | 20.33 |
| 5 | Le Loup de Wall Street | 106646 | 8.027 | 27110 | 29.68 |
| 6 | Titanic | 597 | 7.9 | 28229 | 37.44 |

**Réponse : Inception, Django Unchained et Shutter Island.**
Django Unchained et Shutter Island ont la même note ; ils sont départagés par le nombre de votes.

Remarque : Titanic est le 2e film le plus populaire mais le moins bien noté. La popularité (activité du moment) et la note (`vote_average`) sont deux indicateurs indépendants.

*Notes relevées le 10/12/2026 : elles évoluent avec les votes des utilisateurs.*

### Exercice 7 : réponse
Mon URL est-elle bien publiée et accessible depuis le web ?

**Oui.** La documentation a été publiée depuis Postman (*Publish docs*, sans environnement associé pour ne pas exposer la clé API). Elle s'ouvre dans une fenêtre de **navigation privée**, donc sans être connecté à Postman, ce qui confirme qu'elle est publique et accessible depuis le web (voir `captures/ex7-doc-navigation-privee.png`).




---

## TP2 : Scripter avec une API REST (JSONPlaceholder)

Interrogation de l'API **JSONPlaceholder** (`https://jsonplaceholder.typicode.com`) depuis des scripts Python avec la bibliothèque `requests`. Cette API gratuite, sans clé, simule un blog (utilisateurs, articles, commentaires, tâches, albums).

### Prérequis et exécution
```
pip install requests
cd TP2-Scripter-API
python ex1.py
```

### Contenu du dossier
| Fichier | Exercice | Description |
|---|---|---|
| `ex1.py` | 1 | Première requête GET, lecture du JSON, fonction `get_user` |
| `ex2.py` | 2 | Paramètres de requête, filtrage, comparaison des temps, pagination |
| `ex3.py` | 3 | Combinaison de plusieurs ressources (jointures), optimisation |
| `ex4.py` | 4 | POST, PUT, PATCH, DELETE et en-tête Content-Type |
| `blog.py` | 4 | Client en ligne de commande (`lire`, `creer`, `modifier`, `supprimer`) |
| `ex5.py` | 5 | Gestion des erreurs (404, panne réseau, timeout, nouveaux essais) |
| `api.py` | 6 | Module d'appel à l'API (timeout, gestion des erreurs, compteur de requêtes) |
| `rapport.py` | 6 | Rapport d'activité des utilisateurs (importe `api.py`) |
| `rapport.csv` / `rapport.json` | 6 | Fichiers générés par `rapport.py` |

### Exercice 1 : Première requête GET
- `reponse.json()` renvoie un **dictionnaire** (`dict`) pour un objet JSON (`/users/1`), et une **liste** (`list`) pour un tableau JSON (`/users`).
- Utilisateur n°1 : Leanne Graham, Sincere@april.biz, Gwenborough.

### Exercice 2 : Paramètres de requête et filtrage
- URL construite par `requests` : `https://jsonplaceholder.typicode.com/todos?userId=3&completed=true`
- Utilisateur n°5 : 20 tâches, dont **12 terminées** et **8 non terminées**.
- Pourcentages de tâches terminées identiques avec les deux méthodes (de 30 % à 60 %).

| Méthode | Requêtes HTTP | Temps mesuré |
|---|---|---|
| a) une requête filtrée par utilisateur | 10 | 6,827 s |
| b) une seule requête `/todos` + regroupement en Python | 1 | 0,650 s |

**Explication de l'écart :** chaque requête HTTP a un coût fixe (aller-retour réseau, connexion, traitement par le serveur) : la méthode a le paie 10 fois, la méthode b une seule fois. Le regroupement de 200 tâches en Python se fait en mémoire et est quasi instantané, d'où une méthode b environ 10 fois plus rapide.

- Pagination : `?_limit=10&_page=2` renvoie les articles 11 à 20.

### Exercice 3 : Combiner plusieurs ressources
- Article 1 : auteur **Leanne Graham**, **5** commentaires.
- Utilisateur le plus commenté : **égalité parfaite**, chacun des 10 utilisateurs a reçu **50 commentaires** (10 articles × 5 commentaires).
- Commentateurs des articles de l'utilisateur 1 : **50 domaines d'e-mail différents**.
- Optimisation : **3 requêtes HTTP** au total (`/users`, `/posts`, `/comments`), tous les calculs étant faits en mémoire.

### Exercice 4 : Créer, modifier, supprimer
- **POST** : code **201 Created** (et non 200), car une nouvelle ressource a été créée ; id attribué : **101**.
- **PUT contre PATCH** : PATCH ne modifie que les champs envoyés (le titre change, `body` et `userId` sont conservés). PUT remplace toute la ressource : en n'envoyant que le titre, les champs **`body` et `userId` disparaissent**.
- **DELETE** : code **200**, corps de réponse vide `{}`.
- L'en-tête `Content-Type: application/json; charset=UTF-8` est bien envoyé (vérifié avec `reponse.request.headers`).
- Observation : deux créations successives renvoient toutes les deux l'id 101, ce qui confirme que JSONPlaceholder simule les écritures sans les enregistrer.

Utilisation de `blog.py` :
```
python blog.py lire 5
python blog.py creer "Titre" "Contenu"
python blog.py modifier 5 "Nouveau titre"
python blog.py supprimer 5
```

### Exercice 5 : Gérer les erreurs
- `/users/999` renvoie **404** et un JSON vide `{}`.

| Situation | Exception ou code | Réaction du script |
|---|---|---|
| Ressource introuvable | 404 → `HTTPError` | Message clair, renvoie `None`, pas de nouvel essai |
| Serveur injoignable | `ConnectionError` | Nouveaux essais après 1 s, 2 s, 4 s, puis abandon propre |
| Réponse trop lente | `Timeout` (`timeout=2`) | Nouveaux essais après 1 s, 2 s, 4 s, puis abandon propre |
| Erreur serveur | 5xx → `HTTPError` | Nouveaux essais après 1 s, 2 s, 4 s, puis abandon propre |

### Exercice 6 : Mini-projet, rapport d'activité
`api.py` regroupe les appels à l'API (timeout, gestion des erreurs, nouveaux essais, compteur de requêtes) ; `rapport.py` l'importe, calcule les statistiques et génère `rapport.csv` (trié par commentaires reçus décroissants) et `rapport.json` (indenté).

**Contraintes respectées :**
- **5 requêtes HTTP** au total, une par route (limite : 6) ;
- aucun identifiant ni nombre d'utilisateurs écrit en dur ;
- arrêt propre avec un message si l'API est injoignable.

**Résumé obtenu :**
- Utilisateurs les plus actifs : **Chelsey Dietrich et Clementina DuBuque** (égalité, score 32 = articles + tâches terminées + albums)
- Moyenne du taux de tâches terminées : **45,0 %**
- Nombre total de requêtes HTTP envoyées : **5**

**Options (« Pour aller plus loin ») :**
```
python rapport.py --user 3          # rapport d'un seul utilisateur
python rapport.py --format csv      # export CSV uniquement
python rapport.py --format json     # export JSON uniquement
```
