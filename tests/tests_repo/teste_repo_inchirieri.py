from datetime import date
from domeniu.entities import Inchirieri
from repos.repo_inchirieri import RepoInchirieriMemory
import unittest

def test_repo_store():
    repo = RepoInchirieriMemory()
    inchiriere1 = Inchirieri(1, 1, 1, date(2024, 10, 12), date(2024, 10, 14))

    repo.store(inchiriere1)
    assert repo.find(inchiriere1) is True

    try:
        repo.store(inchiriere1)
        assert False
    except ValueError:
        assert True


def test_repo_find():
    repo = RepoInchirieriMemory()
    inchiriere1 = Inchirieri(1, 2, 3, date(2024, 11, 1), date(2024, 11, 3))
    inchiriere2 = Inchirieri(2, 3, 4, date(2024, 12, 1), date(2024, 12, 5))

    repo.store(inchiriere1)

    assert repo.find(inchiriere1) is True
    assert repo.find(inchiriere2) is False


def test_repo_get_all():
    repo = RepoInchirieriMemory()
    inchiriere1 = Inchirieri(1, 1, 1, date(2024, 10, 12), date(2024, 10, 14))
    inchiriere2 = Inchirieri(2, 2, 2, date(2024, 11, 12), date(2024, 11, 15))

    repo.store(inchiriere1)
    repo.store(inchiriere2)

    all_items = repo.get_all()

    assert len(all_items) == 2
    assert inchiriere1 in all_items
    assert inchiriere2 in all_items


class TestRepoInchirieri(unittest.TestCase):

    def setUp(self):
        self.repo = RepoInchirieriMemory()
        self.inchiriere1 = Inchirieri(1, 1, 1, date(2024, 10, 12), date(2024, 10, 14))
        self.inchiriere2 = Inchirieri(2, 2, 2, date(2024, 11, 12), date(2024, 11, 15))
        self.inchiriere3 = Inchirieri(3, 3, 3, date(2024, 12, 1), date(2024, 12, 5))

    def test_repo_store(self):
        self.repo.store(self.inchiriere1)
        self.assertEqual(len(self.repo.get_all()), 1)

        with self.assertRaises(ValueError):
            self.repo.store(self.inchiriere1)

    def test_repo_find(self):
        self.repo.store(self.inchiriere1)

        self.assertTrue(self.repo.find(self.inchiriere1))
        self.assertFalse(self.repo.find(self.inchiriere2))

    def test_repo_get_all(self):
        self.repo.store(self.inchiriere1)
        self.repo.store(self.inchiriere2)

        all_items = self.repo.get_all()

        self.assertEqual(len(all_items), 2)
        self.assertIn(self.inchiriere1, all_items)
        self.assertIn(self.inchiriere2, all_items)