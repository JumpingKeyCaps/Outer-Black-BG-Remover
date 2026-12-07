<div align="center">
  <img src="readme_header.png" alt="Raymond" width="400">
</div>


# Outer-Black-BG-Remover

[![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](https://scipy.org/)
[![Pillow](https://img.shields.io/badge/Pillow-PNG%20RGBA-lightgrey)](#)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&logoColor=white)](#)
[![Workflow](https://img.shields.io/badge/Workflow-Drag%20%26%20Drop-orange)](#)
[![Offline](https://img.shields.io/badge/Mode-100%25%20Local-success)](#)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)




Un outil en ligne de commande et **Glisser-Déposer (Drag & Drop)** ultra-rapide, 100 % local et gratuit,
conçu pour détourer automatiquement les sprites et assets graphiques générés sur fond noir (idéal pour les pipelines de jeux vidéo 2D, le layering et le parallax).


## Pourquoi cet outil ?

Les outils de détourage en ligne classiques sont souvent payants, limités en résolution (downscaling), ou nécessitent d'envoyer ses assets sur des serveurs tiers. 

Quant aux méthodes de seuillage naïves (`if pixel == black: alpha = 0`), elles détruisent les détails sombres à l'intérieur des personnages (vêtements noirs, ombrages, cheveux).


### Comment ça marche ?

Ce script utilise une approche par **étiquetage des composantes connexes (Connected-Component Labeling)** via `SciPy` et `NumPy` :

1. **Isolation des pixels sombres :** Détection des pixels proches du noir pur selon un seuil de tolérance ajustable.
2. **Détection topologique :** Séparation des îlots de pixels noirs en régions distinctes.
3. **Filtrage par les bords :** Seules les régions noires connectées aux bordures extérieures de l'image sont rendues transparentes (`Alpha = 0`).
4. **Préservation totale :** Tout le noir situé à l'intérieur d'un contour fermé (comme un liseré blanc ou une silhouette) est intégralement préservé.


---


## Prérequis & Dépendances

### 1. Installer Python

Assure-toi d'avoir **Python 3.8+** installé sur ta machine.

> *Sous Windows, pense à bien cocher la case **"Add Python to PATH"** lors de l'installation.*

### 2. Installer les librairies requises

Ouvre un terminal et installe les trois dépendances nécessaires :

```bash
pip install numpy Pillow scipy
```

## Utilisation (Workflow)

L'outil est pensé pour s'intégrer sans friction dans un flux de production sous Windows :

1. Assure-toi que les fichiers `detoureur.py` et `detoureur.bat` sont placés dans le même répertoire.
2. Prends ton image brute sur fond noir (ex. `character_raw.png`).
3. **Glisse et dépose** le fichier image directement sur l'icône de **`detoureur.bat`**.
4. L'image détourée est générée instantanément dans le même dossier sous le nom `character_raw_propre.png`.

### Utilisation en ligne de commande (CLI)

Tu peux également l'appeler directement depuis un terminal ou un autre script :

```bash
python detoureur.py chemin/vers/ton_image.png
```

## Configuration avancée

Si ton fond noir présente de légers artefacts de compression (ex. bruit JPEG ou dégradé très sombre), tu peux ajuster la variable `tolerance` directement dans `detoureur.py` :

```python
def remove_outer_black_background(image_path, tolerance=15):
```

* **`tolerance=5`** : Très strict (idéal pour les rendus PNG parfaits).
* **`tolerance=15`** *(Défaut)* : Bon équilibre pour absorber le léger bruit autour du sujet sans mordre dans le liseré.
* **`tolerance=30+`** : Agressif (utile pour les images fortement compressées).

## Structure du projet

```text
├── detoureur.py       # Script principal de traitement matriciel (NumPy / SciPy)
├── detoureur.bat      # Lanceur Windows permettant le Drag & Drop
└── README.md        # Documentation du projet
```

## Licence

Ce projet est distribué sous licence **MIT**. Libre à toi de le modifier, l'intégrer dans tes pipelines de production ou l'adapter à d'autres couleurs de fond.
