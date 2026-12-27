# 12.4 — Ćwiczenie formujące: wcześniejszy zapis, koniec i długość okna widoczności

Samodzielny nieoceniany materiał do [Badań przesiewowych i wczesnego wykrywania](../12_4_badania_przesiewowe_i_wczesne_wykrywanie.md). Zadanie dotyczy rozumienia błędów interpretacji czasu i doboru obserwacji. Wszystkie przykłady to wymyślona biblioteka papierowych kart wystawowych. Nie opisują osób, chorób, badań, wyników medycznych, progów ani zaleceń. Nie wykonujemy badań przesiewowych i nie podejmujemy żadnych decyzji klinicznych.

## 🎯 Cel

Po pracy z materiałem potrafisz rozróżnić przesunięcie początku mierzonego odstępu od zmiany końcowego zdarzenia, dostrzec, że dłużej widoczne karty mogą być częściej obecne w przekroju, i odróżnić populację wszystkich kart od zbioru kart odnalezionych w określonym momencie. Umiesz zachować nieznany czas końcowy bez udawania pełnego wyniku.

Przygotuj cztery kartki i oś liczbową. Wszystkie liczby odnoszą się do fikcyjnych indeksów regałów, nie rzeczywistego czasu. Rozwiąż cztery stacje, w każdej sześć podzadań. Nie ma oceny punktowej; po własnej próbie wróć do odrębnego klucza. Odpowiedź tekstowa jest równorzędna z rysunkiem.

## 1. Dwie różne pułapki interpretacji

W edukacji o ocenie dowodów spotyka się pojęcie lead-time bias: wcześniejsze wykrycie może przesunąć początek liczenia czasu do zdarzenia końcowego, mimo że samo zakończenie pozostaje niezmienione. Taki wzrost mierzonej długości okresu nie jest sam w sobie dowodem poprawy wyniku. Drugie pojęcie, length bias, opisuje nadreprezentację zjawisk mających dłuższe okno widoczności w zbiorze odnalezionym w danym momencie. National Cancer Institute objaśnia oba mechanizmy jako odrębne przyczyny mylących porównań statystyk. W tym ćwiczeniu nie modelujemy diagnoz ani przebiegu choroby; używamy ich wyłącznie jako podstawy metodologicznej do fikcyjnych kart.

Nie mylmy długości okna z długością całego istnienia. Kartka mogła powstać wcześniej, lecz pozostawać widoczna dopiero od momentu umieszczenia na wystawie. Z kolei zaczęcie dokumentowania widocznej kartki nie powoduje automatycznie wydłużenia jej pobytu na wystawie. W modelu ze stałym końcem oba okresy tylko arytmetycznie się różnią.

| Oznaczenie | Znaczenie |
|---|---|
| P | Powstanie obiektu papierowego |
| V | Pierwsza pozycja widoczności na regale |
| R | Pozycja rejestracji przez obserwatora |
| K | Pozycja zakończenia widoczności |
| K−R | Odstęp od rejestracji do końca |
| K−V | Długość całego okna widoczności |
| ? | Informacja nieznana; nie oznacza zera |

W modelu stosujemy przedziały półotwarte [V,K): kartka jest widoczna w indeksach od V włącznie do K z wyłączeniem. Dla całkowitych indeksów długość równa się K−V. Przykład [2,5) zawiera pozycje 2, 3, 4. Jeżeli obserwator wybiera losowo jedną pozycję z pełnego ustalonego okna z jednakowym prawdopodobieństwem, to obiekt widoczny przez więcej pozycji ma więcej okazji pojawienia się w takim przekroju. To celowo prosty model wyboru, nie zalecenie dotyczące częstości obserwacji medycznych.

![Dwa zapisy o tym samym końcu lecz innych początkach oraz dwa okna różnej długości.](12_4_praktyka_poczatek_i_okno.svg)

