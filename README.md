# TP API & Web Services : TMDB avec Postman

### **Étudiante :** Nirzara BARUA

Travaux pratiques réalisés dans le cadre du cours **API et Web Services**.

| TP | Sujet | Dossier |
|---|---|---|
| TP1 | Utilisation d'une API (TMDB) avec Postman | [`TP1-Utilisation-API`](./TP1-Utilisation-API) |


---

## TP1 : Utilisation de l'API TMDB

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
