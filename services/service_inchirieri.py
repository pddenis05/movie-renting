from collections import defaultdict
from sortari.sorter import GenericSorter
from domeniu.entities import Inchirieri
from datetime import datetime
class ServiceInchirieri:
    def __init__(self,repo_filme,repo_clienti,repo_inchirieri,validator_inchirieri):
        self.__repo_filme = repo_filme
        self.__repo_clienti = repo_clienti
        self.__repo_inchirieri = repo_inchirieri
        self.__validator_inchirieri = validator_inchirieri


    def __convert_date(self,text):
        """
        Face conversia formatului data
        :param text:
        :return:
        """
        return datetime.strptime(text,"%d/%m/%Y").date()

    def adauga_inchiriere(self,id_inchiriere,id_client,id_film,data_inch_str,data_ret_str):
        """
        Adauga inchiriere
        :param id_inchiriere:
        :param id_client:
        :param id_film:
        :param data_inch_str:
        :param data_ret_str:
        :return:
        """
        client = self.__repo_clienti.find(id_client)
        if client is None:
            raise ValueError("Nu exista clientul cu ID ul dat")

        film = self.__repo_filme.find(id_film)
        if film is None:
            raise ValueError("Nu exista filmul cu ID ul dat")
        data_inch = self.__convert_date(data_inch_str)
        data_ret = self.__convert_date(data_ret_str)

        inchiriere = Inchirieri(id_inchiriere,client,film,data_inch,data_ret)
        self.__validator_inchirieri.validate(inchiriere)
        self.__repo_inchirieri.store(inchiriere)

    def get_all(self):
        """
        Obtine toate inchirierile
        :return:
        """
        return self.__repo_inchirieri.get_all()


    def cele_mai_inchiriate_filme(self):
        """
        Sorteaza filmele dupa nr de inchirieri
        :return:
        """
        counter={}
        sorter = GenericSorter()
        for inc in self.__repo_inchirieri.get_all():
            film_obj = inc.get_film()
            if isinstance(film_obj,int):
                film_obj = self.__repo_filme.find(film_obj)
            titlu = film_obj.get_titlu()
            if titlu not in counter:
                counter[titlu] = 0
            counter[titlu] += 1
        return sorter.sort(list(counter.items()), key=lambda x: x[1], reverse=True, algorithm="bingo")

    def clienti_dupa_nr_filme(self):
        """
        Sorteaza clientii dupa nr de filme
        :return:
        """
        counter = {}
        rez =[]
        sorter = GenericSorter()
        for c in self.__repo_inchirieri.get_all():
            counter[c.get_id()] = 0
        for inc in self.__repo_inchirieri.get_all():
            client_obj = inc.get_client()
            if isinstance(client_obj,int):
                cid = client_obj
            else:
                cid = client_obj.get_id()
            if cid in counter:
                counter[cid] += 1
        for cid, nr in counter.items():
            client = self.__repo_clienti.find(cid)
            rez.append((client, nr))
        return sorter.sort(rez, key=lambda x: x[1], reverse=True, algorithm="merge")

    def top_30_clienti(self):
        """
        Face topul primilor 30% din clienti
        :return:
        """
        lista = self.clienti_dupa_nr_filme()
        k= max(1,len(lista)*30//100)
        return lista[:k]

    def clienti_dupa_nume(self):
        """
        Sorteaza clientii dupa nume
        :return:
        """
        clienti = self.__repo_clienti.get_all()
        sorter = GenericSorter()
        return sorter.sort(clienti,key = lambda c: c.get_nume(), reverse = False, algorithm="merge")



    def filme_putin_inchiriate(self):
        """
        Sorteaza filmele cele mai putin inchiriate
        :return:
        """
        counter = {}
        for film in self.__repo_filme.get_all():
            counter[film.get_id()] = 0
        for inc in self.__repo_inchirieri.get_all():
            film_obj = inc.get_film()
            if isinstance(film_obj,int):
                f_id = film_obj
            else:
                f_id = film_obj.get_id()
            if f_id in counter:
                counter[f_id] += 1
        rezultat = []
        for film in self.__repo_filme.get_all():
            if counter[film.get_id()] <= 1:
                rezultat.append((film, counter[film.get_id()]))

        sorter = GenericSorter()
        return sorter.sort(rezultat, key=lambda x: x[1], reverse=False, algorithm="bingo")

