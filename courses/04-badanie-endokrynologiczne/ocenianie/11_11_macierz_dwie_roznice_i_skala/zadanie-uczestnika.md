# 11.11. Zadanie uczestnika: wspólna cecha, kontekst i nieaddytywność opisu 🧩

**Kurs:** Badanie endokrynologiczne, moduł 11, temat 11.11 „Diagnostyka hormonalna w medycynie precyzyjnej”. **Czas:** 145 minut, z czego 105 minut pracy na papierze. Oceniana jest umiejętność rozróżniania zależności opisowych w całym zbiorze od zależności właściwych jednej kombinacji cech. To ćwiczenie wyłącznie statystyczno-logiczne. Wszystkie dane, symbole, wyniki i źródłowe karty są fikcyjną dokumentacją galerii papierowych modeli. Nie odnoszą się do cech genetycznych, hormonów, zdrowia, odpowiedzi na leczenie czy decyzji dotyczących osoby. Nie wykorzystuj realnych danych, nie stosuj procedur ani kryteriów klinicznych. Ćwiczenie nie nadaje uprawnień diagnostycznych.

## 1. Przygotowanie: rozróżnij poziom opisu

Szczegółowy opis może uwzględniać więcej niż jedną cechę. Nawet przy dwóch cechach tworzy się kilka możliwych kombinacji. Niektóre kombinacje mogą występować częściej niż inne, niektóre mogą mieć niepełny zapis. To, że istnieje osobna etykieta, nie znaczy jeszcze, że udokumentowano osobny wzorzec wyników w każdym podzbiorze. Celem pracowni jest ćwiczenie tej różnicy na neutralnej, wymyślonej liczbie ozdobnych punktów w katalogu.

W tym modelu A0 i A1 oznaczają dwie etykiety serii papierowych prac, B0 i B1 dwa oznaczenia edycji kart. Liczba Y jest umowną wartością katalogową zapisaną na każdej karcie. Nie jest oceną jakości pracy ani żadną prawdziwą miarą kliniczną. Porównanie pomiędzy B1 i B0 wykonujemy osobno w każdym wierszu A. Jeżeli różnice się zmieniają, widzimy nieaddytywność opisu w tej konkretnej skali, nie automatycznie działanie biologiczne. W podręczniku statystycznym NIST omówiono modele uwzględniające zarówno efekty główne, jak i interakcje. Nasze zadanie korzysta tylko z elementarnego rachunku różnic, bez prowadzenia eksperymentu, dopasowania modelu w oprogramowaniu ani wnioskowania przyczynowego.

Przyjmij oznaczenia:

| Symbol | Znaczenie w grze |
|---|---|
| y00 | Umowna wartość dla A0,B0 |
| y01 | Umowna wartość dla A0,B1 |
| y10 | Umowna wartość dla A1,B0 |
| y11 | Umowna wartość dla A1,B1 |
| d0 | y01−y00, różnica kolumn w A0 |
| d1 | y11−y10, różnica kolumn w A1 |
| D | d1−d0, różnica dwóch różnic |
| N | Liczba kart w danej komórce |

Nie jest to rzeczywista macierz kliniczna. D jest opisem porównania czterech wartości w skali gry. Nie jest testem statystycznym, nie zawiera oszacowania niepewności, nie określa wiarygodności danych w populacji i nie uzasadnia żadnego działania względem człowieka.

## 2. Rozwiązany przykład

| Model Z | B0 | B1 |
|---|---:|---:|
| A0 | 3 | 5 |
| A1 | 6 | 8 |

d0=5−3=2, d1=8−6=2, D=2−2=0. Różnice opisowe są jednakowe w obu wierszach. Kolumna B1 ma w obu wierszach o dwa punkty więcej niż B0. Przy takim układzie można odtworzyć wartości z początku y00=3 oraz dwóch stałych różnic: dla A1 względem A0 trzy punkty, dla B1 względem B0 dwa punkty. Przykład ten ma wyłącznie znaczenie rachunkowe. Nie dowodzi, że w jakimkolwiek rzeczywistym procesie czynniki działają niezależnie.

W drugim fikcyjnym modelu zmieniono jedynie y11 z 8 na 11. Otrzymujemy d0=2, d1=5, D=3. Nie jest już poprawne opisywanie obu wierszy tym samym przesunięciem o dwa punkty. Rozważ, co pozostało takie samo: y00, y01, y10 oraz d0. Zmieniło się y11, d1 i D. Odpowiedź nie powinna polegać na przypisaniu przyczyny odbiorcy albo kategorii A1. Zapis „w tej tablicy różnica między B1 a B0 jest większa w A1 o trzy punkty” jest opisem danych. Zdanie „A1 musi zawsze reagować inaczej” wprowadza nieudokumentowane uogólnienie.

## 3. Pracownia A: cztery tablice i odmienne układy (25 min)

