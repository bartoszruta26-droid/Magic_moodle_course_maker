# 1.4. Jedna definicja wspólna czy kilka dopuszczonych profili? — praktyka formująca

**Jednostka:** M1, odrębna praktyka pojęć klasyfikacji w odniesieniu do celu edukacyjnego 1.4. Materiał nieoceniany, wyłącznie papierowy. Klasy i cechy dotyczą wymyślonych opraw katalogowych, nie ludzi, cech biologicznych, hormonów, rozpoznań, chorób, fenotypów ani dokumentów klinicznych. Reguły liczbowe są arbitralnymi umowami zadania, nie kryteriami medycznymi ani progami. Nie stosujemy ich do żadnej rzeczywistej klasyfikacji. Nie budujemy algorytmu lub systemu klasyfikacji; pracujemy na małych gotowych tabelach i analizujemy, co wynika z ich jawnych definicji.

## 🎯 Umiejętności

Umiem odróżnić klasę definiowaną jednym zestawem cech koniecznych od klasy, do której prowadzą różne kombinacje cech. Wskazuję, kiedy określona cecha jest warunkiem koniecznym, ale sama nie wystarcza do członkostwa. Umiem wykazać na papierowym kontrprzykładzie, że wszyscy członkowie klasy mogą mieć po kilka cech z pewnego wykazu, podczas gdy żadna z tych cech osobno nie występuje u wszystkich. Rozróżniam dokładne zastosowanie jawnej reguły, opis wspólnego wzoru obserwowanych kart i niejednoznaczność etykiety, której definicji nie podano.

## Teoria: monotetyczna i politetyczna definicja klasy

W literaturze nauk o klasyfikacji spotyka się rozróżnienie klas monotetycznych i politetycznych. Klasyczny model monotetyczny wiąże przynależność ze wspólnym zestawem warunków definiujących klasę. W modelach politetycznych różne obiekty mogą należeć do tej samej klasy dzięki odmiennym kombinacjom cech, bez konieczności posiadania jednej cechy wspólnej wszystkim członkom. Wykład van Rijsbergena i materiały UC Berkeley wskazują tę różnicę w kontekście problemów porządkowania informacji. W naszym ćwiczeniu nie modelujemy naturalnych kategorii ani nie odkrywamy reguł z danych; celowo definiujemy klasy papierowych opraw.

Przyjmijmy alfabet trzech symboli opisowych: A oznacza obecność rysunku koła, B obecność rysunku kwadratu, C obecność rysunku trójkąta. W tabeli 1 oznacza jawny wpis obecności, 0 jawny wpis nieobecności, znak zapytania brak informacji. To wyłącznie fikcyjne właściwości kart. Nie odnosimy ich do cech osób ani zjawisk biologicznych. Dwie klasy będą tutaj określone arbitralnie:

* **Klasa M:** wymaga jednoczesnej obecności A i B; pole C nie ma znaczenia dla tej konkretnej definicji.
* **Klasa P:** wymaga obecności co najmniej dwóch spośród A, B i C; akceptuje kombinacje AB, AC, BC oraz ABC.

M jest przykładem ustalonego zestawu wspólnych cech koniecznych: każda karta dopuszczona do M musi mieć A oraz B, a sama obecność jednej z nich nie wystarcza. P dopuszcza odmienne kombinacje; nie wymaga jednej konkretnej cechy od wszystkich członków. Reguła P jest tylko jednym prostym przykładem formalizacji politetycznej, nie ogólną definicją każdego politetycznego ujęcia. Nie utożsamiamy jej również z nieostrością: w kompletnej, dwuwartościowej tabeli członkostwo P jest ustalone jednoznacznie. 

Przy M wiadomo, jakie cechy mają wszyscy członkowie w zakresie definicji. Przy P fakt, że karta należy do klasy, nie pozwala stwierdzić, która z trzech właściwości w niej występuje. Informacja o członkostwie jest zatem uboższa niż pełny profil. Można zachować pełny profil bez orzekania dodatkowej klasy, albo odwrotnie: wyświetlić samą etykietę i utracić informację o kombinacji cech. Utrata szczegółu i dowolność to różne rzeczy. 

