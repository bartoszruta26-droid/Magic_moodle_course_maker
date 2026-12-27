# 9.6 — Zadanie oceniane: lepkość pozorna i odrębna odpowiedź odwracalna

Moduł 9, temat [Leki mukolityczne i wspomagające oczyszczanie dróg oddechowych](../../9_6_leki_mukolityczne_i_wspomagajace_oczyszczanie_drog_oddechowych.md). Rozwijamy wyłącznie podstawowy język reologii za pomocą fikcyjnych papierowych tabel. Nie opisują one wydzieliny, rzeczywistych materiałów ani leków. Nie wykonujemy pomiarów, zabiegów, badań, nie podajemy dawkowania ani wskazań terapeutycznych. Wszystkie wartości są umownymi, bezwymiarowymi liczbami w modelu dydaktycznym.

## 🎯 Cel i organizacja

Uczestnik rozróżnia ilość modelowego obiektu, jego odpowiedź opisową zależną od warunku oraz odrębną cechę powrotu do stanu odniesienia. Potrafi obliczyć iloraz dwóch umownych wielkości dla ustalonego warunku, wykazać nieproporcjonalność i rozpoznać, kiedy jedna wartość lub porównanie nierównych warunków nie wystarcza do opisu właściwości. Wykazuje także, że podobny iloraz może współistnieć z różnym zachowaniem drugiej cechy.

Przygotuj cztery arkusze i prostą tabelę. Nie trzeba pracować z żadnymi substancjami ani wykonywać doświadczeń. Każda stacja zawiera sześć pytań po jednym punkcie (24 punkty razem). Do każdego wyniku dopisz warunek oraz krótkie uzasadnienie. W odpowiedzi można używać opisu tekstowego zamiast wykresu. Oddzielny klucz podaje zasady częściowej punktacji.

## 1. Teoria w granicach neutralnego modelu

Reologia opisuje odpowiedź materiałów na obciążenia i deformacje. W terminologii IUPAC lepkość pozorna cieczy jest ilorazem naprężenia i szybkości odkształcenia obliczonym w określonym ujęciu. W przypadku cieczy nienewtonowskich taki iloraz może zależeć od warunku oraz sposobu pomiaru. Nie jest to ta sama wielkość co liczba obiektów lub objętość materiału. Zachowanie lepkie jest również odrębne od zachowania sprężystego: w idealizowanym modelu sprężystość opisuje odzyskanie odkształcenia, a lepkość wiąże odpowiedź z szybkością odkształcenia. Materiały lepkosprężyste mogą wykazywać oba rodzaje zachowania. Nie należy z jednej liczby opisującej lepkość pozorną wyprowadzać automatycznego wniosku o sprężystości lub czasie powrotu.

Poniższe karty nie mają jednostek fizycznych. Definiujemy umowny warunek D, umowną odpowiedź S i iloraz E = S/D dla D > 0. Jest to arytmetyczny odpowiednik relacji, o której mówi terminologia reologiczna, nie rzeczywista lepkość. Jeśli S jest proporcjonalne do D, iloraz E pozostaje stały w porównanych warunkach. Jeśli E maleje przy wzroście D, jest to analogia malejącej lepkości pozornej w modelu. Nie musi oznaczać, że S maleje — może rosnąć mniej niż proporcjonalnie. Nie przyjmujemy uniwersalnej wartości E dla wszystkich warunków, gdy dane temu przeczą.

| Symbol | Znaczenie w zadaniu | Ograniczenie |
|---|---|---|
| D | Indeks warunku | Nie jest rzeczywistą szybkością ścinania |
| S | Liczba odpowiedzi | Nie jest fizycznym naprężeniem |
| E | Iloraz S/D przy D > 0 | Porównanie wymaga zgodności warunków |
| N | Liczba papierowych znaczników w kopercie | Nie jest miarą lepkości |
| Z | Pozostała umowna zmiana po określonym indeksie | Odrębna cecha |
| ? | Brak informacji | Nie wolno podstawiać zera |

