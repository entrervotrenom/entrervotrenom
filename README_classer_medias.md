# Programme de Classement de Médias

Ce programme Python classe automatiquement vos fichiers photos et vidéos dans une arborescence de dossiers organisée par année et mois.

## 📁 Structure de l'arborescence

Le programme crée la structure suivante dans le dossier de destination :

```
Dossier_Destination/
├── 2024/
│   ├── 01 - Janvier 2024/
│   ├── 02 - Février 2024/
│   ├── 03 - Mars 2024/
│   ├── ...
│   └── 12 - Décembre 2024/
├── 2025/
│   ├── 01 - Janvier 2025/
│   ├── 02 - Février 2025/
│   └── ...
└── 2026/
    └── ... (jusqu'à l'année en cours)
```

## 🎯 Format des fichiers

Les fichiers doivent avoir un nom commençant par la date au format **AAAA-MM-JJ** :

- ✅ `20241107_101347.jpg` → 2024/11 - Novembre 2024/
- ✅ `20240515_142230.mp4` → 2024/05 - Mai 2024/
- ✅ `20241225_090000.png` → 2024/12 - Décembre 2024/

**Extensions supportées :**
- **Photos** : .jpg, .jpeg, .png, .gif, .bmp, .tiff, .webp, .heic, .raw, etc.
- **Vidéos** : .mp4, .mov, .avi, .mkv, .flv, .wmv, .webm, etc.

## 🚀 Utilisation

### 1. Classement normal

```bash
python classer_medias.py /chemin/vers/dossier_source /chemin/vers/dossier_destination
```

Exemple :
```bash
python classer_medias.py ./MesPhotos ./PhotosClassees
```

### 2. Mode simulation (test sans déplacement)

Pour voir ce qui serait fait sans déplacer les fichiers :

```bash
python classer_medias.py ./MesPhotos ./PhotosClassees --simulation
```

### 3. Sans création d'arborescence

Si l'arborescence existe déjà et que vous voulez juste classer les fichiers :

```bash
python classer_medias.py ./MesPhotos ./PhotosClassees --pas-creer-arborescence
```

## ⚠️ Comportement

- **Années supportées** : De 2024 jusqu'à l'année en cours
- **Fichiers non conformes** : Les fichiers dont le nom ne commence pas par AAAAMMJJ sont ignorés
- **Fichiers existants** : Si un fichier existe déjà dans le dossier de destination, il ne sera pas écrasé
- **Création de dossiers** : Les dossiers sont créés automatiquement s'ils n'existent pas

## 📝 Exemple complet

```bash
# Créer un dossier pour les photos à classer
mkdir MesPhotos

# Y placer des fichiers (exemples)
# MesPhotos/20241107_101347.jpg
# MesPhotos/20240515_142230.mp4
# MesPhotos/20241225_090000.png

# Exécuter le classement
python classer_medias.py MesPhotos PhotosClassees

# Résultat :
# PhotosClassees/2024/11 - Novembre 2024/20241107_101347.jpg
# PhotosClassees/2024/05 - Mai 2024/20240515_142230.mp4
# PhotosClassees/2024/12 - Décembre 2024/20241225_090000.png
```

## 🔧 Prérequis

- Python 3.x installé sur votre ordinateur
- Accès en lecture/écriture aux dossiers source et destination

## 📄 Fichier principal

- `classer_medias.py` : Le script principal à exécuter

## 🎨 Personnalisation

Vous pouvez modifier le script pour :
- Changer les extensions de fichiers supportées (ligne `EXTENSIONS_MEDIAS`)
- Modifier l'année de début (par défaut 2024)
- Changer le format des noms de dossiers mois
