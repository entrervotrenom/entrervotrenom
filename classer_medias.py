#!/usr/bin/env python3
"""
Programme de classement de fichiers photos et vidéos selon une arborescence calendaire.

Ce script prend les fichiers dans un dossier source et les classe dans une arborescence
de dossiers organisée par année et mois au format "XX - NomMois AAAA".

Format attendu des fichiers: AAAAMMJJ_... (ex: 20241107_101347)
"""

import os
import re
import shutil
from datetime import datetime
import argparse
import sys

# Mapping des numéros de mois vers les noms en français
MOIS_FR = {
    1: "Janvier",
    2: "Février", 
    3: "Mars",
    4: "Avril",
    5: "Mai",
    6: "Juin",
    7: "Juillet",
    8: "Août",
    9: "Septembre",
    10: "Octobre",
    11: "Novembre",
    12: "Décembre"
}

# Extensions de fichiers à traiter (photos et vidéos)
EXTENSIONS_MEDIAS = {
    # Photos
    '.jpg', '.jpeg', '.jpe', '.jfif', '.png', '.gif', '.bmp', '.tiff', '.tif',
    '.webp', '.heic', '.heif', '.raw', '.arw', '.cr2', '.cr3', '.dng', '.nef', '.orf',
    
    # Vidéos
    '.mp4', '.mov', '.avi', '.mkv', '.flv', '.wmv', '.webm', '.m4v', '.mpg', '.mpeg',
    '.3gp', '.3g2', '.mts', '.m2ts', '.ts', '.ogv'
}


def est_fichier_media(nom_fichier):
    """Vérifie si le fichier est un média (photo ou vidéo) basé sur son extension."""
    ext = os.path.splitext(nom_fichier)[1].lower()
    return ext in EXTENSIONS_MEDIAS


def extraire_date_depuis_nom(nom_fichier):
    """
    Extrait la date du début du nom de fichier.
    Format attendu: AAAAMMJJ_... ou AAAAMMJJ-... ou AAAAMMJJ ...
    
    Returns:
        tuple: (annee, mois, jour) ou None si le format n'est pas trouvé
    """
    # Supprimer l'extension pour l'analyse
    nom_sans_ext = os.path.splitext(nom_fichier)[0]
    
    # Chercher le pattern AAAAMMJJ au début du nom
    # Le pattern doit être au tout début du nom de fichier
    match = re.match(r'^(\d{4})(\d{2})(\d{2})', nom_sans_ext)
    
    if match:
        annee = int(match.group(1))
        mois = int(match.group(2))
        jour = int(match.group(3))
        
        # Validation des valeurs
        if 2024 <= annee <= datetime.now().year:
            if 1 <= mois <= 12:
                if 1 <= jour <= 31:  # Validation basique du jour
                    return annee, mois, jour
    
    return None


def creer_nom_dossier_mois(mois, annee):
    """Crée le nom du dossier mois au format 'XX - NomMois AAAA'"""
    nom_mois = MOIS_FR.get(mois, f"Mois_{mois}")
    return f"{mois:02d} - {nom_mois} {annee}"


def creer_arborescence(dossier_destination, annee_debut=2024):
    """
    Crée l'arborescence de dossiers années et mois.
    
    Args:
        dossier_destination: Chemin du dossier de destination
        annee_debut: Année de début (par défaut 2024)
    """
    annee_fin = datetime.now().year
    
    for annee in range(annee_debut, annee_fin + 1):
        # Créer le dossier année
        dossier_annee = os.path.join(dossier_destination, str(annee))
        os.makedirs(dossier_annee, exist_ok=True)
        
        # Créer les dossiers mois pour chaque année
        for mois in range(1, 13):
            nom_dossier_mois = creer_nom_dossier_mois(mois, annee)
            dossier_mois = os.path.join(dossier_annee, nom_dossier_mois)
            os.makedirs(dossier_mois, exist_ok=True)
    
    print(f"Arborescence créée dans: {dossier_destination}")
    print(f"Années: {annee_debut} à {annee_fin}")