```mermaid
flowchart TD
 A[Wszystkie fikcyjne karty] --> B[Okna widoczności V-K]
 B --> C[Wybrany indeks przekroju]
 C --> D[Karty obecne w przekroju]
 B --> E[Moment rejestracji R]
 E --> F[Odstęp K minus R]
 F --> G[Sprawdź czy koniec K się zmienił]
 D --> H[Porównaj z pełnym zbiorem kart]
```

Alternatywa: najpierw ustalamy okna wszystkich kart; przekrój tworzy podzbiór obecny w wybranym indeksie, a okres od rejestracji do końca zależy od momentu rejestracji. Obie analizy wymagają innego odniesienia.

## 2. Rozwiązany przykład W

Karta W ma P = 0, V = 2, K = 12. W wariancie pierwszym R1 = 8, w wariancie drugim R2 = 4. Pierwszy zapis ma K−R1 = 4 jednostki, drugi K−R2 = 8. Okno widoczności K−V = 10 w obu przypadkach, a całe istnienie do wskazanego końca K−P = 12. Zwiększenie odstępu od zapisu wynika z różnicy R1−R2 = 4, nie z przesunięcia K. W tym ściśle zadanym przykładzie koniec pozostaje taki sam, więc nie możemy stwierdzić, że wcześniej wpisana karta miała dłuższy pobyt.

Druga część przykładu: L jest widoczna w [0,8), S w [0,2). Wybieramy jedną spośród pozycji 0–7 z jednakowym prawdopodobieństwem. L występuje w ośmiu przekrojach, S w dwóch. Obie są po jednym obiekcie w pełnym katalogu. Zliczając pary (obiekt, indeks widoczności) otrzymujemy 8 dla L i 2 dla S: udział L w tych parach wynosi 8/10 = 0,8, lecz udział L w zbiorze odrębnych obiektów 1/2 = 0,5. Przy pojedynczym równomiernie wybranym indeksie prawdopodobieństwo obecności L wynosi 8/8 = 1, S 2/8 = 0,25. Nie utożsamiamy prawdopodobieństwa obecności z udziałem par. W pierwszych dwóch przekrojach będą obecne obie kartki, w pozostałych tylko L.

Tych dwóch pułapek nie wolno połączyć w jedną: zmiana R w przykładzie W zachowuje K, V i tożsamość obiektu; selekcja przekrojowa w przykładzie L/S zmienia skład zbioru, ponieważ karty mają różne okna. Obie mogą wystąpić równocześnie, ale wymagają odrębnych obliczeń i uzasadnień.

## 3. 🧩 Stacja A — wcześniej zarejestrowano, ten sam koniec

Karty X i Y zostały opisane w dwóch wariantach fikcyjnego katalogu. Stan obiektu nie zmienia się między wariantami, chyba że podano inaczej.

| Karta | P | V | R1 | R2 | K |
|---|---:|---:|---:|---:|---:|
| X | 0 | 1 | 6 | 3 | 10 |
| Y | 2 | 4 | 9 | 5 | 12 |

A1. Oblicz K−R1, K−R2, K−V i K−P dla X. Wskaż, które wielkości zależą od wariantu rejestracji, a które nie.
A2. Powtórz rachunek dla Y. Porównaj zmianę odstępu od rejestracji X i Y. Czy można z tego wywnioskować, że jeden obiekt zakończył widoczność później w wariancie 2 niż w wariancie 1?
A3. Oblicz średnią K−R1 i K−R2 dla pary X, Y, a następnie średnią K. Uzasadnij, dlaczego wzrost pierwszej średniej nie dowodzi zmiany drugiej.
A4. Alternatywny wariant X2 ma P = 0, V = 1, R = 3, K = 13. Porównaj go z X przy R1. Rozłóż różnicę odstępów K−R na część wynikającą ze zmiany początku R i część wynikającą ze zmiany końca K.
A5. Karta Z ma R = 3 i K = ?, a katalog jest obserwowany do indeksu 8 włącznie; wiemy, że Z jest widoczna w indeksie 8. Co można powiedzieć o odstępie, a czego nie? Nie wpisuj K = 8 jako zdarzenia końcowego tylko dlatego, że zakończył się dokument.
A6. Sporządź podpis raportu porównującego X i Y w dwóch wariantach: wskaż identyczność obiektów, zmieniony początek, niezmieniony koniec i ograniczenie wniosku. Przygotuj drugi podpis wariantu X2, który uwzględnia rzeczywistą zmianę K w modelu.

