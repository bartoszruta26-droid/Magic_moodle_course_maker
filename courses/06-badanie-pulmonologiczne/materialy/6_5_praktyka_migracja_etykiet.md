# 6.5 — Ćwiczenie formujące: migracja etykiet a zjawisko Willa Rogersa

Nieoceniane zadanie samodzielne do tematu [Rak płuca](../6_5_rak_pluca.md). Uczymy się wyłącznie statystycznego mechanizmu zmiany składu grup po zmianie klasyfikacji, z wykorzystaniem wymyślonego katalogu papierowych kart. Nie przedstawiamy danych onkologicznych, klasyfikacji klinicznych, badań potwierdzających, progów, rokowania ani zaleceń leczenia. Wartości są umownymi wynikami fikcyjnego katalogu, nie miarami zdrowia.

## 🎯 Cel i organizacja

Po ćwiczeniu potrafisz rozdzielić zmianę wyniku pojedynczej karty od zmiany jej przypisania do grupy, obliczyć średnie przed i po migracji, sprawdzić niezmienność średniej ogólnej przy zamkniętym katalogu i wskazać warunek, przy którym obie średnie mogą rosnąć jednocześnie. Uczysz się również zachowywać poprzednią i bieżącą wersję klasyfikacji, tak aby porównanie nie mieszało zmiany składu ze zmianą wyników.

Przygotuj cztery kartki lub tabelę. Wszystkie zadania mają sześć podpytań w każdej z czterech stacji. Osobny klucz służy powrotnemu sprawdzeniu rozumowania; nie ma ocen, punktów ani progu zaliczenia. Można odpowiadać tekstem bez odtwarzania grafiki. Nie używaj rzeczywistych danych lub przykładów dotyczących osób.

## 1. Teoria w neutralnym modelu

Zjawisko Willa Rogersa ilustruje możliwość jednoczesnego wzrostu średnich w dwóch grupach w wyniku przeniesienia elementów pomiędzy nimi, mimo że żaden pojedynczy wynik się nie zmienił. Feinstein, Sosin i Wells w 1985 roku opisali problem migracji stopni klasyfikacyjnych w badaniach nad wynikami onkologicznymi. NCI SEER uwzględnia to zjawisko, omawiając trudności interpretowania statystyk przy zmianie klasyfikacji. Wykorzystujemy wyłącznie ideę metodologiczną, bez danych, progów, sposobów klasyfikowania chorób czy analizy konkretnego przypadku.

Fikcyjny katalog zawiera grupy A i B. Każda karta ma stabilny identyfikator oraz umowny wynik r. Średnia grupy jest sumą jej wyników podzieloną przez liczbę kart. Jeśli jedna karta o wyniku x zostaje przeniesiona z A do B, przy założeniu, że żadna wartość się nie zmieniła, A traci zarówno kartę, jak i x z sumy, B otrzymuje kartę i x. Jeśli wynik przenoszonej karty jest niższy od średniej A, jej usunięcie podniesie średnią pozostałych kart A. Jeśli x jest jednocześnie większy od średniej B, jego dodanie podniesie średnią B. Warunek dla obu tych zmian to średnia B < x < średnia A, o ile po usunięciu A nie stanie się pusta. Jeśli x równa się jednej średniej, ta średnia nie ulegnie zmianie. Jeżeli x znajduje się poza tym zakresem, kierunki mogą być inne.

To wciąż ten sam katalog. Całkowita suma i liczba kart nie zmieniają się przy rekwalifikacji, więc średnia ogólna pozostaje jednakowa. Ważne jest, że chcemy liczyć tę samą populację kart i tę samą miarę, nie po prostu dowolną średnią dwóch średnich. Średnia ogólna jest ważona liczebnościami grup; po przeniesieniu liczebności są inne. Równa średnia ogólna nie dowodzi jednak, że każdy indywidualny wynik pozostał stały w każdym możliwym badaniu. W naszej zamkniętej symulacji mamy wprost podane, że zmieniły się tylko etykiety, i dzięki temu możemy prześledzić przyczynę różnicy.

