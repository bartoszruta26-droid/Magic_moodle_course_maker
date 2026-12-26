# 10.3 | 🟦 Tempo, całkowity wynik i długość ciągłego odcinka

**Warsztat formujący, bez oceniania**, powiązany z [tematem 10.3](../10_3_trening_wytrzymalosciowy.md). Ćwiczenie dotyczy matematycznego opisu fikcyjnych taśm z żetonami, a nie planowania wysiłku. Nie wykonujemy żadnych ćwiczeń ruchowych, prób czynnościowych, pomiarów człowieka ani doboru obciążenia. Wszystkie liczby są umownymi jednostkami gry; nie mają interpretacji fizjologicznej ani klinicznej.

## Cel i organizacja

Po rozwiązaniu będziesz umiał oddzielić sumę żetonów od tempa ich pojawiania się, całkowity czas trwania zapisu od czasu wypełnionego aktywnymi odcinkami, a także łączną długość tych odcinków od długości najdłuższego nieprzerwanego fragmentu. Zobaczysz, że zapis o takim samym wyniku końcowym może mieć odmienną kolejność i inny moment osiągnięcia umownego celu. Wykryjesz, gdy jeden z dokumentów prezentuje tylko fragment osi, oraz opiszesz możliwy zakres wyniku przy brakujących kartach.

Do wykonania potrzebujesz kartki w kratkę, ołówka oraz opcjonalnie kilku kolorowych kredek. Nie używaj zegarka ani urządzenia mierzącego funkcje człowieka. Odcinki czasu będziemy nazywać krokami zegara gry. Po narysowaniu taśmy przejdź do rachunków. [Klucz](10_3_praktyka_tempo_i_ciaglosc_klucz.md) otwórz po ukończeniu czterech stacji, a [samosprawdzenie](10_3_praktyka_tempo_i_ciaglosc_samosprawdzenie.gift) traktuj jako nieoceniany trening interpretacji tabel.

## Teoria: co właściwie liczymy?

W pracowni wymyślonych kart istnieje prosta gra. W kolejnych odcinkach zegara na taśmie jawnie zapisano stałą liczbę żetonów powstających w każdym kroku. Jeśli kartonik mówi „tempo 3 przez cztery kroki”, jego wynik cząstkowy to 12 żetonów. W modelu nie ma żadnego mechanizmu biologicznego, zmęczenia ani reakcji na wysiłek; liczby i czasy zostały wymyślone, aby zrozumieć strukturę danych.

W matematyce iloczyn wysokości i szerokości prostokąta odpowiada polu na wykresie o osiach tempo i czas. Jeżeli tempo zmienia się między kolejnymi przedziałami, sumujemy osobne prostokąty. W bardziej ogólnej teorii całkowania pole pod wykresem tempa służy obliczaniu wielkości skumulowanej. W naszych zadaniach odcinki są stałe, więc wystarcza mnożenie oraz dodawanie. Nie uczymy żadnej metody wyznaczania intensywności rzeczywistego treningu.

Wynik końcowy jest sumą żetonów przez cały zadany czas. Średnie tempo przez cały czas to wynik podzielony przez długość zapisu. Nie jest ono równoznaczne ze średnią arytmetyczną liczbowych etykiet odcinków. Jeżeli jeden odcinek jest znacznie dłuższy niż drugi, jego tempo ma odpowiednio większy udział w takim porównaniu. Można dodatkowo obliczyć tempo na odcinkach dodatnich, wyłączając jawne odcinki zerowe z mianownika. Obie średnie odpowiadają na inne pytania.

Rozróżniamy trzy wielkości czasu. Pierwsza to długość całego okna. Druga to suma długości odcinków dodatnich. Trzecia to długość najdłuższego nieprzerwanego dodatniego fragmentu, czyli maksymalnej spójnej części osi z dodatnim tempem. Dwa dodatnie odcinki mogą bezpośrednio przylegać do siebie. Jeśli pierwszy ma tempo 2, a drugi 3, fragment nadal jest ciągły według naszej definicji, mimo zmiany tempa. Jawnie zerowy odcinek przerywa dodatni fragment. Nieznany odcinek nie jest zerem i nie dowodzi przerwy; jego status wymaga osobnego opisu.

