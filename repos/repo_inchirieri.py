from domeniu.entities import Inchirieri
from datetime import date
class RepoInchirieriMemory:
    def __init__(self):
        self.__inchirieri = []

    def find(self,inchirieri):
        for existing_inchiriere in self.__inchirieri:
            if inchirieri == existing_inchiriere:
                return True
        return False


    def store(self,inchiriere):
        if self.find(inchiriere):
            raise ValueError("Exista deja inchirierea pentru filmul si persoana respectiva!")
        self.__inchirieri.append(inchiriere)

    def delete(self, inchiriere):
        if inchiriere in self.__inchirieri:
            self.__inchirieri.remove(inchiriere)

    def get_all(self):
        return self.__inchirieri

class RepoInchirieriFile(RepoInchirieriMemory):
    def __init__(self,filename):
        super().__init__()
        self.__filename = filename
        self.__load_from_file()

    def __load_from_file(self):
        with open(self.__filename, "r",encoding = "utf-8") as file:
            lines = file.readlines()
            for line in lines:
                parts = line.split(",")
                id_inchiriere, id_client, id_film,data_inchiriere_str, data_returnare_str = parts
                id_inchiriere = int(id_inchiriere)
                id_client = int(id_client)
                id_film = int(id_film)
                data_inchiriere_parts = data_inchiriere_str.strip().split('/')
                an_inchiriere = int(data_inchiriere_parts[0])  # YYYY
                luna_inchiriere = int(data_inchiriere_parts[1])  # MM
                zi_inchiriere = int(data_inchiriere_parts[2])  # DD
                data_inchiriere_obj = date(an_inchiriere, luna_inchiriere, zi_inchiriere)

                data_returnare_parts = data_returnare_str.strip().split('/')
                an_returnare = int(data_returnare_parts[0])
                luna_returnare = int(data_returnare_parts[1])
                zi_returnare = int(data_returnare_parts[2])

                data_returnare_obj = date(an_returnare, luna_returnare, zi_returnare)
                inchiriere = Inchirieri(id_inchiriere,id_client,id_film,data_inchiriere_obj,data_returnare_obj)
                super().store(inchiriere)

    def __save_to_file(self):
        with open(self.__filename, "w",encoding = "utf-8") as file:
            for inchiriere in super().get_all():
                inchiriere_str = str(inchiriere.get_id())+ "," + str(inchiriere.get_client()) + "," + str(inchiriere.get_film()) + "," + str(inchiriere.get_inchiriere()) + "," + str(inchiriere.get_returnare()) + "\n"
                file.write(inchiriere_str)

    def store(self,inchiriere):
        super().store(inchiriere)
        self.__save_to_file()