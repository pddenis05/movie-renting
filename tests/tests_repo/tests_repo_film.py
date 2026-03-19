from domeniu.entities import Film
from repos.repo_filme import RepoFilmeMemory
import unittest

def test_add_repo_film():
    test_repo = RepoFilmeMemory()
    f = Film(1234, "The green mile","Frank Darabont", "Film politist despre un prizonier special", "drama", 179)
    test_repo.add(f)
    assert test_repo.size() == 1
    try:
        test_repo.add(f)
        assert False
    except ValueError:
        assert True

    f2=Film(1235,"American Psycho","Marry Harron","Film despre un psihopat captiv intr o lume a perfectiunii", "horror",102)
    test_repo.add(f2)
    assert test_repo.size() == 2

def test_find_repo_film():
    test_repo = RepoFilmeMemory()
    f = Film(1234, "The green mile","Frank Darabont", "Film politist despre un prizonier special", "drama", 179)
    test_repo.add(f)
    assert test_repo.size() == 1
    f2 = Film(1235, "American Psycho","Marry Harron", "Film despre un psihopat captiv intr o lume a perfectiunii", "horror", 102)
    test_repo.add(f2)
    assert test_repo.size() == 2

    assert test_repo.find(1234) is f
    assert test_repo.find(1235) is f2
    assert test_repo.find(1000) is None

def test_delete_repo_film():
    test_repo = RepoFilmeMemory()
    f = Film(1234, "The green mile","Frank Darabont", "Film politist despre un prizonier special", "drama", 179)
    test_repo.add(f)
    assert test_repo.size()== 1
    f2 = Film(1235, "American Psycho","Marry Harron", "Film despre un psihopat captiv intr o lume a perfectiunii", "horror", 102)
    test_repo.add(f2)
    assert test_repo.size() == 2

    film_sters = test_repo.remove(1235)
    assert test_repo.size() == 1
    assert film_sters.get_titlu()=="American Psycho"
    assert film_sters.get_gen()== "horror"
    try:
        test_repo.remove(1000)
        assert False
    except ValueError:
        assert True
def test_update_repo_film():
    test_repo = RepoFilmeMemory()
    f = Film(1234, "The green mile","Frank Darabont", "Film politist despre un prizonier special", "drama", 179)
    test_repo.add(f)
    assert test_repo.size() == 1
    f2 = Film(1234, "American Psycho","Marry Harron", "Film despre un psihopat captiv intr o lume a perfectiunii", "horror", 102)


    film_vechi = test_repo.update(1234,f2)
    assert test_repo.size() == 1
    assert film_vechi.get_titlu() == "The green mile"
    assert film_vechi.get_gen() == "drama"

    film_nou = test_repo.find(1234)
    assert film_nou.get_titlu() == "American Psycho"
    assert film_nou.get_gen() == "horror"
    try:
        test_repo.update(1000,f)
        assert False
    except ValueError:
        assert True


class TestRepoFilme(unittest.TestCase):

    def setUp(self):
        self.repo = RepoFilmeMemory()
        self.film_green_mile = Film(1234, "The green mile", "Frank Darabont",
                                    "Film politist despre un prizonier special", "drama", 179)
        self.film_american_psycho = Film(1235, "American Psycho", "Marry Harron",
                                         "Film despre un psihopat captiv intr o lume a perfectiunii", "horror", 102)

    def test_add_repo_film(self):
        self.repo.add(self.film_green_mile)
        self.assertEqual(self.repo.size(), 1)

        with self.assertRaises(ValueError):
            self.repo.add(self.film_green_mile)

        self.repo.add(self.film_american_psycho)
        self.assertEqual(self.repo.size(), 2)

    def test_find_repo_film(self):
        self.repo.add(self.film_green_mile)
        self.repo.add(self.film_american_psycho)

        self.assertIs(self.repo.find(1234), self.film_green_mile)
        self.assertIs(self.repo.find(1235), self.film_american_psycho)

        self.assertIsNone(self.repo.find(1000))

    def test_delete_repo_film(self):
        self.repo.add(self.film_green_mile)
        self.repo.add(self.film_american_psycho)

        film_sters = self.repo.remove(1235)
        self.assertEqual(self.repo.size(), 1)
        self.assertEqual(film_sters.get_titlu(), "American Psycho")
        self.assertEqual(film_sters.get_gen(), "horror")

        with self.assertRaises(ValueError):
            self.repo.remove(1000)

    def test_update_repo_film(self):
        self.repo.add(self.film_green_mile)

        film_nou_date = Film(1234, "American Psycho", "Marry Harron",
                             "Film despre un psihopat captiv intr o lume a perfectiunii", "horror", 102)

        film_vechi = self.repo.update(1234, film_nou_date)

        self.assertEqual(self.repo.size(), 1)
        self.assertEqual(film_vechi.get_titlu(), "The green mile")
        self.assertEqual(film_vechi.get_gen(), "drama")

        film_gasit = self.repo.find(1234)
        self.assertEqual(film_gasit.get_titlu(), "American Psycho")
        self.assertEqual(film_gasit.get_gen(), "horror")

        film_fals = Film(1000, "Inexistent", "Regizor", "Descriere", "Gen", 90)
        with self.assertRaises(ValueError):
            self.repo.update(1000, film_fals)