## 4. Stacja B — przekroje i długość okien

Fikcyjna wystawa obejmuje indeksy 0–7. Pełny katalog ma cztery różne identyfikatory.

| Karta | Okno |
|---|---|
| A | [0,2) |
| B | [2,4) |
| C | [0,8) |
| D | [3,7) |

B1. Wypisz pozycje widoczności każdej kartki i oblicz jej długość okna. Ile różnych obiektów znajduje się w katalogu, a ile par (obiekt, indeks widoczności) w sumie?
B2. Wypisz obiekty obecne w przekrojach 0, 3, 5 i 7. Dlaczego brak A w przekroju 5 nie dowodzi, że A nigdy nie było w katalogu?
B3. Oblicz udział każdej kartki w zbiorze odrębnych obiektów oraz w pełnym zbiorze par. Wskaż, które mają większy udział w parach niż w katalogu i dlaczego.
B4. Jeżeli wybieramy jeden indeks równomiernie spośród 0–7, oblicz prawdopodobieństwo obecności każdej kartki. Porównaj te wartości z udziałami w parach. Czy suma tych prawdopodobieństw musi wynosić 1? 
B5. W innym wariancie katalogowania pomija się indeksy 0–3, a wybiera tylko jeden z 4–7 z jednakowym prawdopodobieństwem. Oblicz prawdopodobieństwa widoczności przy tej regule. Wyjaśnij zmianę bez stwierdzania, że zmieniły się kartki.
B6. Przedstaw tekstową notatkę dla osoby, która nie widzi diagramu: odrębne obiekty i pary, wybrane okno, reguła losowania, rozróżnienie obu mianowników. Nie stosuj samego koloru.

## 5. Stacja C — dwie grupy i niewłaściwy mianownik

Katalog ma dwie klasy kart. Klasa K posiada cztery obiekty widoczne dokładnie przez 2 pozycje każdy, a klasa D cztery obiekty przez 6 pozycji każdy. Wszystkie okna mieszczą się w 0–7. Znamy długości, ale nie znamy konkretnych początków. Rozpatrujemy tylko liczbę par oraz obecność w jednym równomiernie wybranym indeksie; nie wyznaczamy konkretnego przekroju bez początków.

C1. Oblicz liczbę unikalnych kart w każdej klasie i liczbę par (obiekt, indeks) dla każdej klasy. Porównaj udział klasy D w obu zbiorach.
C2. Oblicz spodziewaną liczbę kart każdej klasy obecnych w równomiernie losowym indeksie. Wykorzystaj sumę prawdopodobieństw obecności poszczególnych obiektów. Porównaj wynik z liczbą kart w katalogu.
C3. Czy można stwierdzić, że dokładnie spodziewana liczba kart klasy D znajduje się w każdym przekroju? Podaj uzasadnienie i dwa możliwe rozmieszczenia początków okien, zgodne z długościami, które dają inny wynik w indeksie 0.
C4. Oblicz średnią długość okna ważoną odrębnymi obiektami i średnią ważoną parami. W drugim rachunku każda para dziedziczy pełną długość okna swojego obiektu. Wyjaśnij, dlaczego te miary odpowiadają na inne pytania.
C5. Załóż teraz, że oba typy okien mają długość 4. Powtórz rachunek udziałów i porównaj średnie. Czy w tym wariancie różnice wynikające z długości pozostają?
C6. Przygotuj krótkie, poprawne zdanie o tym, że dłuższe okno zwiększa liczbę okazji pojawienia się w przekroju przy przyjętej regule. Nie twierdź, że liczba kart długich w pełnym katalogu jest większa.

## 6. Stacja D — obie pułapki w raporcie