| Zestaw | y00 | y01 | y10 | y11 |
|---|---:|---:|---:|---:|
| K | 2 | 4 | 5 | 7 |
| L | 2 | 4 | 5 | 9 |
| M | 2 | 6 | 5 | 4 |
| N | 2 | 2 | 5 | 5 |

Dla każdej tablicy oblicz d0, d1 i D. Oblicz również różnice A1 względem A0 osobno w kolumnie B0 i B1. Porównaj różnice tych dwóch różnic z D. Czy zmiana kolejności patrzenia na wiersze i kolumny prowadzi do tego samego wyniku D przy zachowanej orientacji znaków? Wyjaśnij działanie na jednym zestawie.

Ustal, w którym zestawie różnice B1−B0 są:
- jednakowe i niezerowe;
- niejednakowe, ale dodatnie w obu wierszach;
- o przeciwnych znakach;
- zerowe w obu wierszach.

Zapisz wnioski bez używania sformułowań o „korzyści”, „skuteczności” albo zdrowiu. Pamiętaj, że większa umowna liczba Y nie jest lepsza z założenia. Narysuj dla zestawu L dwie linie łączące wartości B0 i B1, podpisane A0 i A1. Dla zestawu M zaproponuj alternatywny zapis tekstowy wykresu. Czy linie mogą się przeciąć, mimo że wszystkie cztery liczby są dodatnie? Wyjaśnij na podstawie znaków różnic i pozycji końcowych.

## 4. Pracownia B: ten sam średni kontrast, odmienny obraz komórek (25 min)

Otrzymujesz dwa zestawy P i Q po cztery karty. Każda komórka ma taką samą liczbę kart, a pola opisują identyczne umowne punkty.

| Zestaw | y00 | y01 | y10 | y11 |
|---|---:|---:|---:|---:|
| P | 2 | 4 | 6 | 8 |
| Q | 2 | 8 | 6 | 4 |

Oblicz średnią z wartości w kolumnie B0 oraz B1 dla każdego zestawu, a następnie ich różnicę. Ustal d0, d1 i D. Wyjaśnij, dlaczego identyczna różnica średnich kolumn nie pozwala stwierdzić, że oba zestawy mają taki sam układ poszczególnych komórek. Czy równość średnich jest w tym przykładzie wystarczająca do odtworzenia wartości y11? Wskaż, której dodatkowej informacji brakuje.

W wariancie P2 wartości komórkowe pozostają identyczne jak P, ale liczebności kart zmieniają się: N00=4, N01=2, N10=2, N11=4. Oblicz ważoną średnią B0 i B1 według liczebności kart. Oblicz różnicę kolumn, a następnie porównaj ją z pierwotnym d0 i d1. Czy ważenie zmieniło którykolwiek z czterech zapisanych wyników komórkowych? Czy średnia ważona odpowiada temu samemu pytaniu, co średnia równo ważona dwóch wierszy? Ustal odpowiednie podpisy dla obu wyników. Nie próbuj poprawiać jednego wyniku przez podmianę mianownika.

## 5. Pracownia C: brak jednej kombinacji (25 min)

Spis R zawiera trzy wartości: y00=3, y01=6, y10=7. Komórka y11 ma oznaczenie U, czyli brak udokumentowanej wartości. Nie wolno zastępować U zerem, średnią ani wartością z innej wersji bez podania założenia. Zapisz d0 oraz symbolicznie d1 i D, oznaczając brakującą wartość przez t. Rozważ trzy hipotetyczne wartości t: 7,10,13, a następnie podaj odpowiadające D. To tylko warianty algebraiczne, nie rekonstrukcja rzeczywistej karty.

Prowadzący odnajduje nową kartę R2 z wartością 10. Karta posiada oznaczenie A1,B1, lecz brak identyfikatora edycji R. Napisz dwa zdania: jedno o wyniku warunkowym przy założeniu zgodności edycji, drugie o ograniczeniu, gdy tej zgodności nie potwierdzono. Nie traktuj czasowego odnalezienia karty jako dowodu jej przynależności do R. W wersji R3 potwierdzono, że karta pochodzi właśnie z R, a nie z innego spisu. Oblicz ostateczne d0,d1,D i porównaj z wariantem hipotetycznym. 

Następnie pojawia się drugi egzemplarz tej samej karty podający wartość 12 z tym samym identyfikatorem i wydaniem. Co możesz stwierdzić bez wyboru jednej z liczb? Podaj dwa warunkowe wyniki D i wymień informację niezbędną do ustalenia, który zapis jest uznawany za właściwy. Dwie wartości nie stanowią dwóch niezależnych obserwacji, jeżeli dotyczą tej samej karty. Nie obliczaj z nich średniej, aby usunąć konflikt.

## 6. Pracownia D: skala zmienia interpretację (30 min)

