import tkinter as tk
from tkinter import font

# Créer une fenêtre principale
root = tk.Tk()

# Récupérer la liste des familles de polices disponibles
available_fonts = list(font.families())

# Afficher la liste dans la console
print("Polices supportées par Tkinter :")
for f in available_fonts:
    print(f)
