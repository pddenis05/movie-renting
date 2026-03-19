from domeniu.entities import Film, Client, Inchirieri
from repos.repo_filme import RepoFilmeMemory
from repos.repo_clienti import RepoClientiMemory
from repos.repo_inchirieri import RepoInchirieriMemory
from services.service_inchirieri import ServiceInchirieri
from domeniu.validator import ValidatorInchirieri
from datetime import date
import unittest


def test_adauga_inchiriere_ok():
    # creez repo-uri și validator
    repo_filme = RepoFilmeMemory()
    repo_clienti = RepoClientiMemory()
    repo_inchirieri = RepoInchirieriMemory()
    validator = ValidatorInchirieri()

    repo_clienti.add(Client(1, "Ana","1234567891011","Suceava"))
    repo_clienti.add(Client(2, "Bogdan","1234567891012","Botosani"))

    repo_filme.add(Film(1, "Matrix", "Director", "Descriere","sci-fi",120))
    repo_filme.add(Film(2, "Inception", "Director1", "Descriere","sci-fi",150))

    service = ServiceInchirieri(repo_filme, repo_clienti, repo_inchirieri, validator)

    service.adauga_inchiriere(1, 1, 1, "10/12/2024", "14/12/2024")
    inch = service.get_all()
    assert len(inch) == 1
    assert inch[0].get_client().get_id() == 1
    assert inch[0].get_film().get_id() == 1
    try:
        service.adauga_inchiriere(2, 99, 1, "10/12/2024", "14/12/2024")
        assert False
    except ValueError:
        assert True
    try:
        service.adauga_inchiriere(3, 1, 99, "10/12/2024", "14/12/2024")
        assert False
    except ValueError:
        assert True


def test_cele_mai_inchiriate_filme():
    repo_filme = RepoFilmeMemory()
    repo_clienti = RepoClientiMemory()
    repo_inchirieri = RepoInchirieriMemory()
    validator = ValidatorInchirieri()

    repo_clienti.add(Client(1, "Ana", "1234567891011", "Suceava"))
    repo_clienti.add(Client(2, "Bogdan", "1234567891012", "Botosani"))

    repo_filme.add(Film(1, "Matrix", "Director", "Descriere", "sci-fi", 120))
    repo_filme.add(Film(2, "Inception", "Director1", "Descriere", "sci-fi", 150))

    service = ServiceInchirieri(repo_filme, repo_clienti, repo_inchirieri, validator)

    service.adauga_inchiriere(1, 1, 1, "10/12/2024", "11/12/2024")
    service.adauga_inchiriere(2, 2, 1, "12/12/2024", "13/12/2024")
    service.adauga_inchiriere(3, 1, 2, "14/12/2024", "15/12/2024")

    rezultat = service.cele_mai_inchiriate_filme()
    assert rezultat[0][0] == "Matrix"
    assert rezultat[0][1] == 2



def test_clienti_dupa_nr_filme():
    repo_filme = RepoFilmeMemory()
    repo_clienti = RepoClientiMemory()
    repo_inchirieri = RepoInchirieriMemory()
    validator = ValidatorInchirieri()

    repo_clienti.add(Client(1, "Ana", "1234567891011", "Suceava"))
    repo_clienti.add(Client(2, "Bogdan", "1234567891012", "Botosani"))

    repo_filme.add(Film(1, "Matrix", "Director", "Descriere", "sci-fi", 120))
    repo_filme.add(Film(2, "Inception", "Director1", "Descriere", "sci-fi", 150))

    service = ServiceInchirieri(repo_filme, repo_clienti, repo_inchirieri, validator)

    service.adauga_inchiriere(1, 1, 1, "10/12/2024", "11/12/2024")
    service.adauga_inchiriere(2, 1, 2, "12/12/2024", "13/12/2024")
    service.adauga_inchiriere(3, 2, 1, "14/12/2024", "15/12/2024")

    rezultat = service.clienti_dupa_nr_filme()
    assert rezultat[0][0].get_id() == 1
    assert rezultat[0][1] == 2


def test_top_30_clienti():
    repo_filme = RepoFilmeMemory()
    repo_clienti = RepoClientiMemory()
    repo_inchirieri = RepoInchirieriMemory()
    validator = ValidatorInchirieri()

    repo_clienti.add(Client(1, "Ana", "1234567891011", "Suceava"))
    repo_clienti.add(Client(2, "Bogdan", "1234567891012", "Botosani"))

    repo_filme.add(Film(1, "Matrix", "Director", "Descriere", "sci-fi", 120))
    repo_filme.add(Film(2, "Inception", "Director1", "Descriere", "sci-fi", 150))

    service = ServiceInchirieri(repo_filme, repo_clienti, repo_inchirieri, validator)

    service.adauga_inchiriere(1, 1, 1, "10/12/2024", "11/12/2024")
    service.adauga_inchiriere(2, 1, 2, "12/12/2024", "13/12/2024")
    service.adauga_inchiriere(3, 2, 1, "14/12/2024", "15/12/2024")

    top = service.top_30_clienti()
    assert len(top) == 1
    assert top[0][0].get_id() == 1