Inne klasyfikacje mogą używać cech tylko jako wskazówek, prototypów lub podobieństw. Nie analizujemy rankingów i relacji podobieństwa par, lecz dokładne definicje klas. P nie jest grupą stworzoną przez łańcuch przybliżonej zgodności; każda karta osobno musi spełnić tę samą jawną regułę liczby cech. Każdy warunek należy interpretować względem jego określonego alfabetu. Gdy zmieniamy wykaz symboli, definicję konkretnych klas lub sposób zapisu, wynik członkostwa może się zmienić bez zmiany samego obiektu. Nie jest to dowód, że dotychczasowe klasyfikacje były z natury wadliwe.

```mermaid
flowchart TD
 A["📄 Profil A, B, C"] --> B["Reguła M: wspólne A i B"]
 A --> C["Reguła P: dowolne dwie lub trzy cechy"]
 B --> D["Jedna lub wiele dopuszczonych kart"]
 C --> E["Różne kombinacje cech"]
 D --> F["📝 Raport zakresu definicji"]
 E --> F
 F --> G["Klasa nie zastępuje pełnego profilu"]
```

Alternatywa tekstowa: odczytaj trzy pola karty, sprawdź jawne M i P, zapisz odrębnie członkostwo i pełny profil. M wymaga A i B, natomiast P dopuszcza różne pary oraz trójkę. Żadna etykieta nie zastępuje trzech pól źródłowych.

![Cztery kroki: profil, wspólne cechy M, odmienne kombinacje P, ograniczenie etykiety](1_4_praktyka_dwie_definicje_klasy.svg)

[Mapa H5P](../h5p/1_4_praktyka_dwie_definicje_klasy.h5p) przedstawia cztery fazy na autorskiej infografice. Tekstowy odpowiednik znajduje się w przykładzie, zadaniach i kluczu. Pakiet sprawdzono statycznie, bez importu do Moodle.

## Rozwiązany przykład

| ID | A | B | C |
|---|---:|---:|---:|
| K | 1 | 1 | 0 |
| L | 1 | 0 | 1 |
| M1 | 0 | 1 | 1 |
| N | 1 | 1 | 1 |
| O | 1 | 0 | 0 |

Według definicji M członkami są K i N, ponieważ obie mają A i B. Pole C jest różne, lecz nie należy do warunku M. Według definicji P członkami są K, L, M1 i N, gdyż każda ma przynajmniej dwie cechy. Wśród tych czterech kart A nie występuje w M1, B nie występuje w L, C nie występuje w K. Zatem żadna z pojedynczych cech nie jest konieczna w regule P. Nie oznacza to, że każda cecha jest pozbawiona znaczenia: obecność jednej tylko nie wystarcza, o czym świadczy O. 

Karta K należy do M i do P. Nie oznacza to, że etykiety są równoważne dla wszystkich kart. L jest członkiem P, lecz nie M. Członkostwo M wystarcza w tym modelu do członkostwa P, ale wniosek odwrotny jest błędny. Zachowujemy każdą kartę z trzema pierwotnymi polami, ponieważ informacja o klasie P nie pozwala rozpoznać, którą kombinację ma dany obiekt. 

## 🧩 Sześć stacji papierowych

Przygotuj sześć oddzielnych kartek. Na każdej wpisz nazwę i pełną definicję klasy, następnie profil obiektu i wniosek o członkostwie. Podaj kontrprzykład, jeśli ktoś próbuje przypisać konkretne pole na podstawie samej etykiety. Nie klasyfikuj rzeczywistych przedmiotów, osób lub cech biologicznych: analizuj wyłącznie tabelaryczne fikcje. 

### 1. Dwie definicje na tej samej tabeli