| Pole | Znaczenie |
|---|---|
| ID | Stała tożsamość karty |
| r | Ustalony wynik papierowy |
| G0 | Dawna etykieta |
| G1 | Nowa etykieta |
| n | Liczba kart w danej grupie |
| S | Suma wyników w danej grupie |
| ? | Etykieta albo wartość nieustalona |

![Wersje grup przed i po przeniesieniu karty, jej wynik pozostaje bez zmiany.](6_5_praktyka_migracja_etykiet.svg)

```mermaid
flowchart TD
 A[Grupy A i B w G0] --> B[Identyfikatory i r bez zmiany]
 B --> C[Jedna karta zmienia etykietę]
 C --> D[Nowe liczebności i sumy grup]
 D --> E[Oblicz średnie G1]
 B --> F[Sprawdź sumę i liczebność katalogu]
 E --> G[Porównaj z G0 bez zmiany miary]
 F --> G
```

Alternatywa: najpierw zachowujemy identyfikatory i wyniki, potem zmieniamy członkostwo jednej karty, ponownie obliczamy sumy i średnie grup, a na końcu sprawdzamy identyczność całego katalogu. Zmiana średniej grupy opisuje skład danej wersji, nie jest dowodem zmiany każdej karty.

## 2. Rozwiązany przykład W

Katalog ma dwie grupy w starej wersji G0. W A są karty A1=18, A2=24, A3=30. W B są B1=4, B2=8, B3=12. Suma A=72, n_A=3, średnia=24; suma B=24, n_B=3, średnia=8. Całość: 96/6=16.

W nowej wersji G1 wyłącznie A1 zmienia etykietę z A na B. Jej wynik nadal wynosi 18. Nowe A zawiera 24 i 30: suma 54, liczebność 2, średnia 27. B zawiera 4,8,12,18: suma 42, liczebność 4, średnia 10,5. Obie średnie grup wzrosły (A: +3; B: +2,5). Warunek średnia B < x < średnia A był spełniony: 8 < 18 < 24. Jednak suma katalogu wciąż wynosi 54+42=96 i liczebność 6, średnia 16.

Zwróć uwagę, że średnia dwóch średnich G0 wynosi (24+8)/2=16, ponieważ obie grupy miały jednakowe liczebności. W G1 prosta średnia dwóch średnich wynosi (27+10,5)/2=18,75, ale to nie jest średnia całego katalogu; prawidłowe ważenie to (2·27+4·10,5)/6=16. Takie pomylenie może dodać do zjawiska migracji jeszcze błąd mianownika.

Poprawny raport brzmi: „Średnie warstw uległy zmianie po zmianie etykiety A1, przy zachowaniu indywidualnych wyników i ogólnego zbioru. Nie uzyskano informacji o poprawie wyników kart”. Nie twierdzimy, że zmieniły się rzeczywiste wyniki zdrowotne. 

## 3. 🧩 Stacja A — jedna karta między grupami

W G0 grupa A: P=14, Q=22, R=24. Grupa B: S=2, T=6, U=10. Karty zachowują wyniki.

A1. Oblicz średnie, sumy i liczebności obu grup. Oblicz również wynik ogólny dla połączonego katalogu. 
A2. W wariancie G1 P zmienia etykietę z A na B. Oblicz ponownie średnie obu grup, liczebności oraz średnią ogólną. Czy żadna, jedna czy obie średnie grup się zwiększyły?
A3. W odrębnym wariancie G2 wyłącznie R przechodzi z A do B (względem G0, nie względem G1). Oblicz obie średnie. Wyjaśnij różne kierunki ich zmian przez odniesienie wyniku R do średniej grupy opuszczanej i przyjmującej.
A4. W wariancie G3 zamiast tego karta U przechodzi z B do A, również od stanu G0. Oblicz średnie obu grup i wyjaśnij, dlaczego odwrotny kierunek migracji może obniżyć obie średnie.
A5. Ktoś nie znając wyników poszczególnych kart widzi tylko dwie rosnące średnie z G1. Napisz, jaki wniosek jest pewny o średnich, a jakiego nie można wyciągnąć o indywidualnych kartach. 
A6. Porównaj nieważoną średnią średnich i średnią ważoną liczebnościami w G1. Zapisz poprawne obie wartości wraz z ich znaczeniem.

