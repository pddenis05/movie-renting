from  domeniu.entities import Client
from repos.repo_clienti import RepoClientiMemory, ClientFileRepository
import unittest

def test_add_repo_client():
    test_repo = RepoClientiMemory()
    c = Client(1234,"Rares",1234567891011,"Suceava")
    test_repo.add(c)
    assert test_repo.size()==1
    try:
        test_repo.add(c)
        assert False
    except ValueError:
        assert True

    c2 = Client(1235,"Alex",1234567891012,"Botosani")
    test_repo.add(c2)
    assert test_repo.size()==2

def test_find_repo_client():
    test_repo = RepoClientiMemory()
    c = Client(1234,"Rares",1234567891011,"Suceava")
    test_repo.add(c)
    assert test_repo.size()==1
    c2 = Client(1235,"Alex",1234567891012,"Botosani")
    test_repo.add(c2)
    assert test_repo.size()==2

    assert test_repo.find(1234) is c
    assert test_repo.find(1235) is c2
    assert test_repo.find(1000) is None

def test_delete_repo_client():
    test_repo = RepoClientiMemory()
    c = Client(1234,"Rares",1234567891011,"Suceava")
    test_repo.add(c)
    assert test_repo.size()==1
    c2 = Client(1235,"Alex",1234567891012,"Botosani")
    test_repo.add(c2)
    assert test_repo.size()==2

    client_sters = test_repo.remove(1235)
    assert test_repo.size()==1
    assert client_sters.get_nume()== "Alex"
    assert client_sters.get_localitate()=="Botosani"

    try:
        test_repo.remove(1000)
        assert False
    except ValueError:
        assert True

def test_update_repo_client():
    test_repo = RepoClientiMemory()
    c = Client(1234,"Rares",1234567891011,"Suceava")
    test_repo.add(c)
    assert test_repo.size()==1
    c2 = Client(1234,"Alex",1234567891012,"Botosani")

    client_vechi = test_repo.update(1234,c2)
    assert test_repo.size()==1
    assert client_vechi.get_nume()== "Rares"
    assert client_vechi.get_localitate()=="Suceava"

    client_nou = test_repo.find(1234)
    assert client_nou.get_nume()== "Alex"
    assert client_nou.get_localitate()=="Botosani"
    try:
        test_repo.update(1000,c)
        assert False
    except ValueError:
        assert True


class TestRepoClienti(unittest.TestCase):

    def setUp(self):
        self.repo = RepoClientiMemory()
        self.client_rares = Client(1234, "Rares", "1234567891011", "Suceava")
        self.client_alex = Client(1235, "Alex", "1234567891012", "Botosani")

    def test_add_repo_client(self):
        self.repo.add(self.client_rares)
        self.assertEqual(self.repo.size(), 1)

        with self.assertRaises(ValueError):
            self.repo.add(self.client_rares)

        self.repo.add(self.client_alex)
        self.assertEqual(self.repo.size(), 2)

    def test_find_repo_client(self):
        self.repo.add(self.client_rares)
        self.repo.add(self.client_alex)

        self.assertIs(self.repo.find(1234), self.client_rares)
        self.assertIs(self.repo.find(1235), self.client_alex)

        self.assertIsNone(self.repo.find(1000))

    def test_delete_repo_client(self):
        self.repo.add(self.client_rares)
        self.repo.add(self.client_alex)

        client_sters = self.repo.remove(1235)
        self.assertEqual(self.repo.size(), 1)
        self.assertEqual(client_sters.get_nume(), "Alex")
        self.assertEqual(client_sters.get_localitate(), "Botosani")

        with self.assertRaises(ValueError):
            self.repo.remove(1000)

    def test_update_repo_client(self):
        self.repo.add(self.client_rares)

        client_nou = Client(1234, "Alex", "1234567891012", "Botosani")

        client_vechi = self.repo.update(1234, client_nou)

        self.assertEqual(self.repo.size(), 1)
        self.assertEqual(client_vechi.get_nume(), "Rares")
        self.assertEqual(client_vechi.get_localitate(), "Suceava")

        client_gasit = self.repo.find(1234)
        self.assertEqual(client_gasit.get_nume(), "Alex")
        self.assertEqual(client_gasit.get_localitate(), "Botosani")

        client_fals = Client(1000, "X", 1, "Y")
        with self.assertRaises(ValueError):
            self.repo.update(1000, client_fals)


