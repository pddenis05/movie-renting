from domeniu.entities import Film
import random
import string

class ServiceFilme(Film):
    """
    GRASP Controller
    """
    def __init__(self,repo,repo_inchirieri,validator):
        self.__repo = repo
        self.__val = validator
        self.__repo_inchirieri = repo_inchirieri

    def genereaza_filme(self,n):
        """
        Genereaza filme
        :param n:
        :return:
        """
        generate= 0
        while generate<n:
            id_film=random.randint(1,10000)
            titlu_random=''.join(random.choices(string.ascii_letters, k=10))
            director_random=''.join(random.choices(string.ascii_letters, k=8))
            descriere = " ".join(''.join(random.choices(string.ascii_letters, k=5)))
            gen = random.choice(self.__val.Genuri_permise)
            durata = random.randint(30,179)

            film = Film(id_film, titlu_random, director_random, descriere, gen, durata)
            try:
                self.__val.validate(film)
                self.__repo.add(film)
                generate=generate+1
            except ValueError:
                pass

    def add_film(self,f_id: int,titlu :str, director:str, descriere:str, gen: str,durata:float):
        '''
        Adauga un film (creare+validare+stocare)
        :param director:
        :param f_id: id-ul filmului care se adauga
        :param titlu: titlul filmului care se adauga
        :param descriere: descrierea filmului care se adauga
        :param gen: genul filmului adaugat
        :param durata: durata filmului adaugat
        :return:
        '''
        f = Film(f_id,titlu,director,descriere,gen,durata)
        self.__val.validate(f)
        self.__repo.add(f)

    def delete_film(self,f_id: int):
            '''

            :param self:
            :param f_id: id-ul filmului care urmeaza sa fie sters
            :return: returneaza filmul sters
            '''
            inchirieri = self.__repo_inchirieri.get_all()
            for inc in inchirieri[:]:  # copiem lista ca să nu modificăm în timp ce iterăm
                if inc.get_client().get_id() == f_id:
                    self.__repo_inchirieri.delete(inc)
            return self.__repo.remove(f_id)

    def update_film(self,f_id: int, titlu:str,director:str, descriere:str, gen:str, durata:float):
        '''
        Actualizeaza un film dat
        :param director:
        :param self:
        :param f_id:
        :param titlu:
        :param descriere:
        :param gen:
        :param durata:
        :return:
        '''
        film_actualizat = Film(f_id,titlu,director,descriere,gen,durata)
        self.__val.validate(film_actualizat)
        film_vechi = self.__repo.find(f_id)
        self.__repo.update(f_id,film_actualizat)
        return film_vechi


    def cauta_dupa_director(self,director):
        """
        Filtreaza dupa director
        :param director:
        :return:
        """
        filme=self.__repo.get_all()
        rezultat=[]
        for film in filme:
            if film.get_director() == director:
                rezultat.append(film)
        if not rezultat:
            raise ValueError("Nu exista filme cu acest director")
        return rezultat

    def cauta_dupa_director_recursiv(self,director):
        """
        Filtreaza dupa director recursiv
        :param director:
        :return:
        """
        toate_filmele = list(self.__repo.get_all())
        def _filtreaza_recursiv(lista,nume_director):
            if len(lista) == 0:
                return []
            primul_film= lista[0]
            restul_rezultatului = _filtreaza_recursiv(lista[1:],nume_director)
            if primul_film.get_director() == nume_director:
                return [primul_film] + restul_rezultatului
            else:
                return restul_rezultatului
        rezultat = _filtreaza_recursiv(toate_filmele,director)
        if not rezultat:
            raise ValueError("Nu exista filme cu acest director")
        return rezultat


    def get_filme(self):
            '''
            Returneaza lista de filme
            :param self:
            :return:
            '''
            return self.__repo.get_all()

    def get_numar_filme(self):
            """
            Returneaza numarul de filme
            :param self:
            :return:
            """
            return self.__repo.size()

    def cauta_dupa_id_film_s(self, id_film: int) -> [Film]:
        """
        Cauta dupa id-ul filmului
        :param id_film:
        :return:
        """
        return self.__repo.cauta_dupa_id_film(id_film)
