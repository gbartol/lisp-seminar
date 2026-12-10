# LISP jezici

## Uvod
Lisp je programski jezik čiji je razvoj počeo 1958. godine na Massachusetts Institute of Technology (MIT) gdje je glavni dizajner jezika bio John McCarthy. Iz izvornog Lispa u međuvremenu su se razvili brojni "dijalekti", poput Clojurea, Schemea i Racketa. Programeri koji se susretnu i malo bolje upoznaju s Lispom opisuju ga kao izrazito moćan, ali i začuđujuće jednostavan programski jezik te se njegova, vrlo mala ali postojeća, skupina obožavatelja često naziva kultom.

Iz izvornog Lispa kasnije se razvila cijela obitelj programskih jezika koji dijele sličnu filozofiju i sintaksu. Najpoznatiji su:
1. **Common Lisp**: najpoznatiji "tradicionalni" Lisp dijalekt. U ovom seminaru svi su primjeri pisani u Common Lispu.
2. **Clojure**: najkorišteniji Lisp dijalekt u industriji. Izvršava se na Java virtualnoj mašini, pa su u njemu dostupne sve Java biblioteke.
3. **Emacs Lisp**: koristi se gotovo isključivo za pisanje dodataka i konfiguriranje tekstualnog uređivača Emacs.

Iako većina Lisp dijalekata danas ima malu nišnu publiku, kroz moderni dijalekt Clojure i ideje koji su preuzeli *mainstream* jezici, Lisp je i dalje itekako živ.

## Glavne ideje i sintaksa
### S-izrazi i notacija
Glavni dio Lispa je takozvani s-izraz. On može biti atom (primjerice `2`, `a` ili `"tekst"`) ili struktura sastavljena od drugih s-izraza (na primjer `(2 (1 3))`). U Lispu pozivi funkcija zapisuju se prefiksno. Na primjer, zbrajanje dva broja `x` i `y` u C-u bismo pisali `x + y`, a u Lispu `(+ x y)`, a boolean izraz `4 == (2 + 2)` kao `(= 4 (+ 2 2))`.
```lisp
(+ 2 2)         ; vraća 4
(= 4 (+ 2 2))   ; vraća T
```

### Definiranje varijabli i funkcija
Ima više načina za definiranje varijabli u Lispu, ali najčešće se koriste `let` za lokalne varijable (mogu se koristiti samo unutar trenutnog scopea) i `defparameter` za globalne varijable. 
```lisp
(let ((x 5)
      (y 10))
      (+ x y)) ; tu ih možemo koristiti, vraća 15

(defparameter *rezultat* 0) ; konvencija je da pišemo *ime-varijable*
(setf *rezultat* 42) ; možemo mijenjati vrijednost bilo gdje
```
Funkcije se definiraju pomoću `defun`. Zadnji izraz u funkciji se automatski vraća kao rezultat (nema ključne riječi `return`).
```lisp
(defun zbroji-i-pomnozi (a b &optional (faktor 1))
    "Vraća zbroj a i b pomnožen s faktorom"
    (* (+ a b) faktor))

(zbroji-i-pomnozi 2 3) ; => 5
(zbroji-i-pomnozi 2 3 10) ; => 50
```

### Poseban operator quote
Ponekad ne želimo da se s-izraz koji smo napisali evaluira. Primjerice, želimo raditi nešto s listom `(+ 2 2)`. Ako tu listu napišemo tako, Lisp će pokušati pozvati funkciju `+` nad elementima `2, 2` i vratiti će `4`. Ako dodamo oznaku `'` ispred liste (`'(+ 2 2)`), Lisp je neće pokušati evaluirati već će nam vratiti listu `(+ 2 2)`. Isto to možemo raditi i sa atomima. Recimo, ne želimo da nam se `if` evaluira u poziv funkcije. Tada ga zapišemo kao `'if` i Lisp ga neće evaluirati već će ga shvatiti kao simbol.
```lisp
(= 4 (+ 2 2))                   ; vraća T
'(= 4 (+ 2 2))                  ; vraća listu (= 4 (+ 2 2))
(first '(= 4 (+ 2 2)))          ; vraća simbol = (prvi element liste (= 4 (+ 2 2)))
(if (= 2 2) (print "Istina"))   ; ispiše "Istina"
'(if (= 2 2) (print "Istina"))  ; vraća listu (if (= 2 2) (print "Istina))
```

