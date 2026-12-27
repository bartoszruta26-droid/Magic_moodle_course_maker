# 1.3 – Pracownia formująca: lokalna odpowiedź, odcinek i odwrotność

📚 Kurs badania pulmonologicznego, moduł 1, temat 1.3 (fizjologia oddychania). Materiał dodatkowy, nieoceniany, do samodzielnej pracy: 155 minut, w tym 115 minut ćwiczeń. Nie zastępuje lekcji ani jej banku oceniania. Wszystkie liczby odnoszą się wyłącznie do fikcyjnej tablicy punktów wystawy. Nie są wielkościami fizjologicznymi, pomiarami, nastawami urządzenia ani normami. Nie wykonujemy żadnych prób oddechowych, ćwiczeń ani pomiarów.

## Cel i sens dydaktyczny

W fizyce i fizjologii podatność odnosi się do tego, jak silnie zmienia się pewna wielkość pod wpływem zmiany innej wielkości. Pojęcie to nie jest tym samym co aktualna wartość ani całkowity zasób. W tym warsztacie nie modelujemy płuc, lecz uczymy się odczytywać logiczną strukturę wykresu abstrakcyjnej odpowiedzi. Jeśli uczeń opanuje rozróżnienie między punktem a odcinkiem, będzie potrafił krytycznie czytać ilustrację podręcznikową, nie wyciągając z niej nieuprawnionych wniosków o konkretnej osobie.

Po zakończeniu uczestnik:

- oblicza osobno różnicę etykiet na osi wejściowej i wyjściowej;
- rozpoznaje stałą i zmienną nachylenia na kolejnych przedziałach;
- odróżnia nachylenie jednego odcinka od nachylenia dłuższego przedziału;
- sprawdza, kiedy odwrotność ma matematyczny sens i co zmienia zamiana osi;
- uzasadnia, dlaczego identyczne punkty końcowe nie przesądzają o przebiegu między nimi;
- nie przekształca graficznej analogii w oszacowanie fizjologii lub w decyzję medyczną.

## 🧩 Teoria: cztery warstwy odczytu

Tablice A i B przedstawiają przyporządkowanie dwóch sztucznych liczb: x oznacza numer indeksu w katalogu, a y oznacza wysokość fikcyjnej kolumny graficznej. Są to etykiety gry, nie jednostki rzeczywiste. Można je przedstawiać na osiach, ale wniosek dotyczy tylko zadanego przyporządkowania. Wartość y dla x równego trzy jest punktem, natomiast porównanie dwóch punktów wymaga zapisania dwóch różnic. Iloraz tych różnic opisuje zmianę na wskazanym odcinku. Nie jest wartością y w żadnym z punktów.

Jeśli y rośnie o cztery przy zmianie x o dwa, odpowiedź na jednostkę x wynosi dwa. Jeśli inny odcinek ma ten sam wzrost y, lecz zajmuje cztery jednostki x, odpowiedź na jednostkę wynosi jeden. Sam przyrost wyjściowy nie wystarcza do porównania. Również wysoka wartość y nie dowodzi dużego przyrostu. Przesunięcie całego rysunku w górę o dziesięć jednostek nie zmienia różnic y ani ilorazów na tych samych odcinkach. Odróżniamy więc położenie kolumn od zależności między kolumnami.

W zadanym modelu dyskretnym nie obliczamy pochodnej w punkcie. Odcinek od x równego jeden do x równego dwa ma dokładnie zapisane końce. Między nimi nie ma dodatkowych danych, chyba że regulamin karty wyraźnie wprowadza interpolację liniową. Wykres łączący kropki prostymi jest wówczas ilustracją przyjętej konwencji, a nie dowodem obserwacji pośrednich. Stosuj pojęcie „nachylenie odcinka”, nie „nachylenie w punkcie”. Na kolejnych odcinkach mogą pojawić się różne ilorazy.

Dłuższy przedział może objąć kilka różnych odcinków. Jego nachylenie jest sumą przyrostów y podzieloną przez sumę przyrostów x. Jest ważoną średnią nachyleń odcinkowych, z wagami odpowiadającymi ich długościom na osi x. Zwykła średnia dwóch nachyleń daje ten sam wynik tylko w przypadku równych długości lub szczególnego zbiegu liczb. Przedział o dużej długości oddziałuje na wynik łączny mocniej niż krótki.