Można także zadać pytanie o moment, gdy skumulowany wynik po raz pierwszy osiągnie określoną liczbę żetonów. Cel w grze jest dowolnym progiem punktowym, bez jakiejkolwiek interpretacji medycznej. Jeżeli dwa zapisy mają identyczne sumy, ich moment osiągnięcia celu może być odmienny. Kolejność odcinków wpływa na trajektorię sumy, mimo że nie musi wpływać na sumę końcową. Sam histogram tempa nie przechowuje kolejności; pole może być takie samo przy różnych przebiegach.

| Wielkość | Jak jest zdefiniowana w grze | Czego nie rozstrzyga |
|---|---|---|
| Suma żetonów | Tempo razy długość, dodane po odcinkach | Kolejności tych odcinków |
| Średnia całkowita | Suma przez czas całego okna | Średniej na dodatnich fragmentach |
| Czas dodatni | Suma długości jawnych odcinków z tempem większym od zera | Najdłuższego ciągłego fragmentu |
| Ciągły fragment | Maksymalny bez przerwy zerowej | Łącznej liczby żetonów |
| Moment celu | Pierwszy krok osiągnięcia wymaganej sumy | Końcowego wyniku po całym oknie |
| Brak danych | Nieznane tempo w określonym odcinku | Nie dowodzi ani zera, ani wartości dodatniej |

![Cztery odcinki tempa: porównanie wyniku końcowego, przerw i chwili osiągnięcia celu w dwóch fikcyjnych zapisach](10_3_praktyka_tempo_i_ciaglosc.svg)

```mermaid
flowchart LR
 A["Odcinki i ich długości"] --> B["Tempo × długość dla każdego"]
 B --> C["Suma i średnie"]
 A --> D["Kolejność oraz fragment ciągły"]
 B --> E["Narastająca suma"]
 E --> F["Pierwszy krok celu gry"]
```

Alternatywa tekstowa: opisujemy każdy odcinek przez długość i tempo. Iloczyny sumują się do całkowitej liczby żetonów; kolejność pozwala wyznaczyć chwilę osiągnięcia celu i ciągłość. To odrębne właściwości.

## ✅ Rozwiązany przykład

| Odcinek | Długość | Tempo | Wynik cząstkowy |
|---|---:|---:|---:|
| A | 3 | 2 | 6 |
| B | 2 | 0 | 0 |
| C | 1 | 4 | 4 |
| D | 2 | 1 | 2 |

Łączny czas to 8, suma żetonów 12. Średnie tempo całkowite wynosi 12/8=1,5, średnie dla odcinków dodatnich 12/6=2. Długość dodatnia to 3+1+2=6. Odcinki C i D sąsiadują i tworzą razem fragment długości 3; A tworzy inny fragment długości 3. Najdłuższy fragment ma zatem długość 3. Odcinek B ma jawne zero, więc rozdziela je. Narastająca suma po końcach A,B,C,D to 6,6,10,12.

Jeśli umowny cel wynosi 8 żetonów, po A jest 6, do końca B nadal 6. W jednym kroku C pojawiają się 4 żetony, dlatego cel jest po raz pierwszy osiągnięty na końcu kroku 6. W grze sprawdzamy tylko całkowite kroki, nie części kroku. Zmiana kolejności na C,D,A,B pozostawia wynik końcowy 12 i całkowitą długość 8, ale daje jeden ciągły dodatni fragment długości 6. Cel zostaje osiągnięty na końcu kroku 4: po C i D jest 6, pierwszy krok A dodaje 2. To różne historie przy tej samej sumie.

## Stacja A — równa suma nie oznacza równego przebiegu

Zapis P: cztery odcinki po dwa kroki, tempa 1,3,0,2. Zapis Q: te same cztery odcinki w kolejności 3,2,1,0.