### Uvjeti i petlje
Grananje je isto kao i u skoro svim popularnim jezicima, osim toga što se koristi `when` kada želimo zadržati samo istinitu granu.
```lisp
(if (> 10 5)
    "Veće je"   ; istinitna grana
    "Manje je") ; neistinitna grana

(when (> *rezultat* 10)
    (print "Prevelik si, ideš na nulu")
    (setf *rezultat* 0))
```
Petlja `dotimes` broji od 0 do n-1.
```lisp
(dotimes (i 5)
    (format t "~a " i)) ; ispisuje 0 1 2 3 4
```
Petlja `dolist` prolazi kroz elemente liste (kao `for x in lista` u Pythonu).
```lisp
(dolist (voce '(kruska jabuka sljiva))
    (print voce))
```
Petlja `loop` je fleksibilni brojač s kojim se može raditi puno stvari.
```lisp
;; Skuplja kvadrate parnih brojeva od 1 do 10 u novu listu
(loop for i from 1 to 10
    when (evenp i)
    collect (* i i)) ; => (4 16 36 64 100)
```


## Zanimljive stvari koje se mogu raditi u Lispu

### REPL
REPL je kratica za Read-Evaluate-Print Loop. To je okruženje koje prima izraze korisnika, izvršava ih i odmah vraća rezultat. Iako danas gotovo svaki moderni jezik ima neku vrstu interaktivne konzole, REPL je izumljen u Lispu i u Common Lispu je i dalje neusporedivo moćniji nego u većini drugih jezika radi sljedećih razloga.
- U jezicima s klasičnom sintaksom (Java, C, Python), jedna linija koda često nema smisla izvan šireg konteksta - ovisi o uvlačenju, točki-zarezu ili prethodnim blokovima. U Lispu je svaka zagrada već potpuna samodostatna cjelina.
- U mnogim jezicima postoji podjela na naredbe koje samo nešto naprave (npr. `if`, `for`, `def`) i izraze koji vraćaju vrijednosti (npr. `2 + 2`). U Lispu svaka zagrada vraća rezultat nakon evaluacije.
```lisp
(+ 10 20) ; => vraća 30
(if (> x 0) "pozitivan" "negativan") ; => vraća string "pozitivan"
(defun kvadriraj (x) (* x x)) ; => vraća ime funkcije KVADRIRAJ
```

### Makroi
Makroi su vjerojatno najpoznatija i izrazito moćna značajka Lispa. Njihova uloga je slična funkcijama, ali se od njih razlikuju u više stvari.
- Funkcije se izvršavaju u vrijeme rada programa (*runtime*), a makroi prije pokretanja programa (*compile-time*)
- Kada funkcija primi argument, ona ga evaluira prije nego što ga proslijedi funkciji. Kada makro primi argument, on ga ne evaluira odmah već zalijepi "sirovu" listu ili simbol koji smo mu dali.
```lisp
(defun pokazi-argument-fn (x)
    (print x))
(pokazi-argument-fn (+ 2 3)) ; => 5

(defmacro pokazi-argument-makro (x)
    `(print ',x))
(pokazi-argument-makro (+ 2 3)) ; => (+ 2 3)
```
Drugim riječima, funkcija nam neće dati da radimo s izvornim argumentom koji smo proslijedili kao argument već će ga odmah evaluirati. Makroi nam omogućuju da s tim argumentom radimo što hoćemo - možemo tražiti njegov prvi element, tražiti vrijednost u listi (ako je lista) ili ga evaluirati. Posebno je moćna sintaksa sa simbolima za predložak koda: ako ispred liste stavimo obrnuti navodnik (``` ` ```) Lisp neće evaluirati ništa unutar te liste osim onoga ispred čega stoji zarez (`,`). Zarez i et napisani jedan pokraj drugoga (`,@`) rade isto što i zarez, samo što očekuju listu i "raspakiraju" je na način da maknu vanjske zagrade. Apostrof i zarez (`',`) ubacuje vrijednost izraza u predložak, ali ispred nje stavlja apostrof kako se taj ubačeni kod ne bi izvršio kasnije u vremenu rada programa.
- Funkcija vraća rezultat njenog izračuna, a makro vraća novi Lisp kod (s-izraz) koji zamjenjuje poziv makroa.

Pogledajmo par stvari koje se mogu riješiti pomoću makroa.
- U Common Lispu, `when` se koristi kada želimo zadržati samo istinitu granu. Ali što ako želimo naredbu kojom ćemo zadržati samo neistinitnu?
```lisp
(defmacro osim-ako (uvjet &body tijelo) ; varijabla nakon &body prima proizvoljno mnogo argumenata, ekvivalentno *args u pythonu
    `(when (not ,uvjet)
        ,@tijelo))
