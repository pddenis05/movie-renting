from datetime import date

class ValidatorFilm:
    Genuri_permise = ["thriller","action","sci-fi","comedy","drama","romance","horror"]
    def validate(self,f):
        errors=[]
        if f.get_titlu() == "":
            errors.append("Titlul nu poate fi vid")
        if f.get_descriere() == "":
            errors.append("Descrierea nu poate fi vida")
        if f.get_director()== "":
            errors.append("Directorul nu poate fi vid")
        if f.get_gen() not in self.Genuri_permise:
            errors.append("Genul nu exista")
        minute= int(f.get_durata())
        secunde=(f.get_durata()-minute)*100

        if not 30<=minute<=180:
            errors.append("Minutele trebuie sa fie intre 30 si 180")
        if not 0<=secunde<=60:
            errors.append("Secunde trebuie sa fie intre 1 si 60")

        if len(errors)>0:
            raise ValueError('\n'.join(errors))
class ValidatorClient:
    def validate(self,c):
        errors=[]
        if c.get_nume() == "":
            errors.append("Numele poate fi vid")
        if c.get_CNP == "":
            errors.append("CNP-ul poate fi vid")
        if c.get_localitate == "":
            errors.append("Localitatea nu poate fi vida")

        if len(c.get_CNP()) != 13:
            errors.append("CNP invalid!")

        if len(errors)>0:
            raise ValueError('\n'.join(errors))


class ValidatorInchirieri:
    def validate(self,inchiriere):
        errors=[]

        if not isinstance(inchiriere.get_inchiriere(), date):
            errors.append("Data închirierii trebuie să fie de tip date.")
        if not isinstance(inchiriere.get_returnare(), date):
            errors.append("Data returnării trebuie să fie de tip date.")

        if inchiriere.get_returnare() < inchiriere.get_inchiriere():
            errors.append("Data returnării nu poate fi înainte de data închirierii.")

        if errors:
            raise ValueError("\n".join(errors))
