# 4.1 | 🧩 Seria, metoda i porównanie wewnątrz bloku

Ćwiczenie formujące, bez oceniania, powiązane z [tematem 4.1](../4_1_wprowadzenie_do_diagnostyki_laboratoryjnej.md). Celem jest rozumowanie o porównywalności informacji, nie wykonywanie ani interpretowanie badań. Wszystkie liczby odnoszą się do wymyślonych papierowych kart, dwóch abstrakcyjnych reguł A i B oraz grup oznaczonych literami. Nie ma materiału biologicznego, pacjenta, klinicznych jednostek, progów ani zaleceń dotyczących rzeczywistych metod. Pracuj wyłącznie na kartce.

## Cele i organizacja

Po ćwiczeniu potrafisz rozpoznać, kiedy różnica pomiędzy dwiema grupami wyników jest nierozróżnialna od różnicy okoliczności ich powstania. Potrafisz zbudować tabelę pokrycia, wyznaczyć kontrast we wspólnym bloku, porównać zestawienie zrównoważone i niezrównoważone oraz opisać braki. Rozumiesz, że wspólny identyfikator nie oznacza niezależnego powtórzenia, a przepisanie istniejącej liczby nie tworzy nowego pomiaru. Przedstawisz dwa możliwe modele zgodne z tym samym niepełnym zapisem.

Potrzebujesz czterech kolorów lub symboli, kartki w kratkę i ołówka. Nie musisz niczego losować na rzeczywistym sprzęcie. Przećwicz na początku rozwiązany przykład; potem wykonaj cztery stacje. Osobny [klucz](4_1_praktyka_seria_i_blok_klucz.md) otwórz po własnym rozwiązaniu, a [samosprawdzenie](4_1_praktyka_seria_i_blok_samosprawdzenie.gift) potraktuj jako informację zwrotną, nie egzamin. 

## Teoria potrzebna do ćwiczenia

Wyobraź sobie pracownię układania kart. Dwie reguły A i B przypisują umowny wynik liczbowy tej samej rodzinie kartek. Karty są rozdzielone do bloków: X, Y, Z. Blok oznacza tutaj wspólne okoliczności sporządzenia zapisu, opisane metadanymi. Nie jest to rzeczywista seria laboratoryjna ani parametr urządzenia. Bloki mogą różnić się nawet wtedy, gdy reguła jest stała.

Jednym z najprostszych błędów w interpretacji jest porównanie wszystkich zapisów A z wszystkimi B, gdy pierwszy zbiór pochodzi niemal wyłącznie z innego bloku niż drugi. Jeśli średnia A jest większa od średniej B, nie wiadomo od razu, czy przyczyną jest metoda, kontekst bloku, ich kombinacja czy inne czynniki nieuwzględnione w danych. Gdy nie ma wspólnego kontekstu, porównanie nie izoluje interesującej nas różnicy.

**Blokowanie** w teorii projektowania doświadczeń polega na takim grupowaniu porównań, by wybrane okoliczności wspólne dla grupy nie były całkowicie pomieszane z czynnikiem będącym przedmiotem pytania. NIST opisuje wykorzystanie bloków do oddzielania wpływu zmienności okoliczności od efektu interesującego czynnika. W tym ćwiczeniu nie projektujemy procesu laboratoryjnego. Odczytujemy wyłącznie sztuczne tabele i demonstrujemy algebrę dodawania dwóch składników.

Rozważ model dydaktyczny: liczba w polu to stała charakterystyczna dla bloku plus stałe przesunięcie konkretnej reguły. Załóżmy, że A nie dodaje niczego, B dodaje 2, a bloki X i Y mają odpowiednio podstawy 10 i 20. W każdym bloku różnica B−A wynosi 2, niezależnie od podstawy. To przewidywanie wynika z założonego modelu addytywnego, nie jest prawem obowiązującym wszystkich metod i wszystkie sytuacje. Jeżeli różnice wewnątrz bloków są odmienne, model ze stałym przesunięciem może być nieadekwatny lub opis może wymagać dodatkowych informacji.

Zrównoważenie w tabeli oznacza, że porównywane kategorie występują w tych samych blokach w ustalonej proporcji. Nie chodzi wyłącznie o równą sumę liczebności A i B. Można mieć po osiem A i B, a mimo to wszystkie A umieścić w X, wszystkie B w Y. To równe liczebności, ale brak wspólnego bloku. Gdy każda reguła występuje w każdym bloku po tyle samo razy, można zbudować wspólne porównanie z identycznym udziałem bloków. Nie przesądza to o przyczynowości i nie zastępuje znajomości procesu powstawania kart.

