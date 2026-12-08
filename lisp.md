# LISP jezici

### Uvod
Lisp je programski jezik čiji je razvoj počeo 1958. godine na Massachusetts Institute of Technology (MIT) gdje je glavni dizajner jezika bio John McCarthy. Iz izvornog Lispa u međuvremenu su se razvili brojni "dijalekti", poput Clojurea, Schemea i Racketa. Unatoč tome što je danas praktički mrtav jezik, mislim da bi bilo zanimljivo vidjeti jednu ideju koja je mogla zaživjeti u mainstreamu, ali iz nekih razloga nije. Programeri koji se susretnu i malo bolje upoznaju s Lispom opisuju ga kao izrazito moćnim, ali i začuđujuće jednostavnim programskim jezikom te se njegova, vrlo mala ali postojeća, skupina obožavatelja često naziva kultom.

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

(defparameter *rezulat* 0) ; konvencija je da pišemo *ime-varijable*
(setf *rezultat* 42) ; možemo mjenjati vrijednost bilo gdje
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
('if (= 2 2) (print "Istina"))  ; vraća listu (if (= 2 2) (print "Istina))
```
Ako u listi želimo da nam se nešto evaluira, a nešto ne, tada se na prvo mjesto stavlja `list`, zatim ispred elemenata za koje ne želimo da se evaluiraju stavlja se `'`.
```lisp
(let ((x 2))    ; let je funkcija za stvaranje lokalne varijable i pridruživanje vrijednosti, sada je x = 2
(list '+ x x))  ; cijeli izraz vraća listu (+ 2 2)
```

### Uvjeti i petlje
Grananje je isto kao i u skoro svim popularnim jezicima, osim toga što se koristi `when` kada želimo zadržati samo istinitnu granu.
```lisp
(if (> 10 5)
    "Veće je"   ; istinitna grana
    "Manje je") ; neistinitna grana

(when (> *rezultat* 10)
    (print "Prevelik si, ideš na nulu")
    (setf *rezulat* 0))
```
Petlja `dotimes` broji od 0 do n-1.
```lisp
(dotimes (i 5)
    (format t "~a " i)) ; ispisuje 0 1 2 3 4
```
Petlja `dolist` prolazi kroz elemente liste (kao `for x in lista` u Pythonu).
```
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