```
- Recimo da dohvaćamo neki podatak (npr. iz baze, liste ili rječnika), spremamo ga u varijablu i tek onda provjeravamo je li postoji. U Lispu možemo napisati makro `when-let` koji spaja ta dva koraka u jedan - dodjeljuje vrijednost varijabli te radi nešto s njom samo ako postoji, to jest ako je različita od `nil`.
```lisp
(defmacro when-let ((varijabla uvjet) &body tijelo)
    `(let ((,varijabla ,uvjet))
        (when ,varijabla
            ,@tijelo)))

(when-let (korisnik (member 'ana '(marko ana petar)))
    (format t "~a je tu!" (first korisnik)))
```

Ako želimo provjeriti što će nam makro konstruirati kada ga pozovemo, Common Lisp ima ugrađenu funkciju `macroexpand-1`.
```lisp
(macroexpand-1
    '(when-let (korisnik (member 'ana '(marko ana petar)))
        (format t "~a je tu!" (first korisnik))))

;;(LET ((KORISNIK (MEMBER 'ANA '(MARKO ANA PETAR))))
;;    (WHEN KORISNIK
;;        (FORMAT T "~a je tu!" (FIRST KORISNIK))))
```

### Anonimne funkcije (lambda)
U Lispu funkcije ne moraju imati ime. Kada nam je potrebna jednokratna funkcija koju nećemo koristiti nigdje drugdje, koristimo posebni operator `lambda` kako bismo stvorili tzv. anonimnu funkciju.
```lisp
(defun kvadriraj (x)
    (* x x)) ; klasična funkcija s imenom

(lambda (x) (* x x)) ; ekvivalentna anonimna funkcija
```
Ovakvu funkciju možemo pozvati odmah na mjestu gdje je napisana ili je proslijediti kao argument nekoj drugoj funkciji. Primjerice, funkcija `mapcar` prima neku funkciju i listu te tu funkciju primjenjuje na svaki element liste.
```lisp
(mapcar (lambda (x) (* x x)) '(1 2 3 4 5)) ; => (1 4 9 16 25)
```
Iako ovu značajku danas ima gotovo svaki moderan jezik (Python ju je dobio 1994., a C++ 2011.), McCarthy je anonimne funkcije uveo već 1958. po uzoru na lambda račun Alonza Churcha.

## Lambda račun

### Uvod i definicije

Lambda račun je formalni model izračunavanja kojeg je američki logičar Alonzo Church razvio 1930-ih. Neka abecedu čine lijeva i desna zagrada, simbol $\lambda$, točka i prebrojivo beskonačan skup varijabli $V$. Skup svih **$\lambda$-izraza** ($\lambda$-terma) $\Lambda$ definira se induktivno kao najmanji skup za koji vrijedi:

1. **Varijabla:** Svaka varijabla $x \in V$ je $\lambda$-izraz ($x \in \Lambda$).
2. **Apstrakcija:** Ako su $x \in V$ i $M \in \Lambda$, tada je $(\lambda x . M) \in \Lambda$.
3. **Aplikacija:** Ako su $M \in \Lambda$ i $N \in \Lambda$, tada je $(M\ N) \in \Lambda$.

Da bismo izračunali vrijednost nekog izraza u lambda računu, koristimo dva pravila zamjene simbola:
- **$\alpha$-konverzija**: Ime parametara nije bitno sve dok ne dolazi do kolizije imena. Funkcija $\lambda x . x$ potpuno je jednaka funkciji $\lambda y . y$.
- **$\beta$-redukcija**: Kada funkciju $\lambda x . M$ primijenimo na argument $N$, zamjenjujemo sva slobodna pojavljivanja varijable $x$ unutar tijela $M$ s argumentom $N$:

$$(\lambda x . M)\ N \ \rightarrow_\beta \ M[x := N]$$.

Na primjer, imamo lambda funkciju $\lambda x . x^2$ koja prima $x$ i kvadrira ga. Ako želimo uvrstiti broj 2 u tu funkciju, pišemo

$$(\lambda x . x^2)\ 2 \ \rightarrow_\beta \ 2^2 = 4 $$


### Uvođenje funkcionalnosti

Za ovakav jezik nam se na prvi pogled čini nemoguće da je Turing-potpun. Vidimo da nema grananja, logičkih operatora, petlji, pa čak ni brojeva. Međutim, pokazalo se da je ovaj model izračunavanja Turing-potpun (Church-Turingova teza). U nastavku ćemo uvoditi neke ključne funkcionalnosti korak po korak.

#### Currying

Prvi problem koji imamo jest da funkcije smiju primati samo jedan ulazni parametar. Međutim, dozvoljeno je da funkcija vraća neku drugu funkciju, tako da samo možemo napraviti funkciju koja prima jedan argument, vraća funkciju koja prima drugi argument i nešto vraća. Na primjer, za funkciju zbrajanja dva broja $x$ i $y$ pisali bi

$$ZBROJI := \lambda x . \lambda y . x + y$$

Taj se postupak naziva currying. Primijetimo da ako nam treba više od dva ulazna parametra, samo ponovimo isti postupak. Kada tu funkciju pozovemo s dva argumenta, npr. $ZBROJI 3 5$, izvršavaju se dvije uzastopne $\beta$-redukcije:
1. Prvi poziv uvrštava $x = 3$ i vraća novu funkciju

$$(\lambda x . \lambda y . x + y)\ 3 \ 5 \ \rightarrow_\beta \ (\lambda y . 3 + y) 5$$

2. Drugi poziv uvrštava $y = 5$ i daje konačan rezultat

$$(\lambda y . 3 + y) \ 5 \ \rightarrow_\beta \ 3 + 5 = 8$$

Radi boljeg objašnjenja, ovako bi to izgledalo u Pythonu
```python
zbroj = lambda x: lambda y: x + y
zbroj(3)(5) # => 8
```
Radi bolje čitljivosti u notaciji lambda računa, funkciju koja prima više parametara često zapisujemo kao $\lambda xy . x + y$

#### Churchovi booleani

Sljedeće želimo uvesti boolean vrijednosti `true` i `false`. Churchova ideja bila je definirati ih preko njihovog ponašanja: za što uopće koristimo booleane?
```lisp
(if (boolean) (izraz1) (izraz2))
```
Ako je boolean koji smo poslali u funkciju istinit, program će izvršit prvi izraz. Ako je neistinit, izvršit će se drugi izraz. Zato je ideja bila da $TRUE$ bude funkcija koja prima dva argumenta i vraća prvi, dok je $FALSE$ funkcija koja prima dva argumenta i vraća drugi.

$$\text{TRUE} := \lambda x y . x \newline \text{FALSE} := \lambda x y . y $$

#### Logički operatori

Primjera radi, definirat ćemo logički operator `not` i pokazati da je ispravan. Ostali logički operatori isto se mogu definirati.
Operator `not` svakako mora biti funkcija koja prima neki boolean i vraća suprotno od njega. Ovdje možemo iskoristiti ideju kojom smo definirali Churchove booleane - možemo zamisliti operator `not` kao `if` koji ako je uvjet `true` vraća `false`, a ako je uvjet `false` vraća `true`.
```lisp
(if (boolean) FALSE TRUE)

```

$$\text{NOT} := \lambda p . p \text{FALSE} \text{TRUE}$$

1. Slučaj:

$$
\begin{aligned}
\text{NOT} \text{TRUE} = \text{FALSE} \\
\text{NOT}\ \text{TRUE} = (\lambda p . p\ \text{FALSE}\ \text{TRUE})\ \text{TRUE} \\
(\lambda p . p\ \text{FALSE}\ \text{TRUE})\ \text{TRUE} \ \rightarrow_\beta \ \text{TRUE}\ \text{FALSE}\ \text{TRUE} \\
\text{TRUE}\ \text{FALSE}\ \text{TRUE} = (\lambda x y . x)\ \text{FALSE}\ \text{TRUE} \\
(\lambda x y . x)\ \text{FALSE}\ \text{TRUE} \ \rightarrow_\beta \ \text{FALSE} \\
\end{aligned}
$$

2. Slučaj:

$$
\begin{aligned}
\text{NOT}\ \text{FALSE} = \text{TRUE} \\
\text{NOT}\ \text{FALSE} = (\lambda p . p\ \text{FALSE}\ \text{TRUE})\ \text{FALSE} \\
(\lambda p . p\ \text{FALSE}\ \text{TRUE})\ \text{FALSE} \ \rightarrow_\beta \ \text{FALSE}\ \text{FALSE}\ \text{TRUE} \\
\text{FALSE}\ \text{FALSE}\ \text{TRUE} = (\lambda x y . y)\ \text{FALSE}\ \text{TRUE} \\
(\lambda x y . y)\ \text{FALSE}\ \text{TRUE} \ \rightarrow_\beta \ \text{TRUE}
\end{aligned}
$$

## Literatura
1. Majorinc, Kazimir. *Moćan koliko je god moguće: glavne ideje Lispa u McCarthyjevom periodu*
2. Seibel, Peter. *Practical Common Lisp*
3. Pitman, Kent. *Common Lisp HyperSpec*
4. Barendregt, Henk i Erik Barendsen. *Introduction to Lambda Calculus*
5. Čačić, Vedran. *Dokumentacija za vepar 2*
