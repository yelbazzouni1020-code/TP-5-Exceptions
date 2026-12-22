import os
import tempfile
import unittest

from csv_reader import (
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
    charger_csv,
)


class TestChargerCsv(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.dossier.cleanup()

    def creer_csv(self, contenu):
        chemin = os.path.join(self.dossier.name, "test.csv")
        with open(chemin, "w", encoding="utf-8") as fichier:
            fichier.write(contenu)
        return chemin

    def test_csv_valide(self):
        chemin = self.creer_csv("id;nom;prix\n1;Stylo;1.5\n\n2;Cahier;3\n3;Sac;25.9\n")
        articles = charger_csv(chemin)
        self.assertEqual(len(articles), 3)
        self.assertEqual(articles[0], {"id": "1", "nom": "Stylo", "prix": 1.5})

    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv(os.path.join(self.dossier.name, "absent.csv"))

    def test_prix_texte(self):
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.creer_csv("1;Stylo;abc\n"))

    def test_prix_negatif(self):
        with self.assertRaises(PrixNegatifException):
            charger_csv(self.creer_csv("1;Stylo;-2\n"))

    def test_colonne_manquante(self):
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.creer_csv("1;Stylo\n"))

    def test_colonne_en_trop(self):
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.creer_csv("1;Stylo;2;bleu\n"))


if __name__ == "__main__":
    unittest.main()