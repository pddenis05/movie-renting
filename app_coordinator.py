from domeniu.validator import ValidatorFilm
from domeniu.validator import ValidatorClient
from domeniu.validator import ValidatorInchirieri
from repos.repo_clienti import RepoClientiMemory, ClientFileRepository
from repos.repo_filme import RepoFilmeMemory, RepoFilmeFile
from repos.repo_inchirieri import RepoInchirieriMemory, RepoInchirieriFile
from services.service_filme import ServiceFilme
from services.service_clienti import ServiceClienti
from services.service_inchirieri import ServiceInchirieri
from ui.console import Console
from tests.rulare_teste import rulare_teste, rulare_teste_unitest


def run_app():

    while True:
        alegere = input("Alegeți modul de stocare (1. Memorie / 2. Fisier): ")
        if alegere in ['1', '2']:
            break
        print("Alegere invalidă. Vă rugăm introduceți 1 sau 2.")

    if alegere == '1':
        print("Mod de lucru: Memorie (datele nu persista)")
        repo_filme = RepoFilmeMemory()
        repo_clienti = RepoClientiMemory()
        repo_inchirieri = RepoInchirieriMemory()

    else:  # alegere == '2'
        print("\n--- Mod de lucru: Fișier (datele persista in fisiere .txt) ---")
        # ATENTIE: Aici folosim versiunile pe fisier.
        # Numele fisierelor sunt la alegerea ta.
        repo_filme = RepoFilmeFile("C:\\Users\\Popovici Denis\\Desktop\\Faculta\\Python\\lab 7-9\\data\\filme")
        repo_clienti = ClientFileRepository("C:\\Users\\Popovici Denis\\Desktop\\Faculta\\Python\\lab 7-9\\data\\clienti")
        repo_inchirieri = RepoInchirieriFile("C:\\Users\\Popovici Denis\\Desktop\\Faculta\\Python\\lab 7-9\\data\\inchirieri")

    rulare_teste()
    rulare_teste_unitest()
    val_filme = ValidatorFilm()
    val_clienti = ValidatorClient()
    val_inchirieri = ValidatorInchirieri()

    service_filme = ServiceFilme(repo_filme, repo_inchirieri, val_filme)
    service_clienti = ServiceClienti(repo_clienti, repo_inchirieri, val_clienti)
    service_inchirieri = ServiceInchirieri(repo_filme, repo_clienti, repo_inchirieri, val_inchirieri)
    console = Console(service_filme,service_clienti,service_inchirieri)


    console.run()

run_app()