Zestaw S ma wartości 2,4,3,6 odpowiednio dla y00,y01,y10,y11. Oblicz d0, d1 i D. Następnie oblicz stosunki B1/B0 osobno w obu wierszach. Czy otrzymany wzorzec jest taki sam na skali różnic i skali stosunków? W tym zadaniu stosunki są dopuszczalne tylko, gdy wartości mają dodatnią wartość mianownika i oznaczają tę samą umowną liczbę punktów. Nie są ilorazem ryzyk w rzeczywistych danych.

Zestaw T ma wartości 0,2,4,8. Oblicz obie różnice i D, a następnie stosunki. Wskaż, który stosunek nie ma definicji, i wyjaśnij, dlaczego nie wolno oznaczać go jako zero, jeden ani bardzo dużą liczbę bez odrębnej konwencji. Nie zakładaj też, że sam brak definicji oznacza brak relacji między kolumnami.

W fikcyjnym streszczeniu napisano: „W S układ B działa inaczej w A0 i A1, ponieważ D jest niezerowe. Zatem wszystkie miary wykazują to samo”. Popraw tę wypowiedź, z uwzględnieniem dwóch skal. Wyjaśnij, dlaczego stwierdzenie „różnica zależy od wiersza” jest precyzyjniejsze niż „zależy cały wynik”. Własny podpis powinien wymieniać skalę, obie porównywane komórki, przyjęty kierunek odejmowania i brak twierdzenia przyczynowego.

## 7. Oddanie pracy i format dostępny

Oddaj cztery karty – po jednej dla każdej pracowni. W każdym przypadku zapisz wartości wejściowe, kierunek porównania, obliczenie kontrolne, wynik i ograniczenie. Wybierz jeden wykres i zapisz jego pełny odpowiednik tekstowy. Można odpowiadać głosowo albo na kartce, przy zachowaniu tego samego kryterium treści. Nie jest oceniana szybkość ani wygląd rysunku. Zasady punktacji znajdują się w oddzielnym kluczu. Dane nie wymagają przetwarzania w żadnym realnym systemie.

![Macierz komórek i dwóch różnic: A0, A1, B0, B1.](../../assets/11_11_macierz_dwie_roznice_i_skala.svg)

Opis: obie różnice B1−B0 są obliczane oddzielnie. Trzecie porównanie zestawia różnicę A1 i A0, a wynik zawsze ma określoną skalę.

```mermaid
flowchart LR
 A["A0: B0 → B1"] --> D0["Różnica d0"]
 B["A1: B0 → B1"] --> D1["Różnica d1"]
 D0 --> C["D = d1 − d0"]
 D1 --> C
 C --> S["Jawna skala i ograniczenie"]
```

Pakiet do samodzielnego utrwalenia [Cztery warstwy porównania komórek](../../h5p/11_11_cztery_warstwy_macierzy.h5p) przewiduje hotspoty, cztery ręcznie przełączane plansze, trzy pytania i opcjonalną jednokrotną animację, z pełną wersją tekstową. Nie jest uruchomiony w Moodle.

## 8. 🌍 Źródła i materiały pogłębiające

Źródło pojęciowe: [NIST – Interaction Effects](https://www.itl.nist.gov/div898/handbook/pri/section6/pri623.htm) oraz [NIST – Main Effects](https://www.itl.nist.gov/div898/handbook/pri/section2/pri242.htm). Nasze tablice są autorskim rachunkiem opisowym, nie zastosowaniem metod eksperymentalnych NIST.

| Publiczne multimedia | Autor/region, język, data | Pytanie do refleksji |
|---|---|---|
| [3.2 Factorial designs](https://www.youtube.com/watch?v=2wZAAQ6OdFw) | Research Methods and Statistics, FMG, University of Amsterdam, NL, EN, 11.09.2016 | Dlaczego analizujemy dwie cechy osobno i łącznie? |
| [Statistics 101: Two-way ANOVA with Replication, Interactions](https://www.youtube.com/watch?v=g40D30YR6Fg) | Brandon Foltz, region niepotwierdzony, EN, 24.10.2013 | Odróżnij pojęcia kontrastu i interakcji. |
| [Škola doma – Aritmetický průměr](https://edu.ceskatelevize.cz/video/5765-skola-doma-9-tr-aritmeticky-prumer) | ČT edu, Ondřej Šíla, Czechy, CZ, data niepotwierdzona | Dlaczego trzeba podać sposób liczenia średniej? |
| [Škola doma – Slovní úlohy s grafy](https://edu.ceskatelevize.cz/video/6058-skola-doma-9-tr-slovni-ulohy-s-grafy) | ČT edu, Czechy, CZ, data niepotwierdzona | Jak zapisać znaczenie wykresu w formie tekstowej? |

Zweryfikowano publiczne opisy i adresy 26.12.2026, nie odtwarzano materiałów. Licencje ponownego użycia nagrań niepotwierdzone; linki wyłącznie do oryginałów. Nie korzystamy z nagrań jako dowodów klinicznych. Materiały nie są wymagane do zaliczenia.