1. Rozrysuj obie taśmy na wspólnej skali od 0 do 8. Podziel każdy odcinek na dwa osobne kroki i wpisz tempo. Następnie zapisz wynik cząstkowy każdego odcinka. Nie licz sąsiadujących granic dwukrotnie.
2. Oblicz dla każdego zapisu sumę żetonów oraz średnią przez osiem kroków. Wyjaśnij, dlaczego przebiegi różnią się, mimo że sumy są jednakowe.
3. Oblicz długość wszystkich dodatnich odcinków i średnią tempa tylko w ich obrębie. Odróżnij ten wynik od średniej całkowitej.
4. Wyznacz najdłuższy ciągły dodatni fragment P oraz Q. Jeśli dwa dodatnie tempa są różne, czy według definicji zmiana przerywa ciągłość? Zaznacz każdy fragment pionowymi kreskami.
5. Tablica wyników gry przyznaje symboliczną odznakę za uzyskanie co najmniej 7 żetonów. Oblicz po raz pierwszy osiągnięty krok w P oraz Q. Zapisz sumę po każdym kroku, aby pokazać pierwszy moment, nie tylko końcową liczbę.
6. Zapisz trzyzdaniową notatkę o obu zapisach. Zachowaj różnicę między sumą, czasem ciągłym i chwilą osiągnięcia umownego celu. Nie wartościuj P lub Q jako „lepszego” bez wskazania konkretnego pytania.

## Stacja B — szerokość odcinka jako waga

Zapis R ma trzy odcinki dodatnie o różnych długościach. Zapis S zachowuje te same trzy etykiety tempa, ale zamienia długości dwóch odcinków.

| Odcinek | Tempo | Długość R | Długość S |
|---|---:|---:|---:|
| A | 1 | 5 | 1 |
| B | 3 | 2 | 2 |
| C | 5 | 1 | 5 |

1. Oblicz zwykłą średnią trzech etykiet tempa. Czy różni się między R i S? Czy sama liczba jest odpowiedzią na pytanie o średnią w całym czasie?
2. Oblicz wynik cząstkowy oraz całkowity dla R i S. W obu przypadkach zakres długości jest równy. Zaznacz, że wagi etykiet są różne.
3. Oblicz średnią ważoną długością odcinka. Napisz dwa zdania o tym, dlaczego obie średnie ważone różnią się od zwykłej średniej etykiet.
4. Narysuj prostokąty dla R oraz S, w których szerokość oznacza długość, wysokość tempo. Porównaj ich sumaryczne pola, nie samą liczbę prostokątów. Wypisz najdłuższe ciągłe dodatnie fragmenty.
5. Zamień kolejność samych odcinków R na C,B,A, bez zmiany ich długości i tempa. Dla celu 9 żetonów oblicz pierwszy krok osiągnięcia w obu kolejnościach. Uzasadnij, dlaczego ta zamiana zachowuje końcową sumę.
6. Recepcja wystawy otrzymała tabelę z trzema etykietami tempa bez długości. Wskaż jedną cechę wyznaczalną i dwie niewyznaczalne z tego fragmentu. Nie próbuj odtwarzać długości przez zgadywanie.

## Stacja C — jawne zero, nieznane tempo i warunkowe granice

Na skrzynce z fikcyjną taśmą znajduje się cztery kartoniki. Reguła gry mówi, że tempo w każdym kroku może przyjmować jedną z wartości 0,1,2,3.

| Odcinek | Liczba kroków | Tempo |
|---|---:|---|
| A | 2 | 2 |
| B | 3 | brak |
| C | 2 | 0 |
| D | 1 | 3 |

1. Oblicz całkowity zakres osi oraz znaną liczbę żetonów. Oznacz odrębnie jawny odcinek C i brak odcinka B. Ile kroków ma nieznane tempo?
2. Ustal najmniejszą i największą możliwą sumę żetonów w ramach reguły gry. Wyznacz odpowiadający zakres średniej całkowitej. Zapisz, z jakiego warunku wynika ograniczenie od góry.
3. Wyznacz najmniejszy i największy możliwy łączny czas dodatni, a następnie najmniejszą i największą możliwą długość najdłuższego dodatniego fragmentu. Sprawdź dwa skrajne warianty B, w którym wszystkie brakujące kroki są zerowe albo wszystkie dodatnie.
4. Czy wiemy, że odznaka za 6 żetonów została zdobyta przed końcem C? Podaj dwa zgodne z zapisem warianty B, które prowadzą do odmiennej odpowiedzi. Nie utożsamiaj końcowej sumy z chwilą celu.
5. Jeśli ktoś uzupełni brak przez założenie stałego tempa 1 w B, oblicz końcową sumę. Oznacz ten wynik jako hipotetyczny, a nie odczytany. Czy wyliczona wartość mieści się w ustalonym przedziale?
6. Zapisz krótki komunikat, który nie wymaga wykresu: zakres okna, kroków o znanej wartości, możliwe sumy i ograniczenie interpretacji ciągłości. Wyraźnie zaznacz, że podany zakres wynika z reguł gry.