Karty powrotu do stanu odniesienia zawierają umowne liczby Z0, Z1, Z2, opisujące pozostałą część modelowej zmiany w kolejnych indeksach. Udział ustąpienia zmiany względem Z0, jeśli Z0 > 0, można policzyć jako (Z0−Zi)/Z0. To miara umowna i odrębna od E. Nie stosujemy jej do rzeczywistych materiałów, osób czy do oceny skuteczności środków leczniczych. Znamy tylko wypisane wartości; nie wyznaczamy mechanizmu ani przebiegu między indeksami. 

![Cztery karty: stały iloraz, malejący iloraz przy rosnącej odpowiedzi, niezależna zmiana powrotu Z i informacja o liczbie N.](../../materialy/9_6_iloraz_i_powrot.svg)

```mermaid
flowchart TD
 D[Warunek D] --> S[Odpowiedź S]
 D --> E[Iloraz E przy dodatnim D]
 S --> E
 N[Liczba znaczników N] --> C[Opis ilości osobno]
 Z[Wartości Z0 Z1 Z2] --> P[Opis pozostałej zmiany osobno]
 E --> W[Porównaj zgodne warunki]
 C --> W
 P --> W
```

Alternatywa: obliczamy E z S i D, opisujemy niezależnie liczbę N i pozostałe zmiany Z. Wspólny raport może zestawić te pola, ale nie może jednego zastąpić drugim. 

## 2. Rozwiązany przykład W

Dwie koperty M i V mają po 10 znaczników, a modelowe odpowiedzi zapisano w tabeli.

| D | S-M | S-V |
|---:|---:|---:|
| 1 | 6 | 8 |
| 2 | 12 | 12 |
| 4 | 24 | 16 |

Ilorazy E-M: 6/1 = 6, 12/2 = 6, 24/4 = 6. W porównanych warunkach są stałe. Ilorazy E-V: 8/1 = 8, 12/2 = 6, 16/4 = 4. E-V maleje, mimo że S-V wzrasta z 8 do 16. Nie są to sprzeczne stwierdzenia, ponieważ w drugim ilorazie wzrasta mianownik. Przy D = 2 koperty są nierozróżnialne według E, ale przy D = 1 V ma większą wartość niż M, a przy D = 4 mniejszą. Nie można zatem opisać porównania jednym zdaniem bez wskazania warunku. Liczba znaczników w obu kopertach jest jednakowa, ale nie przesądza o odpowiedzi modelu.

Dodatkowo karty Z dla M i V mają odpowiednio wartości 8, 6, 4 oraz 8, 2, 0. Udział ustąpienia zmiany od Z0 do Z2: M (8−4)/8 = 0,5, V (8−0)/8 = 1. Przy D=2 E jest takie samo, jednak druga cecha opisana na kartach Z jest różna. Nie stwierdzamy, że któraś koperta jest ogólnie lepsza, ponieważ zadanie nie definiuje celu użytkowego. Nie mamy też podstaw do wnioskowania o przyczynach zmiany. Uważny opis wymienia oddzielnie odpowiedź, warunek, cechę powrotu oraz ilość znaczników.

## 3. Stacja A — proporcjonalność i porównanie warunku

| D | S-A | S-B | S-C |
|---:|---:|---:|---:|
| 1 | 4 | 8 | 2 |
| 2 | 8 | 10 | 8 |
| 4 | 16 | 12 | 32 |

