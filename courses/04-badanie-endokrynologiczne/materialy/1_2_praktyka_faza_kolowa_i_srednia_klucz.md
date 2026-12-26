# 1.2 — Klucz i rubryka samooceny: faza cyklu i kierunek średni

Wróć do [arkusza](1_2_praktyka_faza_kolowa_i_srednia.md) po samodzielnym wykonaniu stacji. Wszystkie wartości są umownymi jednostkami na matematycznej tarczy. Nie są godzinami, czasem snu, wartościami hormonalnymi lub danymi człowieka.

## Stacja 1. Kierunek i dystans

| Karta | u do przodu | d | δ najkrótszy ze znakiem |
|---|---:|---:|---|
| C, 6→0 | 2 | 2 | +2 |
| D, 0→6 | 6 | 2 | −2 |
| E, 2→6 | 4 | 4 | +4 lub −4, niejednoznaczny |
| F, 3→3 | 0 | 0 | 0 |
| G, 7→2 | 3 | 3 | +3 |

W C różnica liniowa to −6, ale reszta modulo 8 to 2. W D różnica do przodu wynosi 6, czyli najkrótsza droga prowadzi w przeciwnym kierunku o dwa kroki. Dystans jest symetryczny: w C i D ma tę samą wartość. Znak najkrótszego przesunięcia się zmienia. W E obie drogi mają po cztery kroki, więc nie możemy wybrać znaku bez odrębnej konwencji. F opisuje tę samą pozycję tarczy, a niekoniecznie ten sam znacznik pełnego czasu — na przykład pozycja 3 może występować w cyklu 0 lub 1. G prowadzi przez granicę cyklu: 7→0→1→2, czyli trzy kroki. W razie pomyłki wypisz kolejne przejścia, zamiast liczyć liczbę zapisanych węzłów. Różnica do przodu i najkrótszy dystans odpowiadają na różne pytania, więc nie nazywamy obu ogólnie „odstępem” bez doprecyzowania.

## Stacja 2. Pełny czas i faza

| Karta | T1: cykl, faza | T2: cykl, faza | Upływ | Dystans faz |
|---|---|---|---:|---:|
| H | 0,1 | 1,1 | 8 | 0 |
| J | 0,7 | 1,2 | 3 | 3 |
| K | 1,7 | 2,1 | 2 | 2 |
| L | 0,3 | 2,3 | 16 | 0 |

H i L zawierają równe fazy w obrębie swoich dwóch zapisów, lecz upływ wynosi odpowiednio 8 i 16. Nie wolno uznać, że różnica pełnych znaczników wynosi zero. Faza jest resztą modulo 8, numer cyklu informuje o liczbie pełnych obrotów. W J oraz K upływ przypada akurat na najkrótszą drogę kołową, więc wyniki liczbowe są równe. Te przypadki nie dowodzą, że reguły są zamienne. Gdy karta ma tylko dwie pozycje fazy 1, może to oznaczać równe pełne znaczniki albo różnicę wielokrotności ośmiu, zależnie od kolejności i numerów cykli. Poprawny raport: „Fazy są identyczne; pełny odstęp nieustalony bez znaczników cyklu”. Jeżeli znamy tylko różnicę faz, nie możemy przyjąć najkrótszej drogi jako pełnego upływu. W modelu dodatni upływ może zawierać dowolną liczbę pełnych obrotów.

## Stacja 3. Kierunek sumy

| Karta | Średnia etykiet | Suma wektorów | Kierunek średni |
|---|---:|---|---|
| M: 7,1 | 4 | (√2,0) | 0 |
| N: 0,2 | 1 | (1,1) | 1 |
| O: 0,4 | 2 | (0,0) | nieokreślony |
| P: 2,4 | 3 | (−1,1) | 3 |
| Q: 0,2,4,6 | 3 | (0,0) | nieokreślony |

W M poziome składniki sumują się dodatnio, pionowe mają znaki przeciwne; wynik wskazuje pozycję 0. Średnia etykiet 4 nie opisuje skupienia M, bo traktuje końce tarczy jako odległe. W N oraz P obliczenia liniowe dają akurat tę samą pozycję co kierunek wektorowy, ale to własność konkretnych symetrycznych układów, nie uniwersalne prawo. W O dwa przeciwległe punkty znoszą się dokładnie; w Q cztery równomiernie rozłożone również. Wektora zerowego nie przedstawiamy jako strzałki na prawo: faza 0 jest kierunkiem o dodatniej pierwszej składowej, a (0,0) nie ma takiej składowej. Z tego względu nie zastępuj nieokreślonej średniej kierunkowej matematycznym zerem. Jeżeli uczeń policzył w O średnią 2 i uznał ją za kierunek, powinien narysować lub wypisać dwa przeciwległe wektory (1,0) i (−1,0), a następnie wykonać ich dodawanie.

