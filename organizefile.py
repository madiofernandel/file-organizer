import os
import shutil


EXTENSIONS = {
    'PDF': ['.pdf'],
    'IMAGES': ['.jpg', '.jpeg', '.png', '.jfif'],
    'VIDEOS': ['.mp4', '.mkv', '.ts'],
    'MUSIQUE': ['.mp3'],
    'DOCS': ['.docx', '.txt', '.doc'],
    'CODE': ['.py', '.html', '.css'],
    'AUTRES': [] 
}

def organiser_fichiers():
    
    dossier_source = os.path.dirname(os.path.abspath(__file__))
    
    print(f"Tri en cours dans: {dossier_source}...")
    print("---------------------------------")

    
    for fichier in os.listdir(dossier_source):
        chemin_complet_fichier = os.path.join(dossier_source, fichier)

        
        if os.path.isdir(chemin_complet_fichier) or fichier == os.path.basename(__file__):
            continue

        nom, extension = os.path.splitext(fichier)
        extension = extension.lower()

        dossier_cible = "AUTRES" 
        for dossier, exts in EXTENSIONS.items():
            if extension in exts:
                dossier_cible = dossier
                break
        

        chemin_dossier_cible = os.path.join(dossier_source, dossier_cible)
        os.makedirs(chemin_dossier_cible, exist_ok=True)


        shutil.move(chemin_complet_fichier, os.path.join(chemin_dossier_cible, fichier))
        print(f"Deplacé: {fichier} -> {dossier_cible}/")

    print("---------------------------------")
    print("Tri terminé ")

if __name__ == "__main__":
    organiser_fichiers()
    input("Appuyez sur Entrée pour quitter...")