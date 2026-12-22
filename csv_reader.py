import csv
import math


class CsvException(Exception):
    pass


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


def charger_csv(chemin):
    articles = []
    try:
        with open(chemin, encoding="utf-8-sig", newline="") as fichier:
            lecteur = csv.reader(fichier, delimiter=";")
            for numero, ligne in enumerate(lecteur, start=1):
                if not any(champ.strip() for champ in ligne):
                    continue
                champs = [champ.strip() for champ in ligne]
                if numero == 1 and champs == ["id", "nom", "prix"]:
                    continue
                articles.append(_convertir_ligne(champs, numero))
    except FileNotFoundError:
        raise FichierIntrouvableException(f"Fichier introuvable : {chemin}")
    except UnicodeDecodeError:
        raise LigneInvalideException("Le fichier n'est pas encodé en UTF-8.")
    return articles


def _convertir_ligne(champs, numero):
    if len(champs) != 3:
        raise LigneInvalideException(f"Ligne {numero} : 3 colonnes attendues, {len(champs)} trouvées.")
    identifiant, nom, texte_prix = champs
    if not identifiant or not nom:
        raise LigneInvalideException(f"Ligne {numero} : id ou nom vide.")
    try:
        prix = float(texte_prix)
    except ValueError:
        raise LigneInvalideException(f"Ligne {numero} : prix non numérique ({texte_prix}).")
    if not math.isfinite(prix):
        raise LigneInvalideException(f"Ligne {numero} : prix non numérique ({texte_prix}).")
    if prix <= 0:
        raise PrixNegatifException(f"Ligne {numero} : le prix doit être supérieur à 0.")
    return {"id": identifiant, "nom": nom, "prix": prix}