**Jednostka obserwacji** jest kolejnym istotnym pojęciem. Dwie kopie tego samego zapisu nie tworzą dwóch niezależnych informacji. W obrębie jednego bloku mogą istnieć powtórzenia odnoszące się do tego samego obiektu albo do różnych obiektów. Identyfikatory są niezbędne, żeby odróżnić te przypadki. Tabela pokrycia pokazuje, jakie kombinacje są dostępne, lecz nie gwarantuje niezależności wpisów. 

Brak w komórce tabeli nie jest liczbą zero. Oznacza, że konkretne porównanie może być niewyznaczalne. Możemy rozważać warunkowe modele wypełnienia, ale nie stają się one obserwacjami. Jeżeli jeden model i drugi pasują do wszystkich widocznych komórek, lecz różnią się przewidywaniem w pustej, wniosek zależy od dodatkowego założenia.

| Pojęcie | Pytanie do tabeli | Ograniczenie |
|---|---|---|
| Reguła | A czy B? | Sama etykieta nie ustala wpływu |
| Blok | X, Y czy Z? | Okoliczności mogą współwystępować z regułą |
| Wspólne pokrycie | Czy w bloku istnieją A i B? | Równe sumy brzegowe nie wystarczą |
| Kontrast | Ile wynosi B minus A w tym samym bloku? | Nie licz brakującego pola jako zera |
| Jednostka | Czy zapis dotyczy tej samej karty? | Kopia nie oznacza nowego obiektu |
| Model | Czy zakładamy stałą różnicę? | Zgodność z jednym blokiem nie dowodzi wszystkich |

![Dwie reguły rozdzielone między bloki oraz porównanie w dwóch wspólnych blokach, gdzie różnica wynosi dwa](4_1_praktyka_seria_i_blok.svg)

```mermaid
flowchart LR
 A["Etykiety reguł i bloków"] --> B["Tabela pokrycia"]
 B --> C["Wspólne bloki"]
 B --> D["Puste kombinacje"]
 C --> E["Kontrast B minus A w bloku"]
 D --> F["Brak rozstrzygnięcia bez założenia"]
```

Alternatywa tekstowa: najpierw identyfikujemy reguły, bloki i dostępne kombinacje. Dla wspólnych bloków można policzyć kontrast. Brakująca kombinacja nie jest zerem i nie dostarcza kontrastu. 

## ✅ Rozwiązany przykład

Katalog M zawiera tylko dwie karty. Jedna pochodzi z X i ma regułę A oraz wartość 12. Druga pochodzi z Y, ma B i wartość 24. Różnica surowa B−A wynosi 12. W modelu addytywnym można wyjaśnić ją następująco:

* model I: podstawy X=12 i Y=22, przesunięcie B wobec A=2;
* model II: podstawy X=12 i Y=24, przesunięcie B=0.

Oba dają dokładnie zapisane wartości 12 oraz 24. Istnieje jeszcze model III z podstawą Y=29 i przesunięciem B=−5. Równie dobrze pasuje. Nie można z dostępnej tabeli wybrać konkretnego przesunięcia.

Katalog uzupełniono dwiema fikcyjnymi obserwacjami: B w X wynosi 14, A w Y wynosi 22. Teraz w X kontrast to 14−12=2, w Y 24−22=2. Wynik pasuje do modelu I i nie pasuje do II lub III z ich konkretnymi założeniami. W dalszym ciągu nie dowodzi, że w innych, niewidzianych blokach różnica wyniesie 2. Zapisujemy zakres tych dwóch bloków.

## Stacja A — dwa katalogi o tej samej liczebności brzegowej

Katalog P zawiera dwa wpisy A w bloku X: 10 i 12 oraz dwa wpisy B w bloku Y: 22 i 24. Katalog R zawiera cztery wpisy:

| Blok | A | B |
|---|---:|---:|
| X | 10 | 12 |
| Y | 22 | 24 |

