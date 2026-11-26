"""Répartir des blocs de révision avant les contrôles."""
import argparse
import json
from datetime import date
from pathlib import Path


def entier(valeur):
    if type(valeur) is not int or valeur < 0:
        raise ValueError("Les blocs doivent être des entiers positifs ou nuls.")
    return valeur


def jour(texte):
    valeur = date.fromisoformat(texte)
    if valeur.isoformat() != texte:
        raise ValueError("Utilisez une date AAAA-MM-JJ.")
    return valeur


def planifier(donnees):
    jours = sorted((jour(d), entier(n)) for d, n in donnees["jours"].items())
    if not isinstance(donnees["matieres"], list):
        raise ValueError("matieres doit être une liste.")
    besoins = {}
    echeances = {}
    for matiere in donnees["matieres"]:
        nom = matiere["nom"].strip()
        if not nom or nom in besoins:
            raise ValueError("Chaque matière doit avoir un nom unique.")
        besoins[nom] = entier(matiere["blocs"])
        echeances[nom] = jour(matiere["controle"])
    priorites = sorted(besoins, key=lambda nom: (echeances[nom], nom))
    lignes = []
    for date_jour, disponible in jours:
        for nom in priorites:
            if date_jour < echeances[nom] and disponible and besoins[nom]:
                nombre = min(disponible, besoins[nom])
                lignes.append((date_jour.isoformat(), nom, nombre))
                disponible -= nombre
                besoins[nom] -= nombre
    return lignes, {nom: n for nom, n in besoins.items() if n}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fichier", type=Path)
    args = parser.parse_args()
    try:
        lignes, manque = planifier(json.loads(args.fichier.read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError, AttributeError, KeyError) as erreur:
        parser.exit(2, f"Données invalides : {erreur}\n")
    for date_jour, nom, nombre in lignes:
        print(f"{date_jour} | {nom} | {nombre * 25} min")
    for nom, nombre in manque.items():
        print(f"Non planifié | {nom} | {nombre * 25} min")
    if not manque:
        print("Tout est planifié.")


if __name__ == "__main__":
    main()