A1. Oblicz wszystkie dziewięć ilorazów E = S/D. Sporządź osobną tabelę i zachowaj wspólne indeksy D.
A2. Która koperta ma stałe E w podanych warunkach? Która ma malejące, a która rosnące? Wskaż konkretne liczby i nie ekstrapoluj poza trzy podane indeksy. 
A3. Porównaj E-A, E-B i E-C przy D=1, a następnie przy D=4. Czy ich kolejność jest taka sama? Uzasadnij.
A4. Kolega stwierdza „w kopercie B odpowiedź maleje przy zwiększeniu D”. Popraw to zdanie, rozróżniając S i E. 
A5. Dla B oblicz iloraz przy D=1 i D=4 oraz nachylenie różnicy odpowiedzi (S4−S1)/(4−1). Czy nachylenie między dwiema wartościami jest tym samym co iloraz S/D? Wyjaśnij różnicę definicji.
A6. Karta C zawiera dodatkowy wiersz D=0, S=0. Czy można przypisać mu E=0? Co odróżnia znaną wartość zera S od nieokreślonego ilorazu? Zapisz poprawną tabelę statusu tego wiersza.

## 4. Stacja B — zgodny warunek i wielkość koperty

| Koperta | N | D | S |
|---|---:|---:|---:|
| M1 | 10 | 1 | 8 |
| M2 | 10 | 4 | 16 |
| M3 | 20 | 4 | 16 |
| M4 | 20 | 2 | 12 |

B1. Oblicz E każdego wiersza. Porównaj M1 i M2: mają tę samą liczbę N, ale odmienne D. Wskaż, czego nie można przypisać zmianie liczby znaczników.
B2. Porównaj M2 i M3, które mają zgodny D i S. Wskaż, jakie wielkości są równe, a jaka zmienia się dwukrotnie. 
B3. Czy M3 i M4 można bezpośrednio porównać jako odpowiedzi w tym samym warunku? Podaj E i warunki, następnie zapisz brakujące dane potrzebne do porównania przy jednym D.
B4. Zespół chce wprowadzić iloraz S/N zamiast E. Oblicz S/N dla wszystkich kart. Zidentyfikuj parę kart o równym E, lecz różnym S/N. Wyjaśnij, dlaczego te miary nie są zamienne.
B5. W osobnym fikcyjnym modelu suma odpowiedzi dwóch jednakowych kopert M2 jest z definicji sumą ich S, natomiast N również się sumuje, D pozostaje równe 4. Oblicz ilorazy S/D i S/N dla sztucznej sumy. Dlaczego nie wolno utożsamiać E pojedynczej koperty z wynikiem sumy bez określenia reguły agregacji? 
B6. Zapisz porównanie M2 i M3 w formacie: tożsamość wiersza, N, D, S, E, granica wniosku. Nie stwierdzaj, że większa liczba N oznacza większą lepkość.

## 5. Stacja C — niezależna cecha powrotu

| Koperta | D | S | Z0 | Z1 | Z2 |
|---|---:|---:|---:|---:|---:|
| P | 2 | 10 | 8 | 4 | 2 |
| Q | 2 | 10 | 8 | 2 | 0 |
| R | 2 | 6 | 8 | 4 | 2 |
| T | 2 | 12 | 4 | 2 | 1 |

C1. Oblicz E i udział ustąpienia zmiany w Z2 dla wszystkich czterech kart. 
C2. Porównaj P i Q. Co jest jednakowe, co różni się, a co pozostaje nieznane? Dlaczego nie możesz przypisać równych wartości Z wszystkim kartom o równym E?
C3. Porównaj P i R. Wskaż, która cecha jest równa, a która nie. Czy inna odpowiedź E oznacza w tym modelu inny udział ustąpienia Z?
C4. Porównaj P i T: bezwzględna pozostała zmiana Z2, bezwzględna ustąpiona część Z0−Z2 i udział względny. Czy wszystkie trzy miary mają takie samo uporządkowanie?
C5. Oblicz udział ustąpienia Z w indeksie 1 i 2 dla Q. Czy znana końcowa wartość Z2 pozwala wyznaczyć każdą niepodaną wartość pomiędzy nimi? Podaj dwa hipotetyczne, jawnie oznaczone opisy między indeksami, które mają te same końcowe wartości.
C6. Karta U ma D=2, S=10, Z0=8, Z1=?, Z2=2. Karta V ma D=2, S=10, Z0=8, Z1=4, Z2=?. Oblicz E obu oraz wskaż, który udział końcowy można obliczyć. Zachowaj nieznane pola.