## Stacja 4. Długość rezultantu i geometria zbioru

| Karta | Suma | Długość | n | R̄ | Kierunek |
|---|---|---:|---:|---:|---|
| R | (3,0) | 3 | 3 | 1 | 0 |
| S | (1,0) | 1 | 3 | 1/3 | 0 |
| T | (1,0) | 1 | 3 | 1/3 | 0 |
| W | (0,0) | 0 | 4 | 0 | nieokreślony |

R, S i T mają ten sam kierunek, ale R ma R̄=1, czyli wszystkie wektory zgodne. S i T mają R̄=1/3, choć S zawiera powtórzenie pozycji 0 i przeciwległą 4, podczas gdy T zawiera trzy różne pozycje 0,2,6. Kierunek i R̄ to zwięzłe podsumowania i nie wystarczają do odtworzenia całej kolekcji. Wektor w S ma długość 1, ponieważ z trzech składowych poziomych dwie są dodatnie, jedna ujemna. Nie mylimy liczby obserwacji n z długością sumy. W W znamy cztery punkty, które się dokładnie znoszą, dlatego R̄=0 jest określone, ale średni kierunek nie. Karta bez punktów miałaby n=0 i nie można byłoby użyć dzielenia przez n; to odmienny przypadek. W żadnym z tych przykładów R̄ nie stanowi miary rytmu biologicznego, jakości snu lub wskaźnika ryzyka. Jest umowną wielkością z naszej tarczy.

## Stacja 5. Recenzja raportu

Fikcyjny autor prawidłowo dodał etykiety (7+1)/2=4, jednak przypisał tej średniej niewłaściwe znaczenie. Średnia kołowa oparta na kierunku wektorów jest 0. Od 7 do 1 różnica w rosnącym kierunku wynosi 2, a 6 dotyczy odwrotnej kolejności 1→7. Dystans kołowy obydwu par wynosi 2. Do pełnego upływu potrzeba znaczników z numerami cyklu: przykładowo T1=7, T2=9 daje różnicę 2, a T1=7, T2=17 różnicę 10. Obie pary mają fazy 7,1. Nie można z dostępnych faz ustalić, która para wystąpiła w fikcyjnym modelu Z. Ani wartości faz, ani błąd średniej liniowej nie pozwalają ustalić zaburzenia rytmu osoby. Poprawiony raport: „Fazy 7 i 1 mają dystans kołowy 2 jf i kierunek średni 0 w przyjętym modelu. Pełny odstęp jest nieustalony bez numerów cyklu; fikcyjne dane nie dotyczą stanu zdrowia lub rytmu hormonalnego”. Użycie terminu „wcześniej” wymagałoby zdefiniowania pełnej chronologii lub podpisanego kierunku — w raporcie pozostawiamy zakres matematyczny.

## 📋 Rubryka samodoskonalenia

| Obszar | 0 | 1 | 2 |
|---|---|---|---|
| Konwencja cyklu | Pomieszana | Częściowo jawna | Okres, kierunek, faza i numer cyklu |
| Obliczenie różnicy | Brak | Błąd częściowy | Poprawny u, d i znak/niejednoznaczność |
| Podsumowanie wektorów | Średnia liniowa bez wyjaśnienia | Część rachunku | Poprawny kierunek, R̄ lub brak kierunku |
| Granice | Interpretacja kliniczna | Częściowy zakres | Rozdziela model, chronologię i zdrowie |

Skala 0–2 służy wyłącznie powtórce, nie ocenie uczestnika ani kwalifikacji. Jeśli trudność dotyczy przejścia przez początek, wróć do stacji 1. Jeżeli mylisz fazę z pełnym upływem, wykonaj ponownie stację 2. Przy pomyłce kierunku średniego rozpisz składowe ze znakami. W razie problemu z zerową sumą porównaj W z kartą bez danych. Po poprawce zapisz pierwotną i zmienioną odpowiedź, wskazując przesłankę, którą wcześniej pominięto.

Źródła: [Cornell Statistical Consulting Unit](https://cscu.cornell.edu/wp-content/uploads/circular.pdf) i [Directional Statistics, Wolfram MathWorld](https://mathworld.wolfram.com/DirectionalStatistics.html). Dane i obliczenia to autorski, odrębny model papierowy.