def classer_fichier(fichier, dossier_source, dossier_destination):
    """
    Classe un fichier dans la bonne arborescence.
    
    Args:
        fichier: Nom du fichier à classer
        dossier_source: Dossier source contenant le fichier
        dossier_destination: Dossier de destination pour l'arborescence
        
    Returns:
        bool: True si le fichier a été classé, False sinon
    """
    # Extraire la date du nom de fichier
    date_info = extraire_date_depuis_nom(fichier)
    
    if date_info is None:
        print(f"⚠️  Format de date non reconnu pour: {fichier}")
        return False
    
    annee, mois, jour = date_info
    
    # Vérifier que l'année est dans la plage autorisée
    if annee < 2024 or annee > datetime.now().year:
        print(f"⚠️  Année {annee} hors plage (2024-{datetime.now().year}) pour: {fichier}")
        return False
    
    # Créer les chemins de destination
    dossier_annee = os.path.join(dossier_destination, str(annee))
    nom_dossier_mois = creer_nom_dossier_mois(mois, annee)
    dossier_mois = os.path.join(dossier_annee, nom_dossier_mois)
    
    # Créer les dossiers s'ils n'existent pas
    os.makedirs(dossier_mois, exist_ok=True)
    
    # Chemin source et destination complets
    chemin_source = os.path.join(dossier_source, fichier)
    chemin_destination = os.path.join(dossier_mois, fichier)
    
    # Déplacer le fichier
    try:
        shutil.move(chemin_source, chemin_destination)
        print(f"✅ {fichier} -> {annee}/{nom_dossier_mois}/")
        return True
    except Exception as e:
        print(f"❌ Erreur lors du déplacement de {fichier}: {e}")
        return False


def classer_dossier(dossier_source, dossier_destination, creer_arborescence_au_prealable=True):
    """
    Classe tous les fichiers médias d'un dossier source vers la destination.
    
    Args:
        dossier_source: Chemin du dossier source
        dossier_destination: Chemin du dossier de destination
        creer_arborescence_au_prealable: Si True, crée l'arborescence avant de classer
    """
    # Vérifier que le dossier source existe
    if not os.path.exists(dossier_source):
        print(f"❌ Dossier source introuvable: {dossier_source}")
        return False
    
    if not os.path.isdir(dossier_source):
        print(f"❌ Le chemin source n'est pas un dossier: {dossier_source}")
        return False
    
    # Créer le dossier de destination s'il n'existe pas
    os.makedirs(dossier_destination, exist_ok=True)
    
    # Créer l'arborescence si demandé
    if creer_arborescence_au_prealable:
        creer_arborescence(dossier_destination)
    
    # Lister tous les fichiers dans le dossier source
    fichiers = os.listdir(dossier_source)
    
    # Filtrer uniquement les fichiers médias
    fichiers_medias = [f for f in fichiers 
                      if os.path.isfile(os.path.join(dossier_source, f)) 
                      and est_fichier_media(f)]
    
    if not fichiers_medias:
        print(f"ℹ️  Aucun fichier média trouvé dans: {dossier_source}")
        return True
    
    print(f"📁 Trouvé {len(fichiers_medias)} fichier(s) média à classer...")
    print("-" * 50)
    
    # Classer chaque fichier
    fichiers_classes = 0
    for fichier in sorted(fichiers_medias):
        if classer_fichier(fichier, dossier_source, dossier_destination):
            fichiers_classes += 1
    
    print("-" * 50)
    print(f"✅ Classement terminé: {fichiers_classes}/{len(fichiers_medias)} fichier(s) classé(s)")
    
    return True


def choisir_dossier(titre):
    """
    Ouvre une fenêtre de sélection de dossier et retourne le chemin choisi.
    Utilise tkinter pour une interface graphique simple.
    """
    try:
        import tkinter as tk
        from tkinter import filedialog
        
        root = tk.Tk()
        root.withdraw()  # Cache la fenêtre principale
        
        # Configurer le titre de la fenêtre de dialogue
        root.title(titre)
        
        # Ouvrir la boîte de dialogue pour choisir un dossier
        dossier = filedialog.askdirectory(title=titre)
        
        root.destroy()
        return dossier
        
    except ImportError:
        # Si tkinter n'est pas disponible, demander manuellement
        print(f"\n{titre}")
        print("Veuillez entrer le chemin du dossier :")
        return input("Chemin : ").strip()