def test_clienti_dupa_nume():
    repo_filme = RepoFilmeMemory()
    repo_clienti = RepoClientiMemory()
    repo_inchirieri = RepoInchirieriMemory()
    validator = ValidatorInchirieri()

    repo_clienti.add(Client(1, "Ana", "1234567891011", "Suceava"))
    repo_clienti.add(Client(2, "Bogdan", "1234567891012", "Botosani"))


    service = ServiceInchirieri(repo_filme, repo_clienti, repo_inchirieri, validator)

    lista = service.clienti_dupa_nume()
    nume = [c.get_nume() for c in lista]
    assert nume == sorted(nume)


class TestServiceInchirieri(unittest.TestCase):

    def setUp(self):
        self.repo_filme = RepoFilmeMemory()
        self.repo_clienti = RepoClientiMemory()
        self.repo_inchirieri = RepoInchirieriMemory()
        self.validator = ValidatorInchirieri()
        self.service = ServiceInchirieri(self.repo_filme, self.repo_clienti, self.repo_inchirieri, self.validator)

        self.client_ana = Client(1, "Ana", "1234567891011", "Suceava")
        self.client_bogdan = Client(2, "Bogdan", "1234567891012", "Botosani")
        self.film_matrix = Film(1, "Matrix", "Director", "Descriere", "sci-fi", 120)
        self.film_inception = Film(2, "Inception", "Director1", "Descriere", "sci-fi", 150)

        self.repo_clienti.add(self.client_ana)
        self.repo_clienti.add(self.client_bogdan)
        self.repo_filme.add(self.film_matrix)
        self.repo_filme.add(self.film_inception)

    def test_adauga_inchiriere_ok(self):
        self.service.adauga_inchiriere(1, 1, 1, "10/12/2024", "14/12/2024")
        inch = self.service.get_all()
        self.assertEqual(len(inch), 1)
        self.assertEqual(inch[0].get_client().get_id(), 1)
        self.assertEqual(inch[0].get_film().get_id(), 1)

        with self.assertRaises(ValueError):
            self.service.adauga_inchiriere(2, 99, 1, "10/12/2024", "14/12/2024")

        with self.assertRaises(ValueError):
            self.service.adauga_inchiriere(3, 1, 99, "10/12/2024", "14/12/2024")

    def test_cele_mai_inchiriate_filme(self):
        self.service.adauga_inchiriere(1, 1, 1, "10/12/2024", "11/12/2024")
        self.service.adauga_inchiriere(2, 2, 1, "12/12/2024", "13/12/2024")
        self.service.adauga_inchiriere(3, 1, 2, "14/12/2024", "15/12/2024")

        rezultat = self.service.cele_mai_inchiriate_filme()

        self.assertEqual(len(rezultat), 2)
        self.assertEqual(rezultat[0][0], "Matrix")
        self.assertEqual(rezultat[0][1], 2)

    def test_clienti_dupa_nr_filme(self):
        self.service.adauga_inchiriere(1, 1, 1, "10/12/2024", "11/12/2024")
        self.service.adauga_inchiriere(2, 1, 2, "12/12/2024", "13/12/2024")
        self.service.adauga_inchiriere(3, 2, 1, "14/12/2024", "15/12/2024")

        rezultat = self.service.clienti_dupa_nr_filme()

        self.assertEqual(rezultat[0][0].get_id(), 1)
        self.assertEqual(rezultat[0][1], 2)

        self.assertEqual(rezultat[1][0].get_id(), 2)
        self.assertEqual(rezultat[1][1], 1)

    def test_top_30_clienti(self):
        self.service.adauga_inchiriere(1, 1, 1, "10/12/2024", "11/12/2024")
        self.service.adauga_inchiriere(2, 1, 2, "12/12/2024", "13/12/2024")
        self.service.adauga_inchiriere(3, 2, 1, "14/12/2024", "15/12/2024")

        top = self.service.top_30_clienti()

        self.assertGreater(len(top), 0)

        self.assertEqual(top[0][0].get_id(), 1)
        self.assertAlmostEqual(top[0][1], 2.0)

    def test_clienti_dupa_nume(self):
        lista = self.service.clienti_dupa_nume()

        nume = [c.get_nume() for c in lista]

        self.assertEqual(nume[0], "Ana")
        self.assertEqual(nume[1], "Bogdan")
        self.assertEqual(nume, sorted(nume))



