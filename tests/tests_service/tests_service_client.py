from domeniu.validator import ValidatorClient
from repos.repo_clienti import RepoClientiMemory
from repos.repo_inchirieri import RepoInchirieriMemory
from services.service_clienti import ServiceClienti
import unittest

def test_add_client_service():
    test_repo = RepoClientiMemory()
    test_val = ValidatorClient()
    test_repo_inchirieri = RepoInchirieriMemory()
    test_service = ServiceClienti(test_repo,test_repo_inchirieri,test_val)
    test_service.add_client(1234,"Alex","1234567891011","Suceava")
    assert test_service.get_numar_clienti() == 1

    try:
        test_service.add_client(1234,"Alex","1234567891011","Suceava")

        assert False
    except ValueError:
        assert True

    try:
        test_service.add_client(2,"","1","")

        assert False
    except ValueError:
        assert True
def test_delete_client_service():
    test_repo = RepoClientiMemory()
    test_val = ValidatorClient()
    test_repo_inchirieri = RepoInchirieriMemory()
    test_service = ServiceClienti(test_repo, test_repo_inchirieri, test_val)
    test_service.add_client(1234,"Alex","1234567891011","Suceava")
    assert test_service.get_numar_clienti() == 1
    test_service.add_client(1235,"Rares","1234567891012","Botosani")
    test_service.delete_client(1235)
    assert test_service.get_numar_clienti() == 1
    try:
        test_repo.remove(3)
        assert False
    except ValueError:
        assert True

def test_cauta_dupa_localitate():
    test_repo = RepoClientiMemory()
    test_val = ValidatorClient()
    test_repo_inchirieri = RepoInchirieriMemory()
    test_service = ServiceClienti(test_repo, test_repo_inchirieri, test_val)
    test_service.add_client(1,"Alex","1234567891011","Suceava")
    test_service.add_client(2,"Razvan","1234567891012","Suceava")
    test_service.add_client(3,"Marcel","1234567891013","Botosani")
    rezultat = test_service.cauta_dupa_localitate("Suceava")
    assert len(rezultat) == 2
    assert rezultat[0].get_nume() == "Alex"
    assert rezultat[1].get_nume() == "Razvan"

    try:
        test_service.cauta_dupa_localitate("Bucuresti")
        assert False
    except ValueError:
        assert True

def test_update_client_service():
    test_repo = RepoClientiMemory()
    test_val = ValidatorClient()
    test_repo_inchirieri = RepoInchirieriMemory()
    test_service = ServiceClienti(test_repo, test_repo_inchirieri, test_val)
    test_service.add_client(1234,"Alex","1234567891011","Suceava")
    assert test_service.get_numar_clienti() == 1
    test_service.update_client(1234,"Gigel","1234567891012","Botosani")
    assert test_service.get_numar_clienti() == 1
    try:
        test_service.update_client(3,"Alex","1234567891013","Bucuresti")
        assert False
    except ValueError:
        assert True


class TestServiceClienti(unittest.TestCase):

    def setUp(self):
        self.test_repo = RepoClientiMemory()
        self.test_val = ValidatorClient()
        self.test_repo_inchirieri = RepoInchirieriMemory()
        self.test_service = ServiceClienti(self.test_repo, self.test_repo_inchirieri, self.test_val)

        self.id_alex = 1234
        self.id_rares = 1235
        self.nume_alex = "Alex"
        self.cnp_alex = "1234567891011"
        self.localitate_suceava = "Suceava"

    def test_add_client_service(self):
        self.test_service.add_client(self.id_alex, self.nume_alex, self.cnp_alex, self.localitate_suceava)
        self.assertEqual(self.test_service.get_numar_clienti(), 1)

        with self.assertRaises(ValueError):
            self.test_service.add_client(self.id_alex, self.nume_alex, self.cnp_alex, self.localitate_suceava)

        with self.assertRaises(ValueError):
            self.test_service.add_client(2, "", "1", "")

    def test_delete_client_service(self):
        self.test_service.add_client(self.id_alex, self.nume_alex, self.cnp_alex, self.localitate_suceava)
        self.test_service.add_client(self.id_rares, "Rares", "1234567891012", "Botosani")

        self.test_service.delete_client(self.id_rares)
        self.assertEqual(self.test_service.get_numar_clienti(), 1)

        with self.assertRaises(ValueError):
            self.test_repo.remove(3)

    def test_cauta_dupa_localitate(self):
        self.test_service.add_client(1, "Alex", "1234567891011", "Suceava")
        self.test_service.add_client(2, "Razvan", "1234567891012", "Suceava")
        self.test_service.add_client(3, "Marcel", "1234567891013", "Botosani")

        rezultat = self.test_service.cauta_dupa_localitate("Suceava")

        self.assertEqual(len(rezultat), 2)
        self.assertEqual(rezultat[0].get_nume(), "Alex")
        self.assertEqual(rezultat[1].get_nume(), "Razvan")

        with self.assertRaises(ValueError):
            self.test_service.cauta_dupa_localitate("Bucuresti")


    def test_update_client_service(self):
        self.test_service.add_client(self.id_alex, self.nume_alex, self.cnp_alex, self.localitate_suceava)

        id_nou = "1234567891012"
        localitate_noua = "Botosani"

        self.test_service.update_client(self.id_alex, "Gigel", id_nou, localitate_noua)
        self.assertEqual(self.test_service.get_numar_clienti(), 1)

        client_updatat = self.test_repo.find(self.id_alex)
        self.assertEqual(client_updatat.get_nume(), "Gigel")
        self.assertEqual(client_updatat.get_CNP(), id_nou)
        self.assertEqual(client_updatat.get_localitate(), localitate_noua)

        with self.assertRaises(ValueError):
            self.test_service.update_client(3, "Alex", "1234567891013", "Bucuresti")