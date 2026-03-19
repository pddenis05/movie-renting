class Film:
    def __init__(self,f_id: int,titlu:str,director : str,descriere: str, gen: str, durata: float):
        self.__id = f_id
        self.__titlu = titlu
        self.__descriere = descriere
        self.__gen = gen
        self.__durata = durata
        self.__director = director

    def get_id(self):
        return self.__id

    def get_titlu(self):
        return self.__titlu

    def get_descriere(self):
        return self.__descriere

    def get_gen(self):
        return self.__gen.lower()

    def get_durata(self):
        return self.__durata

    def set_titlu(self, titlu_nou):
        self.__titlu = titlu_nou
    def set_descriere(self, descriere_noua):
        self.__descriere = descriere_noua
    def set_gen(self, gen_nou):
        self.__gen = gen_nou
    def set_durata(self, durata_noua):
        self.__durata = durata_noua
    def set_director(self, director_nou):
        self.__director = director_nou
    def get_director(self):
        return self.__director

    def __str__(self):
        return f"Film #{self.__id} (titlu: {self.__titlu};director:{self.__director}; descriere:{self.__descriere}; gen:{self.__gen}; durata:{self.__durata})"
class Client:
    def __init__(self,c_id: int, nume: str, CNP: str,localitate: str):
        self.__id = c_id
        self.__nume = nume
        self.__CNP = CNP
        self.__localitate = localitate
    def get_id(self):
        return self.__id
    def get_nume(self):
        return self.__nume
    def get_CNP(self):
        return self.__CNP
    def get_localitate(self):
        return self.__localitate
    def set_id(self, c_id):
        self.__id = c_id
    def set_nume(self, nume):
        self.__nume = nume
    def set_CNP(self, CNP):
        self.__CNP = CNP
    def set_localitate(self, localitate):
        self.__localitate = localitate

    def __str__(self):
        return f"Client #{self.__id} (nume: {self.__nume}; CNP:{self.__CNP}; Localitate:{self.__localitate})"


class Inchirieri:
    def __init__(self,id_inchirere,client,film,inchiriere, returnare):
        self.__id= id_inchirere
        self.__client = client
        self.__film = film
        self.__inchiriere = inchiriere
        self.__returnare = returnare
    def get_id(self):
        return self.__id

    def get_client(self):
        return self.__client

    def get_film(self):
        return self.__film

    def get_inchiriere(self):
        return self.__inchiriere


    def get_returnare(self):
        return self.__returnare

    def __eq__(self,other):
        return self.__client == other.__client and self.__film == other.__film

    def __str__(self):
        return f"Filmul {self.__film} a fost inchiriat de {self.__client} in data de {self.__inchiriere} pana la {self.__returnare}"