# Data Art – Backend Python

## Présentation

Le backend Python est responsable du traitement des fichiers CSV importés par les utilisateurs et de la transformation des données numériques en paramètres artistiques exploitables par le frontend.

Il assure le nettoyage, l'analyse, la normalisation et la transformation des données. Il met également à disposition une API REST permettant au frontend JavaScript de communiquer avec le backend.

## Technologies utilisées

- **Python** : langage principal.
- **Pandas** : manipulation et analyse des fichiers CSV.
- **NumPy** : calculs et transformations numériques.
- **FastAPI** : création de l'API REST.
- **Uvicorn** : lancement du serveur API.

## Structure du dossier

```text
backend/
├── __init__.py
├── main.py
├── processing.py
└── README.md
```

- `main.py` : définit l'application FastAPI et gère la réception des fichiers CSV.
- `processing.py` : contient les fonctions de traitement et de transformation des données.
- `__init__.py` : permet d'utiliser le dossier backend comme un package Python.
- `README.md` : documentation du backend.

## Installation

Depuis la racine du projet, installer les dépendances :

```bash
pip install -r requirements.txt
```

## Lancement de l'API

Depuis la racine du projet, exécuter :

```bash
uvicorn backend.main:app --reload
```

L'API sera accessible à l'adresse :

`http://127.0.0.1:8000`

La documentation interactive est disponible ici :

`http://127.0.0.1:8000/docs`

## Points d'accès de l'API

### GET /

Permet de vérifier que l'API fonctionne.

Exemple de réponse :

```json
{
  "message": "Data Art API is running"
}
```

### POST /api/process

Permet d'envoyer un fichier CSV au backend pour traitement.

**Caractéristiques de la requête :**

- Méthode : `POST`
- Route : `/api/process`
- Type de contenu : `multipart/form-data`
- Paramètre : `file` (fichier CSV)

**Réponse :**

L'API retourne un objet JSON organisé en trois sections principales :

| Champ | Description |
|---|---|
| `metadata` | Informations sur le dataset : dimensions, noms des colonnes et valeurs manquantes |
| `statistics` | Statistiques calculées sur les colonnes numériques |
| `artistic_data` | Paramètres artistiques générés à partir des valeurs normalisées |

## Pipeline de traitement des données

Le module `processing.py` exécute les étapes suivantes :

1. **Importation** : lecture du fichier CSV.
2. **Inspection** : récupération des dimensions, noms des colonnes, types de données et valeurs manquantes.
3. **Sélection** : identification des colonnes numériques.
4. **Nettoyage** : gestion des valeurs manquantes et infinies.
5. **Analyse statistique** : calcul de la moyenne, médiane, écart-type, minimum et maximum.
6. **Normalisation** : mise à l'échelle des valeurs entre 0 et 1.
7. **Mapping artistique** : transformation des valeurs normalisées en paramètres visuels.

## Paramètres artistiques générés

Chaque colonne numérique est transformée en plusieurs paramètres :

| Paramètre | Plage de valeurs | Utilisation visuelle |
|---|---|---|
| `angle` | 0 à 2π radians | Orientation |
| `hue` | 0 à 300 | Teinte des couleurs |
| `length` | 20 à 200 | Longueur des éléments |
| `density` | 10 à 100 | Densité visuelle |
| `rotation` | 0 à 360 degrés | Rotation des éléments |

Ces paramètres permettent au frontend de contrôler différentes propriétés de l'œuvre générative.

## Intégration avec le frontend

Le frontend JavaScript peut envoyer un fichier CSV au backend via la route `/api/process`.

Exemple d'utilisation :

```javascript
async function processCSV(file) {
    const formData = new FormData();
    formData.append("file", file);

    const response = await fetch(
        "http://127.0.0.1:8000/api/process",
        {
            method: "POST",
            body: formData
        }
    );

    if (!response.ok) {
        throw new Error("Échec du traitement du CSV");
    }

    return await response.json();
}
```

Le JSON retourné peut ensuite être utilisé par JavaScript et p5.js pour générer l'œuvre visuelle.

## Gestion des erreurs

L'API prévoit la gestion de plusieurs erreurs :

- Extension de fichier invalide.
- Fichier CSV vide.
- Absence de colonnes numériques.
- Erreur lors du traitement des données.

Les erreurs sont retournées avec un code HTTP approprié et un message explicatif.

## Remarques

- Le backend est conçu pour traiter différents formats de datasets CSV.
- Seules les colonnes numériques sont actuellement utilisées pour la génération artistique.
- Les données originales ne sont pas modifiées.
- Le backend s'occupe exclusivement du traitement des données et de la génération des paramètres.
- Le frontend est responsable du rendu graphique et des interactions visuelles.

## État du développement

Le pipeline de traitement Python est développé et testé sur un jeu de données d'exemple.

L'intégration avec FastAPI et les tests de communication avec le frontend doivent être validés avant le déploiement final.