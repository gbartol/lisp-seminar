# LISP jezici

### Uvod
Lisp je programski jezik čiji je razvoj počeo 1958. godine na Massachusetts Institute of Technology (MIT) gdje je glavni dizajner jezika bio John McCarthy. Iz izvornog Lispa u međuvremenu su se razvili brojni "dijalekti", poput Clojurea, Schemea i Racketa. Unatoč tome što je danas praktički mrtav jezik, mislim da bi bilo zanimljivo vidjeti jednu ideju koja je mogla zaživjeti u mainstreamu, ali iz nekih razloga nije. Programeri koji se susretnu i malo bolje upoznaju s Lispom opisuju ga kao izrazito moćnim, ali i začuđujuće jednostavnim programskim jezikom te se njegova, vrlo mala ali postojeća, skupina obožavatelja često naziva kultom.

### Glavne ideje
## S-izrazi i notacija
Glavni dio Lispa je takozvani s-izraz. On može biti atom (primjerice `2`, `a` ili `"tekst"`) ili struktura sastavljena od drugih s-izraza (na primjer `(a (b c))`). U Lispu pozivi funkcija zapisuju se prefiksno. Na primjer, zbrajanje dva broja `x` i `y` u C-u bismo pisali `x + y`, a u Lispu `(+ x y)`, a boolean izraz `4 == (2 + 2)` kao `(= 4 (+ 2 2))`.
```lisp
(+ 2 2)         ; vraća 4
(= 4 (+ 2 2))   ; vraća T
```
## Poseban operator quote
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
(let ((x 2)); let je funkcija za stvaranje lokalne varijable i pridruživanje vrijednosti, sada je x = 2
    (list '+ x x)); cijeli izraz vraća listu (+ 2 2)
```

## Makroi