Po zamianie osi pytanie zmienia kierunek. Pierwotnie pytamy o zmianę y na jednostkę x, po zamianie o zmianę x na jednostkę y. Dla jednego odcinka, którego obie różnice są niezerowe, te dwa ilorazy są wzajemnie odwrotne. Odcinek z niezmiennym y ma nachylenie zero w pierwotnym zapisie, ale nie ma skończonej odwrotności. Brak odwrotności nie oznacza wyniku zero. Jeżeli różne indeksy x mają tę samą etykietę y, to pojedyncza informacja o y nie pozwala wybrać unikatowego x. Nie jest to błąd rachunku, lecz ograniczenie zadanego opisu.

![Cztery warstwy modelu: punkt, odcinek, przedział łączny oraz zamiana osi](../assets/1_3_praktyka_punkt_odcinek_odwrotnosc.svg)

*Rysunek 1. Autorska, statyczna infografika. Wszystkie osie są sztucznymi indeksami katalogu.*

```mermaid
flowchart LR
P[Punkt x i y] --> O[Odcinek: dwie różnice]
O --> L[Przedział łączny: sumy różnic]
O --> Z[Zamiana osi: czy obie różnice niezerowe?]
Z --> N[Sprawdź możliwość odwrócenia przyporządkowania]
```

Alternatywa tekstowa: odczytaj punkty, wyznacz dwie różnice, zapisz odcinki osobno, następnie zsumuj różnice na całym przedziale. Przy zamianie osi sprawdź, czy obie różnice są niezerowe i czy jeden zapis wyjściowy rzeczywiście wskazuje tylko jeden indeks wejściowy.

## Rozwiązany przykład

| Indeks x | 0 | 1 | 3 | 4 |
|---|---:|---:|---:|---:|
| A: wysokość y | 2 | 5 | 7 | 9 |
| B: wysokość y | 2 | 3 | 8 | 9 |

Dla A na odcinku 0–1 różnica y wynosi trzy, różnica x jeden, zatem nachylenie wynosi trzy. Na odcinku 1–3 odpowiednio dwa i dwa, zatem nachylenie jeden. Na odcinku 3–4 nachylenie wynosi dwa. Cały przedział ma przyrost siedem przy długości cztery, a jego nachylenie wynosi 7/4. Zwykła średnia trzech liczb 3, 1 i 2 wynosi dwa, co nie jest wynikiem 7/4. Wartość środkowa nie uwzględnia długości odcinka 1–3.

B ma te same punkty krańcowe i tę samą odpowiedź łączną, lecz na odcinku 1–3 przyrost wynosi pięć, więc nachylenie 5/2. Na odcinku 0–1 nachylenie B jest mniejsze niż A, a na odcinku 1–3 większe. Nie ma jednej odpowiedzi na pytanie „która tablica odpowiada silniej?”, dopóki nie określimy przedziału. To przykład operowania relacją, a nie rankingiem całej tablicy.

Dla A na odcinku 1–3 po zamianie osi mamy zmianę x o dwa na zmianę y o dwa, więc iloraz nadal wynosi jeden. Dla B na tym samym odcinku mamy zmianę x o dwa na zmianę y o pięć, czyli 2/5. Porównanie „większy iloraz” po odwróceniu kierunku zmienia sens. Nie jest sprzecznością, że 5/2 jest większe od jedności, natomiast 2/5 jest od niej mniejsze.

## ✍️ Stacja 1. Wysokość a przyrost (20 minut)

Komisja fikcyjnej wystawy przygotowała dwie karty. Obie mają identyczne indeksy, ale każda zaczyna się na innej wysokości.

| x | 0 | 2 | 4 | 6 |
|---|---:|---:|---:|---:|
| P | 12 | 16 | 20 | 24 |
| Q | 5 | 11 | 17 | 23 |

Przepisz tabelę, zachowując rozróżnienie x i y. W osobnej tabeli zanotuj wszystkie trzy przyrosty y i długości odcinków. Oblicz nachylenia. Opisz słowami różnicę między zdaniami „P ma większą wartość przy indeksie cztery” oraz „P zmienia się bardziej na odcinku dwa–cztery”. Sprawdź prawdziwość każdego zdania. Wyjaśnij, dlaczego nie wolno użyć wysokości końcowej jako dowodu większej odpowiedzi.

Rozważ dodatkową kartę R, zbudowaną przez dodanie ośmiu do każdej wartości P. Wyznacz jej cztery wartości. Przedstaw argument bez obliczania od nowa wszystkich odcinków: jeżeli do obu końców tego samego odcinka dodano tę samą liczbę, ich różnica nie ulega zmianie. Wybierz jeden odcinek, aby pokazać to liczbowo. Wyjaśnij, czy stosunek dwóch wysokości y przed i po przesunięciu pozostaje ten sam. Zadanie rozszerzone: znajdź przesunięcie Q, które sprawi, że przy indeksie zero Q i P będą mieć tę samą wysokość. Czy wtedy także ich nachylenia się zrównają? 

