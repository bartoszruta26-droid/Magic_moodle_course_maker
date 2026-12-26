# 12.1 – Repertuar, ekspansja klonalna i różnicowanie: model papierowych żetonów

🧩 **Samodzielne ćwiczenie formujące, nieoceniane**, semestr I czteroletniego kursu naturopaty. Ćwiczenie dotyczy rozumienia podstaw immunologii, nie badania lub modyfikowania odporności. Nie ma materiału biologicznego, rzeczywistych danych o komórkach, osób, patogenów ani procedur laboratoryjnych. Wszystkie liczby odnoszą się do fikcyjnych papierowych zbiorów i nie mają odpowiedników w parametrach klinicznych. Nie ustalamy odporności konkretnego człowieka, wyniku badania, skuteczności szczepienia, alergii, rozpoznania ani leczenia.

## Teoria: cztery pojęcia, których nie należy utożsamiać

Repertuar odporności adaptacyjnej odnosi się do różnorodności swoistości receptorów limfocytów. Model selekcji klonalnej opisuje, że określone klony mogą uczestniczyć w odpowiedzi zależnie od właściwego rozpoznania i warunków aktywacji; po aktywacji następują zmiany liczebności oraz różnicowanie. Sam fakt rozpoznania nie wyczerpuje wielu warunków odpowiedzi, a liczba komórek nie jest samodzielną miarą funkcjonalnej ochrony. Podstawowe pojęcia można sprawdzić w [OpenStax Anatomy and Physiology 2e, §21.3 i §21.4](https://openstax.org/books/anatomy-and-physiology-2e/pages/21-3-the-adaptive-immune-response-t-lymphocytes-and-their-functional-types) oraz [Immunobiology, Summary to chapter 1](https://www.ncbi.nlm.nih.gov/books/NBK27164/). W podręczniku wyjaśniono również różnicowanie komórek efektorowych i pamięci. Nasz uproszczony model abstrahuje od rzeczywistej fizjologii, warunków aktywacji, regulacji, dynamiki populacji i różnic między rodzajami limfocytów.

Przyjmijmy papierowe identyfikatory typu A, B i C. Każdy typ może mieć dowolną liczbę egzemplarzy oznaczonych literą, ale jest wyłącznie modelem typu klonalnego, nie rzeczywistym receptorem. Liczba typów obecnych w zbiorze to różnorodność rozumiana tutaj jako liczba reprezentowanych typów, nie pełna miara różnorodności immunologicznej. Liczba żetonów stanowi liczebność modelu, a ich udział odnosi liczbę egzemplarzy typu do ogółu kart w tej samej wersji zbioru. Zmiana liczby egzemplarzy typu nie musi oznaczać zmiany liczby typów. Różnicowanie przedstawimy za pomocą dodatkowych etykiet E i M, przypisywanych wyłącznie fikcyjnym kartom. Litery nie są biomarkerami ani instrukcją uzyskiwania komórek.

| Właściwość | Pytanie | Jednostka modelu |
|---|---|---|
| R – repertuar | ile różnych typów? | typ A/B/C |
| N – liczebność | ile żetonów łącznie? | egzemplarze papierowe |
| U – udział | jaki jest udział typu w określonym zbiorze? | ułamek N typu/N łącznie |
| E/M – etykieta różnicowania | ile egzemplarzy jednego typu ma odrębną rolę w modelu? | etykieta dokładnie jednej roli |

To cztery właściwości, nie cztery równoważne miary odpowiedzi. R może być identyczne przy bardzo różnych N i U, a przyrost N nie przesądza o rozkładzie etykiet E/M. Jeżeli w zadaniu kartę A oznaczono jako M, jest to ustalona fikcyjna cecha. Nie można z niej wyprowadzić informacji o rzeczywistym mechanizmie pamięci immunologicznej, jej trwaniu ani skuteczności. 

## Rozwiązany przykład

W pierwszym zbiorze Z1 mamy 2 karty A, 3 B i 1 C. W drugim Z2 liczbę kart A zwiększono modelowo do 6, B i C pozostały bez zmian. Są to dwa wymyślone zestawy papierowe, a nie symulacja biologicznych czasów czy czynności. R w obu zbiorach wynosi 3. N zmienia się z 6 do 10. Udział A rośnie z 2/6 = 1/3 do 6/10 = 3/5. Udział B maleje z 3/6 = 1/2 do 3/10, chociaż liczba kart B pozostała dokładnie 3. Udział C spada z 1/6 do 1/10. 

Jeżeli sześć kart A w Z2 podzielimy na cztery E i dwie M, nadal mamy sześć kart A. E/M opisuje rozkład ról w obrębie typu, nie tworzy dwóch dodatkowych typów A. W modelu istnieją trzy typy i dziesięć egzemplarzy, z których sześć to A. Możemy podać udział E w obrębie A jako 4/6 oraz udział kart A z etykietą E w całym zbiorze jako 4/10. Te dwa ułamki nie są zamienne. Nie podano etykiet B i C, dlatego nie znamy łącznego udziału wszystkich E ani wszystkich M w Z2.

[Autorska infografika SVG](12_1_praktyka_repertuar_ekspansja.svg) przedstawia zmianę liczebności oraz zachowanie repertuaru. 

```mermaid
flowchart LR
 R["R: A, B, C"] --> S["Z1: 2 A, 3 B, 1 C"]
 S --> N["Z2: 6 A, 3 B, 1 C"]
 N --> F["A: 4 E i 2 M"]
 N --> U["R=3, N=10, U(A)=6/10"]
```

Alternatywa: obie mapy zawierają typy A/B/C, liczba egzemplarzy A wzrosła z dwóch do sześciu, a w drugim zbiorze cztery A mają etykietę E i dwie M. Liczba typów pozostała trzy. Nie jest to opis zdarzenia biologicznego.

## 📝 Sześć stacji papierowych

Przygotuj tabelę czterech właściwości. W każdym zadaniu podaj wynik, jego mianownik (jeżeli obliczasz udział) oraz co najmniej jedno ograniczenie. Można odpowiadać tekstem; nie trzeba korzystać z kolorów ani rzeczywistych przedmiotów. 

### A. Nie tylko liczba egzemplarzy

| Zbiór | A | B | C |
|---|---:|---:|---:|
| A1 | 2 | 4 | 2 |
| A2 | 6 | 4 | 2 |
| A3 | 8 | 0 | 4 |

Oblicz R i N dla każdego wiersza, udział B i A w całym zbiorze oraz liczbowe różnice B między A1 i A2. A2 i A3 mają tę samą liczebność; czy mają tę samą liczbę typów? W A3 brak B jest tutaj jawnie zapisaną wartością 0, nie polem z brakującymi danymi. Gdyby B w A3 było zastąpione symbolem „?”, co zmieniłoby się w twoim odczycie R i N? Podaj ostrożne sformułowanie bez przypisywania nieznanej wartości. Nie stosuj wyliczonych ułamków do oceny odporności.

### B. Różne rozkłady tej samej wielkości

Dwie papierowe wersje zbioru mają 12 kart A, 3 B i 1 C. W obrębie A wersja B1 ma osiem E oraz cztery M, wersja B2 ma cztery E oraz osiem M. Nie podano etykiet innych typów. Wyznacz R, N, U(A), U(E w A), U(A z E w całym zbiorze) i U(M w A). Czy możesz policzyć liczbę wszystkich E ze wszystkich typów? Czy większy udział M oznacza, że zbiór jest lepszy w sensie biologicznym? Uzasadnij, dlaczego papierowy rozkład nie jest miarą skuteczności, a różnicowanie nie jest tym samym co zmiana repertuaru. 

Następnie na osobnym arkuszu sporządź dwa nagłówki raportów: jeden dotyczący całej populacji modelu, drugi rozkładu etykiet w obrębie typu A. Do każdego przyporządkuj właściwy mianownik. Dzięki temu odbiorca nie pomyli liczby 8/12 z 8/16. Jeżeli uzupełnimy brakujące dane o etykietach B i C, wyliczenie pełnego udziału byłoby nową informacją, nie korektą istniejącego ułamka.

### C. Kontrola historii egzemplarzy

Fikcyjny spis C1: A1, A2, A3; B1, B2. W C2 pozostały A1, A2, B1, B2 i pojawiły się A4, A5. A3 jest nieobecny na liście C2, a przyczyny tego nie podano. Oblicz liczbę typów, egzemplarzy A i łącznych egzemplarzy w obu zbiorach. Porównaj zmianę netto z liczbą nowych identyfikatorów oraz liczbą nieobecnych w drugim zbiorze. Czego dowodzą karty o obecności na liście, a czego nie dowodzą o przyczynie zmiany? Nie nazywaj braku A3 śmiercią komórki; są to papierowe karty, które mogły nie zostać wpisane lub zostać przełożone. 

W wariancie C3 skopiowano dokument C2 jako nowy plik z tymi samymi identyfikatorami kart. Czy to nowe egzemplarze żetonów? Rozróżnij kopię listy od zmiany listy. Nie modyfikujemy żadnych rzeczywistych rejestrów; tę sytuację rozstrzygamy na stosie papierowych kart.

### D. Czas i etykiety, bez prognozy

W modelu D najwcześniejszy stan zawiera 3 A, 2 B, 1 C. Następny stan zawiera 7 A, 2 B, 1 C. Trzeci zawiera 3 A, 2 B, 1 C. W każdej chwili R=3. W stanie drugim spośród A pięć kart ma E, dwie M; w trzecim jedna ma E i dwie M. Oblicz liczebność całkowitą i udział A w każdym stanie. Czy liczba kart A z etykietą M się zmieniła? Czy udział M w obrębie A pozostał stały? Jakim mianownikiem posłużyłeś się w tych dwóch chwilach? 

Na podstawie liczb sporządź opis trendu bez przypisywania mechanizmu. Nie mamy czasów biologicznych, nie jest to doświadczenie z prawdziwymi komórkami. Nie wiemy, czy konkretne karty M z drugiego stanu są tymi samymi kartami co w trzecim; do tego potrzebowalibyśmy identyfikatorów. Powrót ogólnej liczebności do wartości początkowej nie wystarcza do ustalenia powrotu wszystkich pozostałych właściwości. W stanie pierwszym w ogóle nie określono E/M.

### E. Nierówność rozkładu

Porównaj zbiory E1: 4 A,4 B,4 C oraz E2: 10 A,1 B,1 C. Oba mają tyle samo typów i tyle samo kart. Oblicz udział typu dominującego oraz udział dwóch pozostałych typów łącznie. Zastanów się, jak wykazać różnicę w strukturze bez budowania nowej miary różnorodności. Następnie oblicz dla każdego zbioru odsetek kart zachowanych po wyłączeniu wszystkich A (czysto arytmetyczna selekcja kart, nie czynność biologiczna). Jak zmieniłaby się liczba pozostałych typów? Nie traktuj jej jako wskaźnika ryzyka lub zalecenia.

Przygotuj dwa zdania: „Liczba typów jest taka sama” oraz „Rozkład egzemplarzy jest inny”. Uzasadnij oba za pomocą konkretnego wyniku. Nie nazywaj większego lub mniejszego udziału określonego typu pożądanym. Bez celu biologicznego i warunków nie można ustanowić takiej relacji, a nasz model nie zawiera żadnych danych rzeczywistych.

### F. Przeniesienie wiedzy

Fikcyjny autor pisze cztery błędne zdania: F1 „Więcej egzemplarzy A oznacza większy repertuar”, F2 „Spadek udziału B oznacza spadek liczby B”, F3 „E i M to dwa nowe typy klonalne”, F4 „Taka sama liczba M w dwóch chwilach dowodzi tożsamości egzemplarzy i trwałości funkcji”. Popraw każde zdanie z odwołaniem do karty przykładowej i właściwego mianownika. Dla ostatniego zdania podaj, czego brakuje do ustalenia tożsamości oraz dlaczego nawet znajomość identyfikatorów nie ustali funkcjonalnej ochrony. Zachowaj neutralny język i nie wnioskuj o indywidualnym zdrowiu.

Na koniec sporządź dwuzdaniowy wniosek do notatki z immunologii: jedno zdanie o repertuarze i ekspansji, drugie o ograniczeniu interpretacji. Samodzielnie porównaj z [kluczem](12_1_praktyka_repertuar_ekspansja_klucz.md) i [12 pytaniami z informacją zwrotną](12_1_praktyka_repertuar_ekspansja_samosprawdzenie.gift) – odrębne nieoceniane samosprawdzenie, nie bank egzaminacyjny.

## 🎞️ Interakcja

[H5P: mapa repertuaru i ekspansji](../h5p/12_1_praktyka_repertuar_ekspansja.h5p) – cztery hotspoty, cztery nieruchome etapy, jednorazowa czterosekundowa animacja, dwa pytania z feedbackiem. Dostępny odpowiednik tekstowy: R pozostaje 3; N rośnie z 6 do 10; A rośnie z 2 do 6; A z etykietą E to 4, M to 2. Brak klinicznego znaczenia tych liczb. Statyczny projekt repozytoryjny, bez potwierdzenia renderu Moodle.

## Źródła i materiały

- OpenStax, [Anatomy and Physiology 2e, T lymphocytes](https://openstax.org/books/anatomy-and-physiology-2e/pages/21-3-the-adaptive-immune-response-t-lymphocytes-and-their-functional-types), EN, podręcznik akademicki.
- [OpenStax B-lymphocytes and antibodies](https://openstax.org/books/anatomy-and-physiology-2e/pages/21-4-the-adaptive-immune-response-b-lymphocytes-and-antibodies), EN, rozdział podstawowy.
- Janeway i in., [Summary to chapter 1](https://www.ncbi.nlm.nih.gov/books/NBK27164/), EN, starszy podręcznik, podstawowa koncepcja.
- Khan Academy, Patrick van Nieuwenhuizen: [Clonal selection](https://en.khanacademy.org/science/health-and-medicine/human-anatomy-and-physiology/introduction-to-immunology/v/clonal-selection), EN, strona filmu edukacyjnego, dokładna data niepotwierdzona.
- Khan Academy, [Selekcja klonalna – film z polskimi napisami](https://pl.khanacademy.org/test-prep/mcat/organ-systems/the-immune-system/v/clonal-selection), PL napisy według tytułu, wersja językowa tego samego materiału, nie odrębne źródło dowodowe.
- Yves Muller, University of Montpellier, [What is adaptive immunity?](https://www.youtube.com/watch?v=GsdvlYTxSxI), 17.11.2022, opis EN, język odtwarzania niepotwierdzony.
- [Limfocyty B](https://pl.khanacademy.org/science/biology/human-biology/immunology/v/b-lymphocytes-b-cells), Khan Academy, strona PL, film podstawowy, data i język audio niepotwierdzone.

Sprawdzono publiczne opisy i adresy, nie oglądano nagrań. Licencje poszczególnych zasobów audio/wideo niepotwierdzone, tylko linki. Nie pobierano i nie kopiowano grafik ani nagrań; diagramy są autorskie. Nie potwierdzono trafnych odpowiedników CZ/SK/RU/ZH dla tego konkretnego celu. Materiał do recenzji dydaktycznej; nie stanowi porady zdrowotnej.