1. Ułóż tabelę liczebności P oraz R. Wiersze to bloki X i Y, kolumny reguły A i B. Zapisz jawne liczby wpisów oraz puste kombinacje opisane „brak wartości”.
2. Oblicz w P średnią A i średnią B. Zapisz surową różnicę. Czy A i B mają tę samą liczebność? Czy z tego wynika możliwość porównania w tym samym bloku?
3. Dla R oblicz kontrasty wewnątrz X i Y oraz różnicę średnich A i B po uwzględnieniu obu bloków z tą samą wagą. Który element projektu odróżnia R od P?
4. Dla P skonstruuj dwa hipotetyczne modele średnich blokowych i przesunięcia B, zgodne z dostępnymi średnimi, ale dające różne hipotetyczne wartości B w X. W modelu nie zmieniaj obserwacji. Nie opisuj hipotetycznego wyboru jako wyniku.
5. Wyobraź sobie, że P i R opatrzono identyczną etykietą „po dwa wpisy A i B”. Napisz dodatkowe dwie linie metadanych, które od razu ujawnią różnicę pokrycia.
6. Zredaguj odpowiedź na stwierdzenie „P daje większy kontrast metody niż R”. Wyjaśnij różnicę między surową różnicą brzegową a kontrastem w tym samym kontekście.

## Stacja B — różne proporcje w dwóch wspólnych blokach

W katalogu S reguły występują w obu blokach, ale z różnymi liczebnościami. W każdej komórce podano fikcyjną średnią i liczbę kart.

| Blok | A średnia | A liczba | B średnia | B liczba |
|---|---:|---:|---:|---:|
| X | 10 | 1 | 12 | 3 |
| Y | 30 | 3 | 32 | 1 |

1. Rozpisz katalog w postaci ośmiu papierowych kart, zakładając dla uproszczenia, że każda karta w komórce ma wartość równą podanej średniej. Oznacz identyfikatory, regułę i blok.
2. Oblicz surowe średnie A oraz B, każdą ważoną liczbą kart. Podaj różnicę ze znakiem. Zobacz, czy jej kierunek zgadza się z kontrastem w X.
3. Wyznacz kontrast w obu blokach i średnią obu kontrastów przy równych wagach. Wyjaśnij, dlaczego różnica brzegowa ma inny znak niż różnica wewnątrz każdego bloku, choć arytmetyka obu jest poprawna.
4. Zbuduj nowe zestawienie z identycznymi średnimi komórek, ale z dwiema kartami w każdej kombinacji. Oblicz ponownie wyniki. Czy zmiana zestawienia dowodzi zmian wartości komórek?
5. Przyjmij teraz inną jawnie zadaną wagę, w której X stanowi jedną czwartą, Y trzy czwarte dla obu reguł. Oblicz dwie średnie ważone, różnicę, porównaj ze stacją B3. Zapisz interpretację wspólnych wag oraz warunek, że kontrasty w blokach są tu jednakowe.
6. Wybierz właściwie ograniczony wniosek: a) B zawsze mniejsze od A, b) B większe o 2 w obu dostępnych blokach, c) B większe o 2 w każdym możliwym kontekście. Uzasadnij wybór, odrzuć pozostałe bez odwoływania się do rzeczywistej diagnostyki.

## Stacja C — blok częściowy i zmienny kontrast

Katalog T obejmuje trzy bloki, z jedną wartością na komórkę:

| Blok | A | B |
|---|---:|---:|
| X | 5 | 7 |
| Y | 15 | 19 |
| Z | 25 | ? |

1. Zapisz dwa dostępne kontrasty. Podaj, czy są równe. Nie redukuj problemu do ogólnej liczby przez pominięcie ich kontekstu.
2. Oblicz średnią kontrastów X i Y z równą wagą. Wyjaśnij, czemu nie jest ona automatycznie kontrastem dla Z.
3. Utwórz dwa hipotetyczne warianty T1 i T2, w których B w Z wynosi odpowiednio 27 i 33. Policz średnią trzech kontrastów w każdym wariancie. Zaznacz, że są to wyłącznie obliczenia warunkowe.
4. Czy istnieje model stałego przesunięcia reguły B, który dokładnie odtwarza obie pierwsze pary? Udowodnij odpowiedź na liczbach bez złożonej statystyki. Jeżeli różnice nie są równe, wskaż które warunki modelu nie zostały spełnione.
5. Autor dopisuje hipotetyczną wartość 28 do Z i podpisuje „obliczenie na podstawie średniego kontrastu X/Y”. Oznacz ją jako pochodną modelową. Jak zmieniłoby się zestawienie, gdyby czytelnik uznał ją za niezależną obserwację? 
6. Zaproponuj krótkie zawiadomienie o brakującym polu: które dwa bloki umożliwiają porównanie, który nie, jakie założenie stało za obliczeniem, czego nie można twierdzić o wszystkich trzech.

