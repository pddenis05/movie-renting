from domeniu.validator import ValidatorFilm
from repos.repo_filme import RepoFilmeMemory
from repos.repo_inchirieri import RepoInchirieriMemory
from services.service_filme import ServiceFilme
import unittest

def test_genereaza_filme():
    test_repo = RepoFilmeMemory()
    test_val= ValidatorFilm()
    test_repo_inchirieri = RepoInchirieriMemory()
    test_service = ServiceFilme(test_repo,test_repo_inchirieri, test_val)

    test_service.genereaza_filme(10)
    assert test_service.get_numar_filme() == 10

def test_add_film_service():
    test_repo = RepoFilmeMemory()
    test_val= ValidatorFilm()
    test_repo_inchirieri = RepoInchirieriMemory()
    test_service = ServiceFilme(test_repo, test_repo_inchirieri, test_val)
    test_service.add_film(1, "The green mile","Frank Darabont", "film fain", "drama", 179)
    assert test_service.get_numar_filme() == 1

    try:
        test_service.add_film(1, "The green mile","Frank Darabont", "film fain", "drama",104)
        assert False
    except ValueError:
        assert True

    try:
        test_service.add_film(2, "", "","", "cool", 256)
        assert False
    except ValueError as e:
        assert True

def test_delete_film_service():
    test_repo = RepoFilmeMemory()
    test_val= ValidatorFilm()
    test_repo_inchirieri = RepoInchirieriMemory()
    test_service = ServiceFilme(test_repo, test_repo_inchirieri, test_val)
    test_service.add_film(1, "The green mile","Frank Darabont", "film fain", "drama", 179)
    assert test_service.get_numar_filme() == 1
    test_service.add_film(2, "American psycho","Marry Harron", "film fain rau", "horror",104)
    test_service.delete_film(2)
    assert test_service.get_numar_filme() == 1
    try:
        test_repo.remove(3)
        assert False
    except ValueError as e:
        assert True
def test_cauta_dupa_director():
    test_repo = RepoFilmeMemory()
    test_val= ValidatorFilm()
    test_repo_inchirieri = RepoInchirieriMemory()
    test_service = ServiceFilme(test_repo, test_repo_inchirieri, test_val)
    test_service.add_film(1, "Inception", "Christopher Nolan","vis în vis", "Sci-Fi", 148)
    test_service.add_film(2, "Interstellar", "Christopher Nolan","spațiu și timp", "Sci-Fi", 169, )
    test_service.add_film(3, "Titanic", "James Cameron","navă", "drama", 165, )
    rezultat= test_service.cauta_dupa_director("Christopher Nolan")
    assert len(rezultat) == 2
    assert rezultat[0].get_titlu() == "Inception"
    assert rezultat[1].get_titlu() == "Interstellar"

    try:
        test_service.cauta_dupa_director("Quentin Tarantino")
        assert False
    except ValueError:
        assert True

def test_update_film_service():
    test_repo = RepoFilmeMemory()
    test_val= ValidatorFilm()
    test_repo_inchirieri = RepoInchirieriMemory()
    test_service = ServiceFilme(test_repo, test_repo_inchirieri, test_val)
    test_service.add_film(1, "The green mile","Frank Darabont", "film fain", "drama", 179)
    assert test_service.get_numar_filme() == 1
    test_service.update_film(1,"American psycho","Marry Harron", "film fain rau", "horror", 104)
    assert test_service.get_numar_filme() == 1
    try:
        test_service.update_film(3,"America psycho","Marry Harron", "film fain rau", "horror", 104)
        assert False
    except ValueError as e:
        assert True
    try:
        test_service.update_film(1,"","","","cool",256)
        assert False
    except ValueError as e:
        assert True


class TestServiceFilme(unittest.TestCase):

    def setUp(self):
        self.test_repo = RepoFilmeMemory()
        self.test_val = ValidatorFilm()
        self.test_repo_inchirieri = RepoInchirieriMemory()
        self.test_service = ServiceFilme(self.test_repo, self.test_repo_inchirieri, self.test_val)

        self.id1 = 1
        self.id2 = 2
        self.titlu1 = "The green mile"
        self.director1 = "Frank Darabont"
        self.descriere1 = "film fain"
        self.gen1 = "drama"
        self.durata1 = 179

    def test_genereaza_filme(self):
        self.test_service.genereaza_filme(10)
        self.assertEqual(self.test_service.get_numar_filme(), 10)

    def test_add_film_service(self):
        self.test_service.add_film(self.id1, self.titlu1, self.director1, self.descriere1, self.gen1, self.durata1)
        self.assertEqual(self.test_service.get_numar_filme(), 1)

        with self.assertRaises(ValueError):
            self.test_service.add_film(self.id1, self.titlu1, self.director1, self.descriere1, self.gen1, 104)

        with self.assertRaises(ValueError):
            self.test_service.add_film(self.id2, "", "", "", "cool", 256)

    def test_delete_film_service(self):
        self.test_service.add_film(self.id1, self.titlu1, self.director1, self.descriere1, self.gen1, self.durata1)
        self.test_service.add_film(self.id2, "American psycho", "Marry Harron", "film fain rau", "horror", 104)

        self.test_service.delete_film(self.id2)
        self.assertEqual(self.test_service.get_numar_filme(), 1)

        with self.assertRaises(ValueError):
            self.test_repo.remove(3)

    def test_cauta_dupa_director(self):
        self.test_service.add_film(1, "Inception", "Christopher Nolan", "vis în vis", "Sci-Fi", 148)
        self.test_service.add_film(2, "Interstellar", "Christopher Nolan", "spațiu și timp", "Sci-Fi", 169)
        self.test_service.add_film(3, "Titanic", "James Cameron", "navă", "drama", 165)

        rezultat = self.test_service.cauta_dupa_director("Christopher Nolan")
        self.assertEqual(len(rezultat), 2)
        self.assertEqual(rezultat[0].get_titlu(), "Inception")
        self.assertEqual(rezultat[1].get_titlu(), "Interstellar")

        with self.assertRaises(ValueError):
            self.test_service.cauta_dupa_director("Quentin Tarantino")

    def test_update_film_service(self):
        self.test_service.add_film(self.id1, self.titlu1, self.director1, self.descriere1, self.gen1, self.durata1)

        self.test_service.update_film(self.id1, "American psycho", "Marry Harron", "film fain rau", "horror", 104)
        self.assertEqual(self.test_service.get_numar_filme(), 1)

        film_updatat = self.test_repo.find(self.id1)
        self.assertEqual(film_updatat.get_titlu(), "American psycho")
        self.assertEqual(film_updatat.get_director(), "Marry Harron")

        with self.assertRaises(ValueError):
            self.test_service.update_film(3, "America psycho", "Marry Harron", "film fain rau", "horror", 104)

        with self.assertRaises(ValueError):
            self.test_service.update_film(self.id1, "", "", "", "cool", 256)