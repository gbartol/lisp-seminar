from math import prod

from vepar import *

class T(TipoviTokena):
    APOSTROF, LZAGRADA, DZAGRADA = "'()"

    class BROJ(Token):
        def vrijednost(self): return float(self.sadržaj)
        def izvrši(self): return self.vrijednost()

    class SIMBOL(Token):
        def vrijednost(self): return self.sadržaj
        def izvrši(self): return implementirane_funkcije[self.sadržaj]


@lexer
def lisp(lex):
    for znak in lex:
        if znak.isspace(): lex.zanemari()
        elif znak == ';':
            lex - '\n'
            lex.zanemari()
        elif znak in "'()":
            yield lex.literal(T)
        elif znak.isdecimal():
            lex * (lambda z: z.isdecimal() or z == ".")
            yield lex.token(T.BROJ)
        else:
            lex * (lambda z: z.isalpha() or z == "-")
            yield lex.token(T.SIMBOL)

#### BKG

# program -> izrazi
#
# izrazi  -> izraz | izraz izrazi
#
# izraz   -> BROJ | SIMBOL | APOSTROF izraz
#         | LZAGRADA DZAGRADA | LZAGRADA izrazi DZAGRADA

class P(Parser):
    def start(p):
        izrazi = [p.izraz()]
        while not p > KRAJ:
            izrazi.append(p.izraz())
        return Program(izrazi)

    def izraz(p):
        if p >= T.APOSTROF:
            return Izraz([T.APOSTROF, p.izraz()])
        elif p >= T.LZAGRADA:
            elementi = []
            while not p >= T.DZAGRADA:
                elementi.append(p.izraz())
            return Izraz(elementi)
        elif broj := p >= T.BROJ:
            return broj
        else:
            return p >> T.SIMBOL


class Program(AST):
    izrazi: list

    def izvrši(self):
        for izraz in self.izrazi:
            izraz.izvrši()

class Izraz(AST):
    izraz: list

    def vrijednost(self):
        if self.izraz and self.izraz[0] is T.APOSTROF:
            return ["quote", self.izraz[1].vrijednost()]
        return [el.vrijednost() for el in self.izraz]

    def izvrši(self):
        if not self.izraz:
            return []

        glava, *argumenti = self.izraz
        if glava is T.APOSTROF:
            return argumenti[0].vrijednost()

        funkcija = glava.izvrši()
        vrijednosti = [el.izvrši() for el in argumenti]
        return funkcija(vrijednosti)


implementirane_funkcije = {
    "+": sum,
    "-": lambda brojevi: brojevi[0] - sum(brojevi[1:]),
    "*": prod,
    "/": lambda brojevi: brojevi[0] / prod(brojevi[1:]),
    "print": lambda vrijednosti: print(*vrijednosti),
}