class TestClientFileRepository(unittest.TestCase):
    TEST_FILENAME = "test_repo_clienti.txt"

    def setUp(self):
        # ATENȚIE: Fără 'os.remove', fișierul de test s-ar putea să rămână între rulări!
        # Ar trebui să inițializați fișierul de test ca fiind gol,
        # dar în lipsa modulului 'os', nu putem șterge fișierul anterior.
        try:
            # Folosim un bloc try/except pentru a ne asigura că fișierul este gol
            # Acest lucru este o alternativă incompletă la os.remove
            with open(self.TEST_FILENAME, "w", encoding="utf-8") as f:
                f.write("")
        except FileNotFoundError:
            pass

            # Asigură-te că ClientFileRepository este importat!
        self.repo = ClientFileRepository(self.TEST_FILENAME)

        self.client_A = Client(10, "Popescu Ioana", "123A", "Cluj")
        self.client_B = Client(20, "Ionescu Vasile", "456B", "Bucuresti")
        self.client_C = Client(30, "Mihai Andrei", "789C", "Sibiu")

    def tearDown(self):
        # Aici ar trebui să fie 'os.remove(self.TEST_FILENAME)'
        pass

    def test_initial_state_and_size(self):
        self.assertEqual(self.repo.size(), 0)
        self.assertEqual(len(self.repo.get_all()), 0)

    def test_save_and_load(self):
        self.repo.add(self.client_A)
        self.repo.add(self.client_B)

        # Nu putem verifica conținutul fișierului fără 'os'
        # Doar verificăm că a fost salvat și reîncărcat corect din perspectiva repo
        new_repo = ClientFileRepository(self.TEST_FILENAME)
        loaded_clients = new_repo.get_all()

        self.assertEqual(len(loaded_clients), 2)
        self.assertEqual(loaded_clients[0].get_id(), 10)
        self.assertEqual(loaded_clients[1].get_nume(), "Ionescu Vasile")

    def test_add_client(self):
        self.repo.add(self.client_A)
        self.assertEqual(self.repo.size(), 1)

        with self.assertRaisesRegex(ValueError, "Exista deja persoana cu ID = 10"):
            self.repo.add(self.client_A)

    def test_find_client(self):
        self.repo.add(self.client_A)
        self.repo.add(self.client_B)

        found = self.repo.find(20)
        self.assertIsNotNone(found)
        self.assertEqual(found.get_localitate(), "Bucuresti")

        self.assertIsNone(self.repo.find(999))

    def test_update_client(self):
        self.repo.add(self.client_A)

        client_updated = Client(10, "Popescu Maria", "123A_NOU", "Timisoara")
        self.repo.update(client_updated)

        found = self.repo.find(10)
        self.assertEqual(found.get_nume(), "Popescu Maria")
        self.assertEqual(found.get_localitate(), "Timisoara")

        client_nonexistent = Client(99, "X", "Y", "Z")
        with self.assertRaisesRegex(ValueError, "Nu exista persoana cu ID = 99 pentru a fi actualizata."):
            self.repo.update(client_nonexistent)

    def test_remove_client(self):
        self.repo.add(self.client_A)
        self.repo.add(self.client_B)
        self.assertEqual(self.repo.size(), 2)

        self.repo.remove(10)
        self.assertEqual(self.repo.size(), 1)
        self.assertIsNone(self.repo.find(10))
        self.assertIsNotNone(self.repo.find(20))

        with self.assertRaisesRegex(ValueError, "Nu exista persoana cu ID-ul dat"):
            self.repo.remove(10)

    def test_add_multiple_clients(self):
        self.repo.add(self.client_A)
        self.repo.add(self.client_B)
        self.repo.add(self.client_C)
        self.assertEqual(self.repo.size(), 3)
        self.assertIsNotNone(self.repo.find(30))

    def test_remove_all(self):
        self.repo.add(self.client_A)
        self.repo.add(self.client_B)
        self.repo.remove(10)
        self.repo.remove(20)
        self.assertEqual(self.repo.size(), 0)