## 6. Stacja D — ujednolicenie warunków i granice modelu

W dwóch raportach występuje koperta X, której pełny model w kartach opisano jako S=2D w dozwolonych indeksach 1,2,4. Koperta Y ma S=8 dla D=1, S=12 dla D=2 i S=16 dla D=4. Pierwszy raport zawiera X przy D=1 i Y przy D=4. Drugi raport zawiera X przy D=4 i Y przy D=1. Karty Z dla obu kopert nie zostały przekazane. Ilości N w obu są równe 10.

D1. Oblicz E-X i E-Y w pierwszym raporcie. Następnie w drugim. Wyjaśnij, dlaczego odmienne wartości Y w obu raportach są zgodne z tym samym podanym modelem.
D2. Ujednolić porównanie do D=2 na podstawie jawnych kart. Oblicz oba E i zapisz zakres. Czy można jednoznacznie opisać E-Y bez wymienienia D?
D3. Zespół chce wpisać średnią trzech E-Y jako jedną właściwość. Oblicz średnią arytmetyczną i wyjaśnij, dlaczego to tylko podsumowanie trzech określonych warunków, nie stała odpowiedź Y.
D4. Karta D-X2 zmienia tylko oznaczenie E-X na dwukrotnie większą liczbę przez zmienioną konwencję S, natomiast indeks D pozostaje ten sam. Jak zachować porównywalność? Wybierz, czy potrzebne jest mapowanie skali i odniesienia, czy wniosek o zmianie koperty. Uzasadnij.
D5. Wskaż, które informacje o N, E w określonych D i nieznanej Z są dostępne, a czego nie można ustalić o właściwości powrotu. Nie traktuj braku kart Z jako braku odzyskiwania kształtu.
D6. Przygotuj raport końcowy: identyfikatory, warunek, odpowiedź, iloraz, N, status Z i granice wniosku. Nie przedstawiaj liczb jako progów klinicznych lub oceny działania środka.

## 📎 Materiały

[Infografika H5P](../../h5p/9_6_iloraz_i_powrot.h5p) — cztery hotspoty, cztery fazy odkrywania obrazów, autorski GIF 4 klatki po 1,8 sekundy bez pętli i trzy pytania formatywne z informacją zwrotną. Alternatywa tekstowa: tabela symboli, przykład W i cztery stacje. Walidacja statyczna pakietu; nie importowano do Moodle. Bank 12 pytań w question-bank/9_6.gift jest odrębną częścią oceniania.

Źródła zweryfikowane 27.12.2026: IUPAC Gold Book, 5 wyd., 2025, [apparent viscosity](https://goldbook.iupac.org/terms/view/A00420/plain), [shear dependent viscosity](https://goldbook.iupac.org/terms/view/S05634/plain), EN, terminologia CC BY-SA 4.0, własna parafraza. [MIT OCW, Rheology Part 1](https://ocw.mit.edu/courses/12-113-structural-geology-fall-2005/9745ccdbd110770a6ecba977ffe7161c_notes4_rheology.pdf), 2005, EN, idealne zachowanie materiałów, nie model medyczny.

Publiczne multimedia metadane sprawdzone bez odtwarzania i bez potwierdzenia licencji reprodukcji: Indie EN, NPTEL IIT Madras, [Viscoelastic Modelling](https://www.youtube.com/watch?v=0dQwjgJB0a4), 2023; [Viscoelasticity Introduction](https://www.youtube.com/watch?v=lBCuxFK0j_Y), 2020; [Flow Behaviour, Rheology](https://www.youtube.com/watch?v=zoO3JUGGbAg), 2020. Uzupełniają terminologię, ich zakres wykracza poza ten model i nie trzeba ich oglądać. Żadna grafika ani fragment nagrania nie zostały skopiowane.