## Stacja D — kolejność, kopia i wspólna karta

W archiwum kartonowym przedstawiono dwie reguły na tej samej karcie w dwóch różnych pozycjach kolejności. Poniższe wartości są w całości fikcyjne. Karta K1 i K2 to różne obiekty.

| Karta | Pierwsza reguła i liczba | Druga reguła i liczba |
|---|---|---|
| K1 | A: 10 | B: 15 |
| K2 | B: 12 | A: 13 |

1. Wyznacz B−A w każdej karcie, niezależnie od kolejności. Podaj średnią dwóch kontrastów. Porównaj z różnicą drugiej i pierwszej pozycji na każdej karcie.
2. W hipotetycznym modelu addytywnym druga pozycja dodaje stałą k, reguła B dodaje stałą b względem A, a każda karta ma swoją podstawę. Zapisz dwie relacje: dla K1 kontrast to b+k, dla K2 b−k. Rozwiąż układ. 
3. Wykaż dlaczego same dwie karty nie pozwalają potwierdzić, że model obowiązuje w każdej nowej karcie. Następna fikcyjna K3 daje A: 20 najpierw, B: 20 później. Jak wygląda różnica względem przewidywania modelu?
4. Skopiowano wpis K1 do drugiego katalogu bez utworzenia nowego obiektu. Ile jest teraz różnych kart? Oblicz naiwną średnią trzech kontrastów po skopiowaniu K1 i porównaj z wynikiem dwóch oryginałów.
5. Utwórz metadane odróżniające obiekt, kolejność i kopię zapisu. Pokaż, który identyfikator musi być wspólny przy kopii, a który powinien być osobny dla dokumentu. Nie dodawaj danych osobowych.
6. Sformułuj dostępny opis bez wykresu: podaj kontrasty, warunkowe wartości b i k, podkreśl różnicę między kopią a nową kartą oraz zastrzeżenie o modelu. 

## 🎬 Literatura i interaktywna mapa

[H5P: cztery etapy bloku](../h5p/4_1_praktyka_seria_i_blok.h5p) przedstawia cztery hotspoty, cztery nawigowane plansze, oryginalną czteroklatkową animację i trzy pytania z feedbackiem. Dostępny tekstowy odpowiednik pozwala pominąć animację. Pakiet jest szkicem GitHub, bez potwierdzonego renderu w Moodle. 

* NIST, [Randomized block designs](https://itl.nist.gov/div898/handbook/pri/section3/pri332.htm), e-Handbook of Statistical Methods, angielski, USA. Źródło pierwotne metodologii bloków; data konkretnej strony niepotwierdzona.
* Penn State, [STAT 503 Design of Experiments](https://online.stat.psu.edu/stat503/), angielski, USA, materiały akademickie; data strony niepotwierdzona. 
* IIT Kharagpur/NPTEL, [Lecture 39: Randomized Block Design](https://www.youtube.com/watch?v=mCLT32avPgI), 2019, angielski, Indie, publiczny wykład.
* IIT/NPTEL, [Randomize block design](https://nptel.ac.in/courses/106107220/lesson/39043), Indie, angielski, data niepotwierdzona, opis wykładu i transkrypcja.
* NPTEL, [Lecture 40: Randomized Block Design: Minitab Application](https://www.youtube.com/watch?v=flwoMFhOxIc), 2019, angielski, Indie. Link pogłębiający, nie wymaga uruchamiania programu.

* Universidad de Antioquia, Ude@ Educación Virtual, [Diseño en bloques completamente aleatorizados](https://www.youtube.com/watch?v=wrPNA2dGfJI), 2018, hiszpański, Kolumbia. Akademicki przykład projektowania bloków, materiał dodatkowy.

Sprawdzono publicznie dostępne opisy/metadane, nie oglądano ani nie kopiowano materiałów. Licencje poszczególnych zasobów trzeba potwierdzić przed ich ponownym wykorzystaniem. Grafika i animacja w tym pakiecie są autorskie. Po wykonaniu ćwiczeń wybierz jeden błąd w rozumowaniu i ułóż własne kontrprzykłady z innymi liczbami.