| ID | A | B | C |
|---|---:|---:|---:|
| P1 | 0 | 0 | 0 |
| P2 | 0 | 1 | 0 |
| P3 | 1 | 1 | 0 |
| P4 | 1 | 0 | 1 |
| P5 | 0 | 1 | 1 |
| P6 | 1 | 1 | 1 |
| P7 | 1 | 0 | 0 |

Utwórz dwa oddzielne wykazy członkostwa M oraz P według powyższych definicji. Wskaż wszystkie karty należące do P, lecz nie M. Znajdź dla każdej cechy z osobna kontrprzykład tezy, że jest konieczna dla P. Wskaż ponadto kartę, która zawiera B, lecz nie należy do żadnej z klas. Zapisz relację między klasami wynikającą z definicji, nie tylko z tej tabeli. Czy każda karta jest członkiem którejś z klas? Czy któraś może należeć do obu? Czy sama liczba trzech cech jest konieczna do P?

### 2. Wspólna cecha w wycinku, inne członkostwo po rozszerzeniu

Pierwszy katalog T1 zawiera trzy karty: R1 z profilem AB, R2 z ABC i R3 z AC. Nie zapisano żadnych innych kart. W drugim katalogu T2 dodano kartę R4 o profilu BC. W trzecim T3 dodano kartę R5 o profilu A. Profile wcześniejszych kart nie zostały zmienione. Reguła P jest identyczna we wszystkich trzech wydaniach.

Odczytaj klasę P w każdym katalogu. Zapisz, które pojedyncze cechy faktycznie są wspólne wszystkim członkom w pierwszym wydaniu, a które w drugim. Czy usunięcie obserwowanej wspólności cechy A wymagało zmiany definicji P? Czy dodanie R5 do katalogu zmienia klasę P? Wyjaśnij różnicę między cechą wspólną wszystkim znanym kartom w konkretnym zbiorze a cechą konieczną według reguły. Napisz dwa zdania do katalogu historycznego i aktualnego.

### 3. Te same liczby członków, inne reguły

Nowy fikcyjny katalog ma osiem kart reprezentujących wszystkie możliwe kompletne profile A, B, C, każdy dokładnie raz. Zdefiniowano dwie klasy: X wymaga A, natomiast Y wymaga co najmniej dwóch spośród trzech cech. Nie zakłada się żadnej reguły uzupełniającej. 

Wypisz wszystkie profile X i Y. Ustal liczności obu klas, ich część wspólną i profile należące wyłącznie do X oraz wyłącznie do Y. Czy równa liczność oznacza tożsamość zbioru albo równoważność definicji? Podaj jeden kontrprzykład w każdym kierunku. Wskaż wspólną cechę klasy X i wykaż brak jednej cechy koniecznej dla Y. Zapisz ograniczenie dla opisu zawierającego wyłącznie liczność członków. W modelu istnieje jedna karta bez żadnej cechy – ustal, czy należy do którejś klasy.

### 4. Brak pola i członkostwo warunkowe

| ID | A | B | C |
|---|---:|---:|---:|
| S1 | 1 | 1 | ? |
| S2 | 1 | ? | 0 |
| S3 | 0 | ? | 1 |
| S4 | 0 | 0 | ? |
| S5 | ? | 1 | 1 |

Dla każdej karty i obu reguł M oraz P określ stan: „na pewno należy”, „na pewno nie należy” albo „nierozstrzygnięte”. Uwzględnij oba dopuszczalne uzupełnienia każdego nieznanego pola, lecz nie wybieraj żadnego jako prawdziwego. Rozróżnij brak informacji od jawnego braku cechy. Wskaż kartę, której członkostwo w P jest określone mimo nieznanej wartości A, a członkostwo w M wymaga poznania tego pola. Własność papierowej definicji nie ustanawia tu żadnych procedur pozyskiwania brakujących informacji.

### 5. Zmiana warunku przy niezmienionych kartach

