from domeniu.entities import Film, Client, Inchirieri
from domeniu.validator import ValidatorFilm, ValidatorClient, ValidatorInchirieri
from datetime import date
import unittest

def test_film():
    film = Film(1,"The green mile","Frank Darabont","Film fain", "drama", 120)
    assert (film.get_titlu() == "The green mile")
    assert (film.get_descriere() == "Film fain")
    assert (film.get_gen() == "drama")
    assert(film.get_durata()== 120)

def test_validation_film():
    f = Film(1234, "The green mile","Frank Darabont", "Film politist despre un prizonier special", "drama", 179)
    val = ValidatorFilm()
    val.validate(f)

    f1=Film(1422, "The green mile","Frank Darabont","Film fain", "drama", 256)
    try:
        val.validate(f1)
        assert False
    except ValueError:
        assert True

def test_client():
    client = Client(1,"Andrei","1234567891011","Sibiu")
    assert(client.get_id()==1)
    assert(client.get_nume() == 'Andrei')
    assert(client.get_CNP() == "1234567891011")
    assert(client.get_localitate() == 'Sibiu')

def test_validator_client():
    c1 = Client(1,"Andrei","1234567891011","Sibiu")
    val = ValidatorClient()
    val.validate(c1)

    c2 = Client(2,"Alex","123","Suceava")
    try:
        val.validate(c2)
        assert False
    except ValueError:
        assert True
def test_inchiriere():
    inchiriere = Inchirieri(1,1,1,12/10/2024,15/10/2024)
    assert(inchiriere.get_id()==1)
    assert(inchiriere.get_film() == 1)
    assert(inchiriere.get_client() == 1)
    assert(inchiriere.get_inchiriere() == 12/10/2024)
    assert (inchiriere.get_returnare() == 15/10/2024)

def test_validator_inchiriere():
    inchiriere = Inchirieri(1,1,1,date(2024,10,12),date(2024,10,15))
    val = ValidatorInchirieri()
    val.validate(inchiriere)
    inchiriere2 = Inchirieri(2,2,2,1,1)
    try:
        val.validate(inchiriere2)
        assert False
    except ValueError:
        assert True


class TestDomain(unittest.TestCase):

    def test_film(self):
        film = Film(1, "The green mile", "Frank Darabont", "Film fain", "drama", 120)
        self.assertEqual(film.get_titlu(), "The green mile")
        self.assertEqual(film.get_descriere(), "Film fain")
        self.assertEqual(film.get_gen(), "drama")
        self.assertEqual(film.get_durata(), 120)

    def test_validation_film(self):
        f = Film(1234, "The green mile", "Frank Darabont", "Film politist despre un prizonier special", "drama", 179)
        val = ValidatorFilm()

        try:
            val.validate(f)
        except ValueError:
            self.fail("Validarea filmului valid a eșuat neașteptat.")

        f1 = Film(1422, "", "Frank Darabont", "Film fain", "drama", 256)

        with self.assertRaises(ValueError):
            val.validate(f1)

    def test_client(self):
        client = Client(1, "Andrei", "1234567891011", "Sibiu")
        self.assertEqual(client.get_id(), 1)
        self.assertEqual(client.get_nume(), 'Andrei')
        self.assertEqual(client.get_CNP(), "1234567891011")
        self.assertEqual(client.get_localitate(), 'Sibiu')

    def test_validator_client(self):
        c1 = Client(1, "Andrei", "1234567891011", "Sibiu")
        val = ValidatorClient()

        try:
            val.validate(c1)
        except ValueError:
            self.fail("Validarea clientului valid a eșuat neașteptat.")

        c2 = Client(2, "Alex", "123", "Suceava")

        with self.assertRaises(ValueError):
            val.validate(c2)

    def test_inchiriere(self):
        data_inchiriere = 12 / 10 / 2024
        data_returnare = 15 / 10 / 2024

        inchiriere = Inchirieri(1, 1, 1, data_inchiriere, data_returnare)
        self.assertEqual(inchiriere.get_id(), 1)
        self.assertEqual(inchiriere.get_film(), 1)
        self.assertEqual(inchiriere.get_client(), 1)
        self.assertAlmostEqual(inchiriere.get_inchiriere(), data_inchiriere)
        self.assertAlmostEqual(inchiriere.get_returnare(), data_returnare)

    def test_validator_inchiriere(self):
        inchiriere = Inchirieri(1, 1, 1, date(2024, 10, 12), date(2024, 10, 15))
        val = ValidatorInchirieri()

        try:
            val.validate(inchiriere)
        except ValueError:
            self.fail("Validarea închirierii valide a eșuat neașteptat.")

        inchiriere2 = Inchirieri(2, 2, 2, 1, 1)

        with self.assertRaises(ValueError):
            val.validate(inchiriere2)