Katalog D0 obejmuje cztery odrębne kartki: A i B mają okna [1,5), C i D okna [1,9). Wszystkie powstały w 0. Wariant rejestracji R1 = 4 dla każdej. Wariant R2 = 2 dla każdej. Zespół pierwszego raportu liczy K−R1 dla pełnego katalogu. Zespół drugiego raportu wybiera tylko karty widoczne w indeksie 6 i liczy K−R2 na tym podzbiorze. Oba zestawy są fikcyjne.

D1. Wypisz K−R1 dla czterech kart i oblicz średnią pełnego katalogu. Wskaż mianownik.
D2. Powtórz obliczenia dla R2 w pełnym katalogu. Ile wynosi różnica względem D1? Czy którekolwiek K uległo zmianie?
D3. Wypisz karty obecne w przekroju 6. Oblicz ich średnią K−R1 i średnią K−R2. Porównaj różnice wewnątrz tego samego podzbioru z różnicą między podzbiorem i pełnym katalogiem przy tej samej wersji R.
D4. Rozłóż różnicę między raportem drugim i pierwszym na dwie części: najpierw zmień R w pełnym katalogu, następnie zmień zbiór na przekrój w tej samej wersji R2. Sprawdź sumę składników. Czy zmiana średniej K−R dowodzi zmiany końcowych zdarzeń wszystkich kart?
D5. Zespół otrzymuje kopię karty C w innym formacie, ale z tym samym identyfikatorem i pełnym zapisem. Czy należy zwiększyć mianownik odrębnych obiektów? Jak oznaczyć kopię bez utraty wiedzy o dwóch egzemplarzach?
D6. Sporządź poprawioną notatkę porównującą oba raporty. Podaj wyniki, oba mechanizmy różnicy, wspólny koniec na poziomie każdego obiektu i brak podstawy do oceny realnych wyników zdrowotnych. Wyraźnie zaznacz, że są to karty biblioteczne.

## 📎 Materiały

[Klucz i samoocena](12_4_praktyka_poczatek_i_okno_klucz.md) · [12 pytań samosprawdzenia](12_4_praktyka_poczatek_i_okno_samosprawdzenie.gift) · [Interaktywna infografika H5P](../h5p/12_4_praktyka_poczatek_i_okno.h5p).

Pakiet ma cztery punkty informacyjne, cztery fazy odkrywania, autorski GIF 4 klatki po 1,8 sekundy bez pętli oraz trzy pytania formatywne z informacją zwrotną. Alternatywa: tabele i przykład W powyżej. Walidacja struktury i grafiki statyczna, bez importu i renderu Moodle.

Źródła zweryfikowane 27.12.2026: [NCI, What Cancer Screening Statistics Really Tell Us](https://www.cancer.gov/about-cancer/screening/research/what-screening-statistics-mean), EN, rozróżnia oba mechanizmy. [NCI, Cancer Screening Overview PDQ](https://www.cancer.gov/about-cancer/screening/hp-screening-overview-pdq), EN, zakres interpretacji statystyk. Nie wykorzystujemy klinicznych przykładów ani zaleceń — tylko teoretyczne rozróżnienie.

Publiczne multimedia, wyłącznie linki, metadane bez odtworzenia i potwierdzonych praw reprodukcji: EN, Testing Treatments Interactive, Gilbert Welch, ok. 2015: [Understanding lead-time bias](https://en.testingtreatments.org/lead-time-bias/), dziesięciominutowy materiał; dostępne również portale [RU](https://ru.testingtreatments.org/lead-time-bias/) i [JP](https://jp.testingtreatments.org/lead-time-bias/), opis materiału widoczny w EN, wersji językowej samego filmu nie potwierdzono. EN, Matt Warden, ok. 2021: [Screening Bias Explained](https://www.youtube.com/watch?v=BtvWMRUALeg), metadane tutorialu. EN, autor kanału niepotwierdzony, ok. 2022: [Biases in Disease Screening](https://www.youtube.com/watch?v=xMUPt3aVdi4). Te ostatnie są materiałami pomocniczymi i nie stanowią norm klinicznych. Nie wymagamy oglądania. 