def interface_graphique():
    """
    Lance l'interface graphique pour choisir les dossiers source et destination.
    """
    print("🚀 Classement de fichiers médias")
    print("=" * 50)
    
    # Choisir le dossier source
    dossier_source = choisir_dossier("Sélectionnez le dossier SOURCE (contenant vos photos/vidéos)")
    
    if not dossier_source:
        print("❌ Aucun dossier source sélectionné. Opération annulée.")
        return False
    
    print(f"\n✅ Dossier source : {dossier_source}")
    
    # Choisir le dossier destination
    dossier_destination = choisir_dossier("Sélectionnez le dossier DESTINATION (où classer les fichiers)")
    
    if not dossier_destination:
        print("❌ Aucun dossier destination sélectionné. Opération annulée.")
        return False
    
    print(f"✅ Dossier destination : {dossier_destination}")
    print()
    
    # Demander confirmation
    print("Résumé :")
    print(f"  Source : {dossier_source}")
    print(f"  Destination : {dossier_destination}")
    print()
    
    try:
        import tkinter as tk
        from tkinter import messagebox
        
        root = tk.Tk()
        root.withdraw()
        
        response = messagebox.askyesno(
            "Confirmation",
            f"Voulez-vous classer les fichiers de:\n{dossier_source}\n\nvers:\n{dossier_destination}?"
        )
        root.destroy()
        
        if not response:
            print("❌ Opération annulée par l'utilisateur.")
            return False
            
    except ImportError:
        # Si tkinter n'est pas disponible, demander confirmation en console
        confirmation = input("Voulez-vous continuer ? (o/n) : ").strip().lower()
        if confirmation not in ['o', 'oui', 'y', 'yes']:
            print("❌ Opération annulée.")
            return False
    
    # Exécuter le classement
    try:
        success = classer_dossier(dossier_source, dossier_destination)
        
        if success:
            try:
                import tkinter as tk
                from tkinter import messagebox
                root = tk.Tk()
                root.withdraw()
                messagebox.showinfo("Succès", "Classement terminé avec succès !")
                root.destroy()
            except ImportError:
                print("\n✅ Classement terminé avec succès !")
        
        return success
        
    except Exception as e:
        print(f"❌ Erreur : {e}")
        try:
            import tkinter as tk
            from tkinter import messagebox
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")
            root.destroy()
        except ImportError:
            pass
        return False


def main():
    """Fonction principale du programme."""
    parser = argparse.ArgumentParser(
        description="Classe les fichiers photos et vidéos dans une arborescence calendaire.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemples:
  python classer_medias.py /chemin/vers/source /chemin/vers/destination
  python classer_medias.py ./photos ./photos_classées
  python classer_medias.py --gui  (pour l'interface graphique)
        """
    )
    
    parser.add_argument(
        'source',
        nargs='?',
        help='Dossier source contenant les fichiers à classer (optionnel si --gui)'
    )
    
    parser.add_argument(
        'destination',
        nargs='?',
        help='Dossier de destination pour l\'arborescence calendaire (optionnel si --gui)'
    )
    
    parser.add_argument(
        '--gui',
        action='store_true',
        help='Lancer l\'interface graphique pour sélectionner les dossiers'
    )
    
    parser.add_argument(
        '--pas-creer-arborescence',
        action='store_true',
        help='Ne pas créer l\'arborescence au préalable'
    )
    
    parser.add_argument(
        '--simulation',
        action='store_true',
        help='Mode simulation: affiche ce qui serait fait sans déplacer les fichiers'
    )
    
    args = parser.parse_args()
    
    # Si aucun argument n'est fourni ou si --gui est spécifié, lancer l'interface graphique
    if args.gui or (args.source is None and args.destination is None):
        return 0 if interface_graphique() else 1
    
    # Mode ligne de commande classique
    print("🚀 Classement de fichiers médias")
    print(f"Source: {args.source}")
    print(f"Destination: {args.destination}")
    print()
    
    # En mode simulation, on ne fait que l'analyse
    if args.simulation:
        print("🔍 MODE SIMULATION - Aucun fichier ne sera déplacé")
        print()
        
        # Vérifier le dossier source
        if not os.path.exists(args.source):
            print(f"❌ Dossier source introuvable: {args.source}")
            return 1
        
        # Lister et analyser les fichiers
        fichiers = os.listdir(args.source)
        fichiers_medias = [f for f in fichiers 
                          if os.path.isfile(os.path.join(args.source, f)) 
                          and est_fichier_media(f)]
        
        print(f"Fichiers médias trouvés: {len(fichiers_medias)}")
        print()
        
        for fichier in sorted(fichiers_medias):
            date_info = extraire_date_depuis_nom(fichier)
            if date_info:
                annee, mois, jour = date_info
                nom_dossier_mois = creer_nom_dossier_mois(mois, annee)
                print(f"📄 {fichier} -> {annee}/{nom_dossier_mois}/")
            else:
                print(f"⚠️  {fichier} (format de date non reconnu)")
        
        return 0
    
    # Mode normal: classer les fichiers
    try:
        success = classer_dossier(
            args.source,
            args.destination,
            creer_arborescence_au_prealable=not args.pas_creer_arborescence
        )
        return 0 if success else 1
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())