## 4. Stacja B — warunek podwójnego wzrostu

Grupa A ma pięć kart: 10, 12, 14, 18, 26. Grupa B ma cztery karty: 2, 4, 6, 8. Każdy wariant rozpoczyna się od tego samego katalogu G0. 

B1. Oblicz średnie A i B oraz łączną średnią. 
B2. Rozważ przeniesienie z A do B karty o wartości 10. Ustal, czy jej wartość mieści się między średnimi i oblicz nowe średnie.
B3. Powtórz obliczenia dla karty o wartości 26. Dlaczego usunięcie tej karty nie podwyższa średniej A, choć jest przeniesiona w tym samym kierunku co w B2?
B4. Zamiast pojedynczej karty przenieś jednocześnie dwie 10 i 12. Oblicz średnią przenoszonego podzbioru oraz nowe średnie. Wykaż, że rośnie średnia obu grup. W tym przypadku warunek można sformułować względem średniej transferowanego podzbioru.
B5. W innym wariancie A ma dwie karty 12,12, a B dwie 4,8. Przenieś jedną kartę 12 z A do B. Sprawdź sytuację równości z dawną średnią A. Która wartość zmienia się ściśle, a która pozostaje bez zmian?
B6. Sformułuj ogólne wyjaśnienie: usuwany podzbiór poniżej średniej źródłowej i powyżej średniej odbiorczej podnosi obie średnie; podaj, czego potrzeba jeszcze do zastosowania wzoru (niepuste grupy, zachowane wyniki i identyczny katalog). Nie traktuj tego jako reguły klinicznego klasyfikowania.

## 5. Stacja C — rekwalifikacja a rzeczywista zmiana wyniku

Cztery karty mają poniższe wartości. G0 to stara etykieta, G1 nowa. r0 i r1 są wynikami przy dwóch dokumentowanych stanach fikcyjnego katalogu.

| ID | G0 | G1 | r0 | r1 |
|---|---|---|---:|---:|
| M | A | B | 10 | 12 |
| N | A | A | 20 | 20 |
| O | B | B | 2 | 4 |
| P | B | B | 6 | 6 |

C1. Oblicz średnie według G0 przy r0. Oblicz średnie według G1 przy nadal tych samych r0, aby odizolować samą zmianę członkostwa.
C2. Oblicz średnie według G0 przy r1. Które różnice względem C1 można przypisać zmianie wartości w tej samej definicji grup w modelu?
C3. Oblicz średnie według G1 przy r1. Rozłóż różnicę średniej B względem G0/r0 na dwie opisowe części: najpierw zmień G0 na G1 przy r0, następnie zmień r0 na r1 w G1. 
C4. Dokonaj odwrotnego rozkładu: najpierw r0 na r1 w G0, potem zmień G0 na G1 przy r1. Porównaj końcową sumę z C3 oraz poszczególne składniki. Czy muszą być jednakowe?
C5. Oblicz zmianę średniej ogólnej katalogu M,N,O,P pomiędzy r0 i r1. Czy można ją przypisać samej rekwalifikacji? Uzasadnij.
C6. Zapisz wniosek opisujący M jako kartę, która zmieniła zarówno etykietę, jak i wynik, O jako kartę ze zmianą wyniku i bez zmiany etykiety, N oraz P jako niezmienione. Nie przedstawiaj grupy B jako jednej niezmiennej próby w G0 i G1.

