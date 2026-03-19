from wsgiref.util import request_uri
from domeniu.entities import Client

class RepoClientiMemory:
    def __init__(self):
        self.__clienti = {}

    def add(self, client:Client):
        '''
        Adauga un client in lista de clienti
        :param client:
        :return:
        '''
        if client.get_id() in self.__clienti:
            raise ValueError('Clientul exista deja')
        self.__clienti[client.get_id()] = client

    def remove(self,c_id:int):
        '''
        Sterge clientul dupa id
        :param c_id:
        :return:
        '''
        if c_id not in self.__clienti:
            raise ValueError('Clientul nu exista')
        client_sters = self.__clienti[c_id]
        del self.__clienti[c_id]
        return client_sters
    def update(self,c_id:int,client_nou:Client) -> Client:
        '''
        Actualizeaza un client
        :param c_id:
        :param client:
        :return:
        '''
        client_vechi = self.remove(c_id)
        self.add(client_nou)
        return client_vechi
    def find(self, c_id:int):
        '''
        Cauta clientul cu id ul dat
        :param c_id:
        :return:
        '''
        if not c_id in self.__clienti:
            return None
        return self.__clienti[c_id]
    def size(self):
        '''
        Returneaza numarul de clienti
        :return:
        '''
        return len(self.__clienti)
    def get_all(self):
        '''
        Returneaza lista de clienti
        :return:
        '''
        return self.__clienti.values()

    def cauta_dupa_id_client(self,id_client:int )->[Client]:
        return self.__clienti.get(id_client,None)


class ClientFileRepository:
    def __init__(self,filename):
        self.__filename = filename

    def add(self,client):
        if self.find(client.get_id()) is not None:
            raise ValueError(f"Exista deja persoana cu ID = {client.get_id()}")

        clienti = self.__load_from_file()
        clienti.append(client)
        self.__save_to_file(clienti)

    def find(self,id):
        clienti = self.__load_from_file()
        for existing_client in clienti:
            if existing_client.get_id() == id:
                return existing_client
        return None

    def update(self,client):
        clienti = self.__load_from_file()
        id_to_update = client.get_id()
        found = False

        # Caută persoana după CNP și o actualizează în listă
        for i in range(len(clienti)):
            if clienti[i].get_id() == id_to_update:
                client[i] = client  # Actualizarea persoanei
                found = True
                break

        if not found:
            raise ValueError(f"Nu exista persoana cu CNP = {id_to_update} pentru a fi actualizata.")

        self.__save_to_file(clienti)

    def remove(self,id):
        client_to_delete = self.find(id)
        if client_to_delete is None:
            raise ValueError("Nu exista persoana cu ID-ul dat")

        clienti = self.__load_from_file()
        clienti.remove(client_to_delete)
        self.__save_to_file(clienti)


    def __load_from_file(self):
        clienti = []
        with open(self.__filename, "r",encoding = "utf-8") as file:
           while True:
            id_linie = file.readline()
            if not id_linie:
                break
            nume_linie = file.readline()
            cnp_linie = file.readline()
            localitate_linie = file.readline()
            c = Client(int(id_linie),nume_linie.strip(),cnp_linie.strip(),localitate_linie.strip())
            clienti.append(c)
        return clienti


    def __save_to_file(self,clienti):
        with open(self.__filename,"w",encoding = "utf-8") as file:
            for client in clienti:
                id_line = str(client.get_id())
                file.write(id_line)
                file.write("\n")
                nume_line = client.get_nume()
                file.write(nume_line + "\n")
                cnp_line = client.get_CNP()
                file.write(cnp_line + "\n")
                localitate_line = client.get_localitate()
                file.write(localitate_line + "\n")


    def get_all(self):
        return self.__load_from_file()
    def size(self):
        return len(self.__load_from_file())

