from domeniu.entities import Film


class RepoFilmeMemory:
    def __init__(self):
        self.__filme = {}

    def add(self, film: Film):
        '''
        Adauga un filme la lista de filme
        :param filme:
        :return:
        '''
        if film.get_id() in self.__filme:
            raise ValueError("Exista deja filmul cu id-ul dat")
        self.__filme[film.get_id()] = film

    def remove(self,f_id:int) -> Film:
        '''
        Sterge filmul cu id-ul dat
        :param f_id:
        :return:
        '''
        if f_id not in self.__filme:
            raise ValueError("Nu exista filmul cu id-ul dat")
        film_sters= self.__filme[f_id]
        del self.__filme[f_id]
        return film_sters

    def update(self,f_id: int,film_nou:Film) -> Film:
        '''
        Actualizeaza un film
        :param f_id:
        :param film_nou:
        :return:
        '''
        film_vechi = self.remove(f_id)
        self.add(film_nou)
        return film_vechi

    def find(self,f_id:int):
        '''
        Cauta filmul cu id-ul dat
        :param f_id:
        :return:
        '''
        if not f_id in self.__filme:
            return None
        return self.__filme[f_id]

    def size(self):
        '''
        Returneaza numarul de filme
        :return:
        '''
        return len(self.__filme)

    def get_all(self):
        '''
        Returneaza lista de filme
        :return:
        '''
        return self.__filme.values()

    def cauta_dupa_id_film(self, id_film: int) -> [Film]:
        return self.__filme.get(id_film, None)


class RepoFilmeFile(RepoFilmeMemory):
    def __init__(self, filename):
        super().__init__()
        self.__filename = filename
        self.__load_from_file()

    def __load_from_file(self):
        try:
            with open(self.__filename, "r",encoding = "utf-8") as file:
                lines = file.readlines()
                for line in lines:
                    line = line.strip()
                    if line:
                        id_film, titlu, director, descriere, gen, durata = line.split(",")
                        f = Film(int(id_film), titlu.strip(), director.strip(), descriere.strip(), gen.strip(), float(durata))
                        super().add(f)
        except IOError:
             raise IOError("Nu s-au putut citi datele din fisierul:" + self.__filename)


    def add(self, film: Film):
        super().add(film)
        self.__save_to_file()

    def remove(self, id: int):
        film_sters = super().remove(id)
        self.__save_to_file()
        return film_sters

    def update(self, f_id, film_nou):
        super().update(f_id, film_nou)
        self.__save_to_file()

    def __save_to_file(self):
        try:
            with open(self.__filename, "w",encoding = "utf-8") as file:
                filme = super().get_all()
                for film in filme:
                    film_str = str( film.get_id()) + "," + film.get_titlu() + "," + film.get_director() + "," + film.get_descriere() + "," + film.get_gen() + "," + str(film.get_durata())
                    film_str = film_str + "\n"
                    file.write(film_str)
        except IOError:
            raise IOError("Nu s-au putut salva datele in fisierul:" + self.__filename)


