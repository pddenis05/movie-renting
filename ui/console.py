class Console:
    def __init__(self,service_filme,service_clienti,service_inchirieri):
        self.__service_filme = service_filme
        self.__service_clienti = service_clienti
        self.__service_inchirieri = service_inchirieri

    def print_menu(self):
        print("Bine ai venit pe aplicatia de filme!")
        print("Alege ce doresti sa editezi")
        print("1.Filme")
        print("2.Clienti")
        print("3.Inchirieri")
        print("E.Exit")
    def print_menu_client(self):
        print("1.Adauga client")
        print("2.Sterge client dupa ID")
        print("3.Modifica client")
        print("4.Cauta dupa localitate")
        print("P.Afiseaza toti clientii")
        print("E.Exit")
    def print_menu_film(self):
        print("1.Adauga film")
        print("2.Sterge film dupa ID")
        print("3.Modifica film")
        print("4.Cauta dupa director")
        print("5.Genereaza aleatoriu X filme")
        print("P.Afiseaza toate filmele")
        print("E.Exit")
    def print_menu_inchirieri(self):
        print("1.Adauga inchirieri")
        print("2.Top-ul filmelor")
        print("3.Clienti cu filme ordonati dupa nume")
        print("4.Clienti ordonati dupa nr filme inchiriate")
        print("5.Top 30% clienti")
        print("6.Cele mai putin inchiriate filme")
        print("7.Afiseaza clienti dupa nume si localitate")
        print("P.Afiseaza toate inchirierile")
        print("E.Exit")



    def __print_filme(lista_filme):
        if not lista_filme:
            print("Nu exista filme in lista")
        else:
            print("Lista de filme:")
            for film in lista_filme:
                print(film)
    def __print_clienti(lista_clienti):
        if not lista_clienti:
            print("Nu exista clienti in lista")
        else:
            print("Lista de clienti:")
            for client in lista_clienti:
                print(client)
    def __print_inchirieri(lista_inchireri):
        if not lista_inchireri:
            print("Nu exista inchireri in lista")
        else:
            print("Lista de inchireri:")
            for inchiriere in lista_inchireri:
                print(inchiriere)

    def __generate_ui_film(self):
        x = input("Numar de filme generat: ")
        try:
            x=int(x)
            if x<= 0:
                raise ValueError("Numarul trebuie sa fie pozitiv")
            self.__service_filme.genereaza_filme(x)
        except ValueError as e:
            print(e)
        else:
            print(f"Au fost generate {x} filme.")
    def __add_ui_film(self):
        f_id=input("ID film:")
        titlu=input("Titlu: ")
        director=input("Director: ")
        descriere=input("Descriere: ")
        gen=input("Gen(thriller,action,sci-fi,comedy,drama,romance,horror: ")
        durata=input("Durata: ")

        try:
            f_id = int(f_id)
            durata = float(durata)
            self.__service_filme.add_film(f_id,titlu,director,descriere,gen,durata)
        except ValueError as e:
            print(e)
        else:
            print("Filmul a fost adaugat cu succes")

    def __add_ui_client(self):
        c_id=input("ID client:")
        nume=input("Nume: ")
        cnp=input("CNP: ")
        localitate= input("Localitate: ")

        try:
            c_id = int(c_id)
            self.__service_clienti.add_client(c_id,nume,cnp,localitate)
        except ValueError as e:
            print(e)
        else:
            print("Clientul a fost adaugat cu succes")


    def __delete_ui_client(self):
        c_id=input("ID client:")
        try:
            c_id = int(c_id)
            client_sters= self.__service_clienti.delete_client(c_id)
            print(f"{client_sters} a fost sters.")
        except ValueError as e:
            print(e)
    def __delete_ui_film(self):
        f_id=input("ID film:")
        try:
            f_id = int(f_id)
            film_sters= self.__service_filme.delete_film(f_id)
            print(f"{film_sters} a fost sters.")
        except ValueError as e:
            print(e)
    def __cauta_dupa_director_ui(self):
        director=input("Director: ")
        try:
            filme=self.__service_filme.cauta_dupa_director_recursiv(director)
            for film in filme:
                print(f"{film.get_id()} - {film.get_titlu()} - {film.get_descriere()} - {film.get_gen()} - {film.get_durata()}")
        except ValueError as e:
            print(e)
    def __cauta_dupa_localitate_ui(self):
        localitate = input("Localitate: ")
        try:
            clienti = self.__service_clienti.cauta_dupa_localitate_recursiv(localitate)
            for client in clienti:
                print(f"{client.get_id()} - {client.get_nume()} - {client.get_CNP()}")
        except ValueError as e:
            print(e)


    def __modify_ui_film(self):
        f_id=input("ID film:")
        titlu=input("Titlu: ")
        director=input("Director: ")
        descriere=input("Descriere: ")
        gen=input("Gen(thriller,action,sci-fi,comedy,drama,romance,horror: ")
        durata=input("Durata: ")
        try:
            f_id = int(f_id)
            durata = float(durata)
            film_vechi = self.__service_filme.update_film(f_id,titlu,director,descriere,gen,durata)
            print(f"{film_vechi} a fost actualizat.")
        except ValueError as e:
            print(e)


    def __modify_ui_client(self):
        c_id=input("ID client:")
        nume = input("Nume: ")
        cnp = input("CNP: ")
        localitate= input("Localitate: ")
        try:
            c_id = int(c_id)
            client_vechi = self.__service_clienti.update_client(c_id,nume,cnp,localitate)
            print(f"{client_vechi} a fost actualizat.")
        except ValueError as e:
            print(e)

    def __add_ui_inchiriere(self):
        try:
            id_inchiriere = int(input("ID Inchiriere: "))
            id_client = int(input("ID client:"))
            id_film = int(input("ID film:"))
            data_inchierere=input("Data Inchiriere(DD/MM/YYYY): ").strip()
            data_returnare= input("Data Returnare(DD/MM/YYYY): ").strip()
            self.__service_inchirieri.adauga_inchiriere(id_inchiriere,id_client,id_film,data_inchierere,data_returnare)
            print("Inchiriere adaugata cu succes!")

        except ValueError as e:
            print(e)



    def run(self):
        while True:
            Console.print_menu(self)
            option = input(">>>").strip()
            if option == "1":
                self.run_film()
            elif option == "2":
                self.run_client()
            elif option == "3":
                self.run_inchiriere()

            elif option.upper() == 'E':
                break

    def run_film(self):
        while True:
            Console.print_menu_film(self)
            option = input(">>>").strip()
            if option == "1":
                self.__add_ui_film()
            elif option == "2":
                self.__delete_ui_film()
            elif option == "3":
                self.__modify_ui_film()
            elif option == "4":
                self.__cauta_dupa_director_ui()
            elif option == "5":
                self.__generate_ui_film()
            elif option.upper() == 'P':
                Console.__print_filme(self.__service_filme.get_filme())
            elif option.upper() == 'E':
                break
    def run_client(self):
        while True:
            Console.print_menu_client(self)
            option = input(">>>").strip()
            if option == "1":
                self.__add_ui_client()
            elif option == "2":
                self.__delete_ui_client()
            elif option == "3":
                self.__modify_ui_client()
            elif option == "4":
                self.__cauta_dupa_localitate_ui()
            elif option.upper() == 'P':
                Console.__print_clienti(self.__service_clienti.get_clienti())
            elif option.upper() == 'E':
                break
    def run_inchiriere(self):
        while True:
            Console.print_menu_inchirieri(self)
            option = input(">>>").strip()
            if option == "1":
                self.__add_ui_inchiriere()
            elif option == "2":
                lista= self.__service_inchirieri.cele_mai_inchiriate_filme()
                for film, nr in lista:
                    print(f"{film} - {nr} inchirieri")
            elif option == "3":
                lista = self.__service_inchirieri.clienti_dupa_nume()
                for c in lista:
                    print(c)
            elif option == "4":
                lista = self.__service_inchirieri.clienti_dupa_nr_filme()
                for client, nr in lista:
                    print(f"{client} - {nr} inchirieri")
            elif option == "5":
                lista = self.__service_inchirieri.top_30_clienti()
                for client, nr in lista:
                    print(f"{client} - {nr} filme inchiriate")
            elif option == "6":
                rezultat = self.__service_inchirieri.filme_putin_inchiriate()
                for film, nr in rezultat:
                    print(f"Film: {film.get_titlu()}, Închirieri: {nr}")
            elif option == "7":
                lista = self.__service_clienti.sorteaza_clienti_nume_oras()
                for client in lista:
                    print(client)
            elif option.upper() == 'P':
                Console.__print_inchirieri(self.__service_inchirieri.get_all())
            elif option.upper() == 'E':
                break