## Stacja D — pozorna poprawa po wycięciu fragmentu osi

Archiwum ma zapis T w pełnym zakresie 0–10. Tempo w krokach 1–3 wynosi 2, krokach 4–5 wynosi 0, krokach 6–9 wynosi 3, w kroku 10 wynosi 0. Drugi dokument U zawiera tylko kroki 6–9 tej samej taśmy.

1. Oblicz sumę, średnie tempo całkowite, czas dodatni i najdłuższy ciągły fragment T. Wskaż jawnie zerowe fragmenty.
2. Dla U oblicz te same charakterystyki w jego własnym oknie. Czy średnia większa w U dowodzi zmiany taśmy? Porównaj identyfikator oryginału i zakresy osi.
3. Oblicz udział sumy U w T oraz udział czasu U w T. Dlaczego te udziały się różnią? Podaj obie wartości jako ułamki lub procenty.
4. Autor kopiuje U do katalogu V i na nowo numeruje kroki od 1 do 4. Czy cztery nowe identyfikatory tworzą cztery dodatkowe kroki źródłowe? Podaj tabelę odpowiedniości numerów lokalnych i pierwotnych.
5. Porównaj T z hipotetycznym zapisem W o 10 krokach, w którym wszystkie mają tempo 2. Wyznacz sumę, średnią całkowitą, czas dodatni, najdłuższy ciągły fragment oraz moment celu gry 12. Nie nazywaj jednego zapisu bardziej wartościowym bez kryterium.
6. Przygotuj krótką adnotację dostępności. Podaj identyfikator źródłowy, zakres U, średnią dla U i T oraz granicę wniosku. Zaznacz, że powstanie kolejnego dokumentu nie oznacza dodatkowych zdarzeń gry.

## 🎬 Literatura i interaktywne H5P

[Pakiet H5P: cztery kroki opisu taśmy](../h5p/10_3_praktyka_tempo_i_ciaglosc.h5p) — cztery hotspoty, cztery nawigowane plansze, oryginalna czteroklatkowa animacja, trzy pytania i alternatywa tekstowa. Pakiet jest szkicem GitHub, bez potwierdzonego renderu w Moodle.

* OpenStax, [Calculus Volume 1, The Definite Integral](https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral), 2016, angielski, matematyczne źródło rachunku obszaru i średniej.
* MIT OpenCourseWare, [Lecture 18: Definite Integrals](https://ocw.mit.edu/courses/18-01-single-variable-calculus-fall-2006/resources/lecture-18-definite-integrals/index.html), 2006, USA, angielski.
* MIT OpenCourseWare, [Session 48: Fundamental Theorem of Calculus](https://www.ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-3-the-definite-integral-and-its-applications/part-b-second-fundamental-theorem/session-48-the-fundamental-theorem-of-calculus/), 2010, USA, angielski.
* NPTEL, [Definite Integral — Part 1](https://nptel.ac.in/courses/111106146/lesson/78520), Indie, angielski, data niepotwierdzona; wykład o polu i podziale przedziału.

* Khan Academy, [Introducción a las integrales definidas](https://es.khanacademy.org/math/integral-calculus/ic-integration/ic-integral-calc-intro/v/definite-integrals-intro), hiszpański, USA, data niepotwierdzona, wersja z tekstem objaśnienia.

Zweryfikowano publiczne opisy i metadane; nie oglądano ani nie kopiowano materiałów. Licencje poszczególnych zasobów trzeba potwierdzić przed ich ponownym wykorzystaniem. Grafika i animacja w pakiecie są autorskie. Wszystkie zadania pozostają w modelu żetonów na papierze.