W rozwiązaniu zapisz wniosek ograniczony do tej karty, a nie do analogii fizjologicznej. W pracy praktycznej nie potrzebujesz żadnych przedmiotów poza tekstem i ołówkiem.

## Stacja 2. Trzy odcinki o nierównej długości (25 minut)

Kartę S zapisano następująco:

| x | 0 | 1 | 5 | 7 |
|---|---:|---:|---:|---:|
| S | 0 | 4 | 8 | 14 |

Najpierw oblicz różnice y. Ponumeruj odcinki A, B i C. Odcinki mają różne długości na osi x, dlatego w rozwiązaniu zachowaj osobno długości i nachylenia. Oblicz także nachylenie przedziału od zera do siedmiu. Następnie oblicz zwykłą średnią trzech nachyleń. Jeżeli wyniki są różne, wyjaśnij źródło rozbieżności, używając długości B.

Zredaguj odpowiedź na komentarz: „Średnia wynosi tyle samo, niezależnie od tego, jaki odcinek wzięto do obliczeń”. Nie odrzucaj wszystkich średnich; pokaż konkretne pytanie, na które odpowiada średnia nieważona, i pytanie, na które odpowiada iloraz sum. Uczestnik powinien potrafić nazwać obydwa wyniki. Zbuduj też tabelę wag w postaci ułamków długości każdego odcinka do siedmiu. Oblicz sumę ważoną i sprawdź ją z nachyleniem globalnym.

W wariancie S2 zmień tylko punkt przy x równym pięć z ośmiu na dziesięć. Nie zmieniaj pozostałych liczb. Porównaj nachylenia B i C przed korektą i po niej, a potem sprawdź cały przedział. Wymień, co zmiana zachowała, a co zmieniła. W dokumentacji zaznacz obie wersje, nie sklejaj starej wartości z nową tabelą.

## Stacja 3. Odwrotność i odcinek poziomy (25 minut)

| x | 1 | 3 | 5 | 8 |
|---|---:|---:|---:|---:|
| T | 2 | 8 | 8 | 14 |

Dla każdego odcinka wyznacz nachylenie pierwotne. Następnie spróbuj zamienić osie i obliczyć nachylenie w kierunku od y do x. W drugim odcinku pojawia się szczególny przypadek. Napisz dokładnie, co się stało z mianownikiem. Nie wpisuj zera z przyzwyczajenia. Wypisz wszystkie indeksy z tabeli, które mają etykietę osiem. Odpowiedz, czy bez dodatkowej informacji można zrekonstruować dokładny indeks.

Narysuj lub opisz tekstowo zamienione osie dla tych czterech punktów. Wskaż parę punktów o tym samym położeniu na nowej osi poziomej. Porównaj ten problem z sytuacją, gdy dwa punkty mają różne y. Dla pierwszego i trzeciego odcinka sprawdź iloczyn dwóch nachyleń: wyniku pierwotnego i odwrotnego. Czy można wykonać analogiczny iloczyn na odcinku poziomym? Wyjaśnij, dlaczego zapis „nieokreślone” jest bardziej informacyjny niż przypadkowa liczba.

Rozszerzenie: zmień jedynie punkt T przy indeksie pięć z ośmiu na dziewięć. Wypisz ponownie wszystkie y. Sprawdź, czy na liście istnieją teraz dwa identyczne y. Nie wyciągaj z czterech punktów wniosku o dowolnych indeksach, których nie zapisano. Wniosek powinien dotyczyć wyłącznie jawnego zbioru.

## Stacja 4. Te same końce, dwa różne modele (20 minut)

| x | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| U | 0 | 1 | 3 | 7 | 8 |
| V | 0 | 4 | 6 | 7 | 8 |

Przepisz różnice między sąsiednimi wartościami. Zidentyfikuj odcinki o największym nachyleniu dla każdej karty oraz odcinki, na których obie karty mają identyczną odpowiedź. Porównaj całe przedziały 0–4 i przedziały 1–3. Sprawdź, czy większa wartość y przy indeksie dwa mówi coś o następnej różnicy. Podaj kontrprzykład z tabeli.