## 6. Stacja D — brak danych, kopia i porównywalność

W katalogu D0 grupa A zawiera X=12, Y=18, Z=24. B zawiera J=3, K=9. W wersji D1 X przechodzi do B, Y pozostaje A, etykieta Z jest nieznana. J i K pozostają B. Wszystkie wartości r są znane i niezmienione. W D1 dodatkowo pojawił się drugi wydruk Y, oznaczony jako kopia.

D1. Oblicz średnie i sumę katalogu w D0.
D2. Dla D1 oblicz średnie grup wyłącznie dla kart o znanej etykiecie. Podaj liczebności, nie przypisuj Z automatycznie do dawnej lub nowej grupy.
D3. Oblicz możliwe średnie D1 przy dwóch jawnie hipotetycznych uzupełnieniach: Z należy do A, albo Z należy do B. W obu wariantach nie licz kopii Y jako nowej karty. Czy kierunki zmiany średnich są takie same w obu wariantach?
D4. Czy średnia całego katalogu jest nadal wyznaczalna mimo braku etykiety Z? Uzasadnij. Czy to rozstrzyga średnie każdej grupy?
D5. Przelicz fikcyjny błędny raport, w którym kopię Y doliczono jako niezależną kartę do A w wariancie, gdzie Z należy do A. Jak zmienia się średnia ogólna rekordów i liczebność? Czy to nadal średnia tych samych pięciu odrębnych obiektów?
D6. Przygotuj krótką notatkę o nieporównywalności grup, podając identyfikatory, znane wartości, brak etykiety, zachowany katalog i status kopii. Oddziel pewną średnią ogólną od warunkowych średnich grup.

## 📌 Materiały

[Klucz i samoocena](6_5_praktyka_migracja_etykiet_klucz.md), [12 pytań samosprawdzenia](6_5_praktyka_migracja_etykiet_samosprawdzenie.gift), [Infografika H5P](../h5p/6_5_praktyka_migracja_etykiet.h5p). Pakiet zawiera cztery hotspoty, cztery fazy odkrywania obrazów, autorski GIF 4 klatki po 1,8 sekundy bez pętli i trzy pytania formatywne z informacją zwrotną. Alternatywa: tabela i opis tekstowy powyżej. Walidacja struktury i grafiki statyczna; nie potwierdzono importu ani renderu Moodle.

Źródła zweryfikowane 27.12.2026: A. R. Feinstein, D. M. Sosin, C. K. Wells, 1985, [The Will Rogers Phenomenon](https://www.nejm.org/doi/10.1056/NEJM198506203122504), EN, publikacja pierwotna, wykorzystano wyłącznie ideę z abstraktu; [NCI SEER Cancer Statistics Review 1973–1996, Overview](https://seer.cancer.gov/archive/csr/1973_1996/overview.pdf), EN, historyczna analiza metodologiczna. Nie odwzorowujemy danych badawczych, klinicznych klasyfikacji ani decyzji.

Materiały publiczne, metadane bez odtworzenia: USA EN, YaleCourses, 2020, [Statistical Brain Teasers](https://www.youtube.com/watch?v=xEbEPRKJaZo), fragment dotyczący zjawiska Willa Rogersa wskazany w spisie treści; EN, 3-Minute Explanation, 2022, [The Will Rogers Phenomenon](https://www.youtube.com/watch?v=zwBmFZetWhY), kraj niepotwierdzony; PL, Pi-stacja Matematyka/Katalyst Education, Martyna Trzcińska, 2018 [Średnia arytmetyczna](https://www.youtube.com/watch?v=_3T7nK1KUxM), metadane deklarują CC BY, wykorzystujemy wyłącznie link. Dla pozostałych filmów prawa reprodukcji niepotwierdzone. Nie wymagamy oglądania, a wszystkie liczby i grafiki w ćwiczeniu są oryginalne.
