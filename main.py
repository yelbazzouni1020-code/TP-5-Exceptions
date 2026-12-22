import logging
import sys

from csv_reader import (
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
    charger_csv,
)


def main():
    logging.basicConfig(
        filename="erreurs.log",
        format="%(asctime)s %(levelname)s %(message)s",
        encoding="utf-8",
    )
    chemin = sys.argv[1] if len(sys.argv) > 1 else "articles.csv"
    try:
        articles = charger_csv(chemin)
    except FichierIntrouvableException as e:
        logging.error(e)
        print("Erreur de fichier :", e)
    except LigneInvalideException as e:
        logging.error(e)
        print("Erreur de format :", e)
    except PrixNegatifException as e:
        logging.error(e)
        print("Erreur de prix :", e)
    except CsvException as e:
        logging.error(e)
        print("Erreur CSV :", e)
    else:
        for article in articles:
            print(f"{article['id']} - {article['nom']} : {article['prix']:.2f} €")


if __name__ == "__main__":
    main()