Następnie przygotuj własną kartę W, której końce są takie same, lecz wszystkie różnice są jednakowe. Zapisz model jawnie i opisz, czy na podstawie samych końców wolno było przewidzieć taki przebieg dla U lub V. Wystawca zaproponował połączenie jedynie pierwszego i ostatniego punktu prostą. Opisz różnicę między skróconą ilustracją a tabelą z pięcioma punktami. Wymień, które informacje stracono w skrócie i które nadal można odczytać.

## Stacja 5. Granice wniosku i brakujący punkt (25 minut)

| x | 0 | 2 | 4 | 6 |
|---|---:|---:|---:|---:|
| X | 1 | ? | 9 | 13 |

Regulamin gry mówi jedynie, że nieznana etykieta jest liczbą całkowitą od czterech do siedmiu. Wypisz cztery możliwe wartości, oblicz dla każdej nachylenia odcinków 0–2 i 2–4 oraz ich sumę ważoną dla przedziału 0–4. Nie wybieraj wartości środkowej jako rzeczywistej. Zapisz, co jest znane dokładnie i jakie wyniki zależą od brakującego pola. Sprawdź, czy ostatni odcinek 4–6 daje jakąkolwiek dodatkową informację o brakującym punkcie przy dwóch.

Wersja X2 zawiera późniejszą poprawkę: x przy indeksie dwa ma przypisaną wartość sześć. Zapisz wszystkie nowe różnice i porównaj je z zakresem wcześniejszych możliwości. Wyjaśnij, jak zmienia się dokumentacja: najpierw był zbiór możliwości, a po poprawce znamy jedną wartość. Nie usuwaj informacji o wcześniejszej niepełności. Opracuj zwięzły podpis do tabeli, który pozwala odbiorcy odróżnić wersję X od X2.

Na koniec przygotuj dwuzdaniowy komentarz dla koleżanki lub kolegi: pierwsze zdanie opisuje, czego dowiedziałeś się o odcinkach, a drugie wyraźnie informuje, że nie jest to model kliniczny ani informacja o rzeczywistych parametrach oddychania.

## Samosprawdzenie i źródła

Otwórz [osobny klucz i rubrykę](1_3_praktyka_punkt_odcinek_odwrotnosc_klucz.md), porównaj uzasadnienia, a potem rozwiąż [12 pytań GIFT](1_3_praktyka_punkt_odcinek_odwrotnosc.gift). Materiał nie ma progu zaliczenia.

[Interaktywna pracownia H5P](../h5p/1_3_praktyka_cztery_warstwy_odcinka.h5p) zawiera cztery klikalne pola, cztery fazy do samodzielnego przewijania, opcjonalną niemą animację i trzy pytania z informacją zwrotną. Alternatywa tekstowa jest w aktywności, a także w zadaniach powyżej. Pakiet sprawdzono statycznie; nie importowano do Moodle.

Źródła pojęciowe, bez adaptowania procedur: [OpenStax College Physics 2e, Elasticity: Stress and Strain](https://openstax.org/books/college-physics-2e/pages/5-3-elasticity-stress-and-strain) oraz [University Physics Vol. 1, Elasticity and Plasticity](https://openstax.org/books/university-physics-volume-1/pages/12-4-elasticity-and-plasticity), EN, podręczniki OpenStax, rozróżnienie zależności liniowej/nieliniowej. Nasze tablice są autorskie, nie zaczerpnięte z publikacji.

Materiały uzupełniające (metadane zweryfikowane 27.12.2026, nie odtwarzano nagrań, licencje ponownego użycia niepotwierdzone; tylko odnośniki):
- [Stress vs strain curve – Khan Academy India](https://www.youtube.com/watch?v=eW5ICEtjN4w), EN, ok. 2018, Indie: odczyt zmiennego nachylenia.
- [Stress & strain – Khan Academy](https://www.khanacademy.org/science/science-india/in-in-class11th-physics/in-in-mechanical-properties-of-solids/v/stress-strain), EN, data nieustalona, Indie: różnica między wielkościami bezwzględnymi a relacjami.
- [Wprowadzenie do nachylenia – Khan Academy](https://pl.khanacademy.org/math/algebra-basics/alg-basics-graphing-lines-and-slope/alg-basics-slope/v/introduction-to-slope), PL, data nieustalona: odczyt dwóch różnic.
- [Řešený příklad: Určení směrnice z grafu – Khan Academy](https://www.youtube.com/watch?v=paDW5rnaA3E), CZ, przekład Khanova škola, ok. 2019: przykład czytania nachylenia z wykresu.