Wydanie V1 ze stacji pierwszej stosuje P o definicji „przynajmniej dwie cechy”. Wydanie V2 zmienia wyłącznie definicję P, wymagając wszystkich trzech cech. W wydaniu V3 działają dwie niezależne klasy: P ponownie według wcześniejszej reguły z V1, a dodatkowa klasa Z wymaga obecności B i C. Karty źródłowe są identyczne we wszystkich wydaniach.

Odczytaj członkostwo P w każdym wydaniu. Wskaż, które karty utraciły członkostwo P w V2 oraz odzyskały je w V3. Podaj klasę Z w V3 i jej relację do P. Czy zmiana definicji w V2 zmienia liczbę cech na karcie P4? Czy można opisać etykietę P bez numeru wydania, skoro w dwóch wersjach przyjmuje odmienne znaczenie? Zapisz notatkę, która oddziela zmianę reguły od zmiany obiektu.

### 6. Etykieta o nieznanej definicji

Fikcyjna karta katalogu T zawiera tylko wykaz opraw oznaczonych etykietą Q: U1 AB i U2 ABC. Nie podano reguły Q. Dwa wyjaśnienia hipotetyczne to „A i B” albo „przynajmniej dwie spośród A, B i C”. Nowe papierowe karty U3 AC i U4 BC nie mają jeszcze wpisu Q. U5 zawiera profil A.

Wykaż, że oba hipotetyczne wyjaśnienia są zgodne z początkowym wykazem. Ustal hipotetyczne członkostwo U3, U4 i U5 według każdej reguły, nie przypisując faktycznej etykiety Q żadnej z tych kart. Który nowy profil rozróżnia konsekwencje obu reguł, a który nie? Następnie zapisz cztery zdania końcowe: jaka informacja jest znana, jakie reguły pozostają możliwe, który kontrprzykład je rozróżnia i dlaczego Q nie może być automatycznie interpretowane jako określona definicja bez dodatkowej podstawy. Nie wybieraj reguły według własnych preferencji.

## Źródła i materiały uzupełniające

* [C. J. van Rijsbergen, Information Retrieval, rozdział 3](https://www.dcs.glasgow.ac.uk/Keith/Chapter.3/Ch.3.html) — rozróżnienie monotetyczny/politetyczny w kontekście klasyfikacji informacji.
* [UC Berkeley — Properties and Classes](https://courses.ischool.berkeley.edu/i245/f98/Lecture21/tsld009.htm) — kontrast klas definiowanych przez wspólny zestaw oraz kombinacje właściwości. 
* [Victor Lavrenko, Clustering 1: monothetic vs. polythetic](https://www.youtube.com/watch?v=mHl5P-qlnCQ), 19.01.2014, angielski; afiliacja wykładowcy Edinburgh, Szkocja, potwierdzona na historycznej stronie uczelni.
* [Wittgenstein – Family Resemblance](https://www.youtube.com/watch?v=QwozYM3C3Bc), 2020 według metadanych, język angielski tytułu, niemieckojęzyczne odsyłacze kanału; autor, afiliacja i język nagrania niepotwierdzone. Kontekst filozoficzny, nie identyczna formalna definicja P.
* [Philosophy Explains — Reading Wittgenstein: From Socrates to Family Resemblance](https://www.youtube.com/watch?v=3VkEZ-KgMOo), 2026 według metadanych, tytuł angielski, afiliacja i język nagrania niepotwierdzone. Oglądanie opcjonalne, pojęcie podobieństwa rodzinnego nie zastępuje jawnej reguły z zadania.

Zweryfikowano publiczne tytuły i opisy, nie pełne odtwarzanie ani prawa do dalszego kopiowania. Nie używamy wykładów jako instrukcji technicznej, nie kopiujemy fragmentów i nie wykonujemy przykładów odnoszących się do ludzi. Autorska grafika i animacja są nieme; tekstowy odpowiednik jest w kluczu. 

[Klucz i samoocena](1_4_praktyka_dwie_definicje_klasy_klucz.md) • [12 pytań samosprawdzenia bez oceniania](1_4_praktyka_dwie_definicje_klasy_samosprawdzenie.gift).
