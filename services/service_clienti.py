from domeniu.entities import Client
from sortari.sorter import GenericSorter


class ServiceClienti(Client):
    """
    Grasp Controller
    """
    def __init__(self,repo,repo_inchirieri,validator):
        self.__repo = repo
        self.__val = validator
        self.__repo_inchirieri = repo_inchirieri

    def add_client(self,c_id:int, nume:str, CNP: str, localitate: str):
        '''
        Adauga un client(creare+validare+stocare)
        :param c_id:
        :param nume:
        :param CNP:
        :return:
        '''
        c = Client(c_id,nume,CNP,localitate)
        self.__val.validate(c)
        self.__repo.add(c)

    def delete_client(self,c_id:int):
        '''
        Sterge clientul
        :param c_id:
        :return:
        '''
        inchirieri = self.__repo_inchirieri.get_all()
        for inc in inchirieri[:]:
            if inc.get_client().get_id() == c_id:
                self.__repo_inchirieri.delete(inc)
        return self.__repo.remove(c_id)
    def update_client(self,c_id:int, nume:str, CNP: str, localitate:str):
        '''
        Actualizeaza un client
        :param c_id:
        :param nume:
        :param CNP:
        :return:
        '''
        client_actualizat = Client(c_id,nume,CNP,localitate)
        self.__val.validate(client_actualizat)
        client_vechi= self.__repo.find(c_id)
        self.__repo.update(c_id,client_actualizat)
        return client_vechi

    def cauta_dupa_localitate(self,localitate):
        """
        Filtreaza clientii dupa localitate
        :param localitate:
        :return:
        """
        clienti=self.__repo.get_all()
        rezultat=[]
        for client in clienti:
            if client.get_localitate() == localitate:           #Functia are complexitate O(n), este liniara
                rezultat.append(client)
        if not rezultat:
            raise ValueError("Nu exista clienti din aceasta localitate")
        return rezultat

    def cauta_dupa_localitate_recursiv(self,localitate):
        """
        Filtreaza clientii dupa localitate recursiv
        :param localitate:
        :return:
        """
        toti_clientii = list(self.__repo.get_all())

        def _filteaza_recursiv(lista,loc):
            if len(lista) == 0:
                return []
            primul_client = lista[0]
            restul_rezultatului = _filteaza_recursiv(lista[1:],loc)
            if primul_client.get_localitate() == loc:
                return [primul_client] + restul_rezultatului
            else:
                return restul_rezultatului
        rezultat = _filteaza_recursiv(toti_clientii,localitate)
        if not rezultat:
            raise ValueError("Nu exista clienti din aceasta localitate")
        return rezultat



    def get_clienti(self):
        '''
        Returneaza lista de clienti
        :param c_id:
        :return:
        '''
        return self.__repo.get_all()
    def get_numar_clienti(self):
        '''
        Returneaza numarul de clienti
        :return:
        '''
        return self.__repo.size()

    def cauta_dupa_id_client_s(self,id_client: int) -> [Client]:
        """
        Cauta clientul dupa id_client
        :param id_client:
        :return:
        """
        return self.__repo.cauta_dupa_id_client(id_client)

    def sorteaza_clienti_nume_oras(self):
        """
        Sorteaza clientii dupa nume si localitate
        :return:
        """
        sorter = GenericSorter()
        clienti = self.__repo.get_all()
        return sorter.sort(clienti, key=lambda x: (x.get_nume(), x.get_localitate()), reverse = False, algorithm = "merge")


