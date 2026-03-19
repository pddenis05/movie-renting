from tests.tests_repo.tests_repo_film import *
from tests.tests_domain import *
from tests.tests_service.teste_service_filme import *
from tests.tests_repo.tests_repo_client import *
from tests.tests_service.tests_service_client import *
from tests.tests_repo.teste_repo_inchirieri import *
from tests.tests_service.teste_service_inchirieri import *

from tests.tests_repo.tests_repo_film import TestRepoFilme
from tests.tests_domain import TestDomain
from tests.tests_service.teste_service_filme import TestServiceFilme
from tests.tests_repo.tests_repo_client import TestRepoClienti
from tests.tests_service.tests_service_client import TestServiceClienti
from tests.tests_repo.teste_repo_inchirieri import TestRepoInchirieri
from tests.tests_service.teste_service_inchirieri import TestServiceInchirieri



import unittest
def rulare_teste():
    test_add_repo_film()
    test_delete_repo_film()
    test_update_repo_film()
    test_find_repo_film()
    test_film()
    test_validation_film()
    test_add_film_service()
    test_delete_film_service()
    test_update_film_service()
    test_cauta_dupa_director()
    test_genereaza_filme()



    test_client()
    test_validator_client()
    test_add_repo_client()
    test_find_repo_client()
    test_delete_repo_client()
    test_update_repo_client()
    test_add_client_service()
    test_delete_client_service()
    test_update_client_service()
    test_cauta_dupa_localitate()

    test_inchiriere()
    test_validator_inchiriere()
    test_repo_store()
    test_repo_find()
    test_repo_get_all()
    test_adauga_inchiriere_ok()
    test_cele_mai_inchiriate_filme()
    test_clienti_dupa_nr_filme()
    test_top_30_clienti()
    test_clienti_dupa_nume()
    print("Testele au rulat cu succes!")

def rulare_teste_unitest():
    # 1. Inițializăm TestLoader
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()


    #Domeniu
    suite.addTests(loader.loadTestsFromTestCase(TestDomain))

    #Repo
    suite.addTests(loader.loadTestsFromTestCase(TestRepoFilme))
    suite.addTests(loader.loadTestsFromTestCase(TestRepoClienti))
    suite.addTests(loader.loadTestsFromTestCase(TestRepoInchirieri))
    suite.addTests(loader.loadTestsFromTestCase(TestRepoInchirieri))

    #Service
    suite.addTests(loader.loadTestsFromTestCase(TestServiceFilme))
    suite.addTests(loader.loadTestsFromTestCase(TestServiceClienti))
    suite.addTests(loader.loadTestsFromTestCase(TestServiceInchirieri))

    #Rulare
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    if result.wasSuccessful():
        print("\n Testele PyUnit au rulat cu succes! Aplicația este gata.")
    else:
        print("\n ATENȚIE: Au existat erori sau eșecuri în testele PyUnit.")