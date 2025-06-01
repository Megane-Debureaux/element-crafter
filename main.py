import os
import sys

main_dir_path = __file__[:-8]       # On enleve le nom du fichier (\main.py -> les 8 derniers caracteres)
os.chdir(main_dir_path)

sys.path.append("src")              # On ajoute le dossier src pour les imports

from GlobalController import GlobalController

global_controller = GlobalController()