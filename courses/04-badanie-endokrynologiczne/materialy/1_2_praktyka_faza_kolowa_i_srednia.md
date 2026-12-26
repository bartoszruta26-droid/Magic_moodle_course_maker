# 1.2. Anatomia i fizjologia układu hormonalnego — faza cyklu, różnica kołowa i kierunek średni

## 🎯 Samodzielna praktyka formująca

Pojęcie cyklu pojawia się w nauce o zegarach biologicznych i regulacji czasowej. W encyklopedycznych materiałach NIGMS/NIH [1] rytmy okołodobowe przedstawia się jako zjawiska związane z cyklem dobowym i mechanizmami zegara biologicznego, także w kontekście wydzielania hormonów. W tym ćwiczeniu nie modelujemy działania szyszynki, innych gruczołów ani stanu zdrowia. Uczymy się wyłącznie czytać fazę jako wielkość cykliczną i zrozumieć, dlaczego proste odejmowanie lub średnia arytmetyczna nie zawsze opisują sensowną relację między punktami na okręgu.

Wykorzystamy fikcyjną tarczę oznaczoną liczbami od 0 do 7. Jeden obrót to osiem jednostek fazowych (jf), nie godzin. Żadna wartość na tarczy nie jest pomiarem osoby, czasu snu, wartości hormonalnej, pory pobrania ani biologicznym parametrem. Nie oceniamy rytmu człowieka, nie przeprowadzamy wywiadu, nie zlecamy badań ani nie sugerujemy zmian w trybie życia, leczeniu lub ekspozycji. Wszystkie dane i daty cyklu są umowne. Treść wymaga przeglądu merytorycznego prowadzącego przed wykorzystaniem w rzeczywistym nauczaniu.

Po pracy potrafisz:

- rozróżnić fazę na tarczy od pełnego czasu, który upłynął na osi liniowej;
- obliczyć różnicę w ustalonym kierunku oraz najkrótszy dystans na cyklu;
- odróżnić różnicę nieskierowaną od przesunięcia ze znakiem i uwzględnić niejednoznaczność przeciwległych pozycji;
- wyznaczyć kierunek średni z prostych układów wektorów na okręgu i rozpoznać, kiedy nie ma określonego kierunku;
- wyjaśnić, dlaczego równe fazy średnie mogą opisywać bardzo różne zbiory punktów;
- przedstawić obliczenia bez przypisywania im statusu danych klinicznych.

Przygotuj kartkę, ołówek i prostą tabelę. Wszystkie pozycje są podane w tekście; rysowanie okręgu nie jest konieczne. Pracuj bez pomiarów czasu własnego zachowania, bez gromadzenia danych od innych osób i bez oceniania. Po wykonaniu stacji odczytaj osobny klucz. Rozumowanie formalne jest celem edukacyjnym, nie testem stanu fizjologicznego.

## 📖 Wprowadzenie: oś, okrąg i konwencja znaku

W statystyce wielkości cykliczne mogą być opisywane punktami na okręgu. Materiał Cornell Statistical Consulting Unit [2] omawia zastosowania danych kołowych przy wielkościach, których wartości powtarzają się po pełnym cyklu. Kluczowa jest równoważność końca i początku: liczby 0 i 8 oznaczają tę samą fazę w naszym modelu, mimo że na osi liniowej są różne. Nie oznacza to identycznego momentu, jeżeli znamy również numer cyklu. Pozycja 1 cyklu drugiego nie jest tym samym pełnym czasem co pozycja 1 cyklu pierwszego.

Przyjmijmy standard tarczy: indeks 0 na prawo, 2 na górę, 4 na lewo, 6 na dół. Rosnące indeksy biegną przeciwnie do ruchu wskazówek zegara w rysunku matematycznym. To konwencja modelu, nie sposób zapisu godzin na zegarze ściennym. Nie interpretujemy znaków jako wcześniejszej lub późniejszej pory rzeczywistego dnia.

| Wielkość | Reguła papierowa | Znaczenie |
|---|---|---|
| Faza a | reszta modulo 8 | pozycja na tarczy od 0 do 7 |
| Różnica do przodu u | (b−a) modulo 8 | droga w kierunku rosnących indeksów |
| Dystans kołowy d | min(u, 8−u) | najmniejsza nieskierowana odległość |
| Przesunięcie ze znakiem δ | u, gdy u<4; u−8, gdy u>4 | najkrótszy kierunek, z przyjętą konwencją znaku |
| Średni kierunek | kierunek sumy wektorów jednostkowych | nie średnia arytmetyczna etykiet |

Gdy u=4, dwie najkrótsze drogi mają jednakową długość i przeciwne zwroty: +4 albo −4 jf. Dystans d jest określony, ale najkrótszy podpisany kierunek nie jest jednoznaczny bez dodatkowej konwencji. Nie zamieniaj takiego przypadku na zero. Gdy u=0, dystans wynosi zero i odpowiada tej samej pozycji tarczy. Bez numeru cyklu nie dowodzi to jednoczesności zdarzeń.

Wektor jednostkowy dla fazy 0 to (1,0), 2 to (0,1), 4 to (−1,0), 6 to (0,−1). Dla pozycji między głównymi osiami składowe są odpowiednimi kombinacjami ±√2/2. Na przykład faza 1 ma dwie dodatnie składowe, a faza 7 dodatnią pierwszą i ujemną drugą. Jeśli sumujemy takie dwa wektory, składowe pionowe się znoszą, a poziome sumują dodatnio. Kierunek sumy jest 0. Jest to tzw. średnia kierunkowa oparta na reprezentacji wektorowej. Nie jest to definicja jedynej możliwej statystyki kołowej: istnieją różne metody podsumowań i dlatego wskazujemy przyjętą regułę [2,3].

Rysunek jednego kierunku nie opisuje automatycznie skupienia wektorów. Dwie kolekcje mogą mieć ten sam kierunek sumy, ale różnić się długością wektora średniego. Dla n wektorów jednostkowych długość rezultantu podzielona przez n to wielkość R̄, mieszcząca się od 0 do 1. W naszym arkuszu jest jedynie opisem geometrycznej koncentracji punktów. Gdy wszystkie wektory są zgodne, R̄=1; gdy dokładnie się znoszą, R̄=0 i kierunek sumy nie jest zdefiniowany. Brak kierunku nie oznacza braku danych, jeżeli punkty są znane, a suma jest dokładnie zerowa. R̄ nie jest miarą zdrowia, jakości snu, rytmu hormonalnego ani progiem klinicznym.

## 🗺️ Infografika i schemat decyzji

![Tarcza 8 pozycji: etykiety 7 i 1 blisko 0, najkrótsza różnica ma dwa kroki, wektory pozycji 0 i 4 się znoszą, brak kierunku średniego.](1_2_praktyka_faza_kolowa_i_srednia.svg)

Schemat autorski, idealna tarcza matematyczna bez godzin i bez odniesienia do organizmu.

```mermaid
flowchart TD
 A["Odczytaj okres i konwencję kierunku"] --> B{"Faza czy pełny czas?"}
 B -->|Faza| C["Zredukuj liczby modulo 8"]
 B -->|Pełny czas| D["Zachowaj numer cyklu"]
 C --> E["Policz różnicę do przodu i najkrótszy dystans"]
 E --> F{"Czy pozycje są przeciwległe?"}
 F -->|Tak| G["Znak najkrótszej drogi niejednoznaczny"]
 F -->|Nie| H["Zapisz przesunięcie ze znakiem"]
 D --> I["Nie myl upływu z odległością faz"]
 G --> I
 H --> I
```

Alternatywa: najpierw określa się okres i kierunek; zachowuje numer cyklu przy czasie pełnym, a fazę sprowadza do zakresu 0–7. Następnie oblicza się różnicę i dystans, zapisując niejednoznaczność znaku dla punktów przeciwległych.

## ✍️ Przykład rozwiązany krok po kroku

Fikcyjna karta A zawiera fazy 7 oraz 1. Różnica do przodu od 7 do 1: (1−7) modulo 8 = −6 modulo 8 = 2. Najkrótszy dystans d = min(2, 6) = 2 jf. Podpisane przesunięcie wynosi +2 w naszej konwencji. Od 1 do 7 różnica do przodu wynosi 6, dystans nadal 2, podpisany najkrótszy kierunek −2. Średnia arytmetyczna etykiet (7+1)/2=4, ale 4 leży po przeciwnej stronie tarczy względem skupienia wokół 0. Wektor fazy 7 to (√2/2,−√2/2), fazy 1 to (√2/2,√2/2). Ich suma to (√2,0), zatem kierunek średni jest 0. Długość wektora średniego wynosi √2/2. Nie musimy określać jej zdaniem o zdrowiu: oznacza tylko, że punkty są skupione w dwóch sąsiednich miejscach tarczy.

Karta B zawiera pełne znaczniki T=7 i T=17 jednostek. Fazy nadal wynoszą 7 i 1. Upływ pełnego czasu to 17−7=10, a nie 2. Faza jest powtarzalną etykietą, której dystans nie zachowuje liczby przebytych pełnych cykli. To właśnie powód, dla którego zapis okna czasu i zapis fazy nie mogą być używane zamiennie.

## 🧩 Stacja 1. Różnica i kierunek

| Karta | Początek a | Koniec b |
|---|---:|---:|
| C | 6 | 0 |
| D | 0 | 6 |
| E | 2 | 6 |
| F | 3 | 3 |
| G | 7 | 2 |

1. Dla każdej karty policz u = (b−a) modulo 8 i d = min(u,8−u). Nie używaj zwykłej wartości bezwzględnej bez uwzględnienia cyklu.
2. Ustal δ zgodnie z konwencją. Wskaż kartę, w której znak najkrótszego kierunku nie jest jednoznaczny.
3. Porównaj C i D: co pozostaje równe po zmianie kolejności, a co się zmienia?
4. Opracuj zwięzły podpis do F: jaką informację niesie d=0 i dlaczego nie uprawnia do stwierdzenia, że dwa zdarzenia miały identyczny znacznik pełnego czasu.

Rysując tarczę, idź od a w kierunku rosnących indeksów, licząc przejścia między pozycjami, nie same pozycje. Zapis 6 → 0 obejmuje dwa przejścia: 6→7 i 7→0. Jeśli licznik da trzy, prawdopodobnie zliczyłeś punkt początkowy jako krok. Warto kontrolować oba kierunki niezależnie.

## 🧩 Stacja 2. Faza i pełny czas

W każdym wierszu znamy pełne znaczniki modelu T, mierzone od umownego początku 0. Fazę uzyskujemy jako resztę po dzieleniu przez 8; numer pełnego cyklu to część całkowita T/8.

| Karta | T1 | T2 |
|---|---:|---:|
| H | 1 | 9 |
| J | 7 | 10 |
| K | 15 | 17 |
| L | 3 | 19 |

1. Dla każdego znacznika ustal numer cyklu i fazę. Zachowaj w tabeli oba rodzaje informacji.
2. Dla H–L policz pełny upływ T2−T1 i dystans kołowy faz. Porównaj wyniki.
3. Wskaż dwa wiersze z różnymi pełnymi czasami i równymi fazami. Czy ich upływ czasu jest jednakowy?
4. Przygotuj raport do fikcyjnej karty „faza 1 w obu zapisach, zatem odstęp zero”. Wskaż brak numerów cykli i możliwe różne interpretacje bez wymyślania dat.

Jeśli karta określa tylko fazy, nie przypisuj im automatycznie kolejnych cykli. Możesz liczyć relacje na tarczy, ale nie odtwarzać chronologii. Jeżeli są podane pełne znaczniki, ich różnicę liczymy na osi, a pozycje cyklu opisujemy oddzielnie. Pełne znaczniki w ćwiczeniu nie są zapisami zdarzeń człowieka.

## 🧩 Stacja 3. Kierunek średni z wektorów

| Karta | Kolekcja faz |
|---|---|
| M | 7, 1 |
| N | 0, 2 |
| O | 0, 4 |
| P | 2, 4 |
| Q | 0, 2, 4, 6 |

1. Dla każdej karty zapisz zwykłą średnią arytmetyczną etykiet. Nie przedstawiaj jej jako średniego kierunku.
2. Dla M i N dodaj składowe wektorów i odczytaj kierunek sumy. W M użyj symetrii, w N składowych jednostkowych.
3. Dla O i Q wykonaj sumę wektorów. Wyjaśnij różnicę między określonym środkiem etykiet i nieokreślonym kierunkiem sumy zerowej.
4. Dla P wyznacz kierunek średni i porównaj go z arytmetycznym. Napisz, dlaczego zgodność obu sposobów w tym przykładzie nie upoważnia do zastosowania średniej liniowej w każdym zbiorze cyklicznym.

Wektor o składowych (1,1) wskazuje pozycję 1, (−1,1) wskazuje 3. Długość nie zmienia kierunku. W przypadku (0,0) nie ma strzałki kierunkowej. Nie przypisuj zerowemu wektorowi automatycznie pozycji 0; ta faza reprezentuje kierunek na prawo, a brak kierunku jest odrębnym stanem.

## 🧩 Stacja 4. Ten sam kierunek, różne skupienie

Karta R ma trzy wektory o fazach 0,0,0. S ma trzy wektory 0,0,4. T ma trzy wektory 0,2,6. W ma cztery wektory 0,2,4,6. Wszystkie wektory mają długość 1.

1. Oblicz sumę składowych w każdej karcie, podaj długość rezultantu.
2. Oblicz R̄, dzieląc długość sumy przez n. W S (1,0)+(1,0)+(−1,0) daje wektor (1,0), nie trzy jednostki w prawo.
3. Porównaj R, S i T: czy mają ten sam kierunek średni? Czy R̄ są identyczne? Podaj dwie różne kolekcje o identycznym kierunku i R̄.
4. Dla W zapisz kierunek jako nieokreślony i R̄=0. Rozróżnij ten dokładny rezultat znoszenia znanych wektorów od karty, która w ogóle nie zawiera punktów.

Jeśli wyliczysz R̄ większe niż 1, sprawdź, czy podzieliłeś długość sumy przez liczbę wszystkich wektorów. Nie używaj wykresu do oceny jakiegokolwiek organizmu. W S i T nie da się ustalić całego zestawu z samej pary (kierunek, R̄); pytamy o zachowanie uproszczonego podsumowania i jego granice.

## 🧩 Stacja 5. Recenzja opisu cyklu

Fikcyjna karta Z zawiera fazy 7,1 bez pełnych znaczników. W podsumowaniu autor zapisuje: „średnia faza to 4, różnica między nimi wynosi 6 do przodu, a zatem pełna odstępność wynosi 6 jednostek czasu; to wskazuje, że wystąpiło określone zaburzenie rytmu”.

1. Ustal, która część opisu poprawnie wykonuje średnią etykiet, lecz niewłaściwie ją interpretuje. Oblicz kierunek średni zgodnie z modelem wektorowym.
2. Wyjaśnij, że różnica w rosnącym kierunku od 7 do 1 wynosi 2, a 6 dotyczy odwrotnej kolejności; określ najkrótszy dystans.
3. Wskaż, czego brakuje do obliczenia pełnego upływu. Podaj dwa różne przykłady umownych znaczników całkowitych o fazach 7 i 1.
4. Zredaguj końcowy raport w dwóch zdaniach, zawierający wyniki kołowe, brak danych o pełnym czasie i ograniczenie dotyczące braku związku modelu ze zdrowiem człowieka.

## 🔗 Źródła i materiały wielojęzyczne

1. NIGMS/NIH, [Circadian Rhythms](https://nigms.nih.gov/education/Pages/Circadian-Rhythms), EN, edukacja instytucjonalna, wyłącznie kontekst biologicznej cykliczności.
2. Cornell Statistical Consulting Unit, [Circular Statistics](https://cscu.cornell.edu/wp-content/uploads/circular.pdf), EN, materiał konsultacji statystycznych; cykliczne dane i kierunki.
3. Wolfram MathWorld, [Directional Statistics](https://mathworld.wolfram.com/DirectionalStatistics.html), EN, przegląd matematyczny różnicy między średnią liniową i kierunkową.

| Materiał | Język, wydawca, data | Zastosowanie |
|---|---|---|
| [Tajemnice wewnętrznego zegara](https://wszechnica.org.pl/wyklad/tajemnice-wewnetrznego-zegara-jak-cykl-dobowy-wplywa-na-nasz-mozg/) | PL, dr Magdalena Cieślik, Wszechnica, ok. 2026 | Kontekst naukowy cyklu, nie instrukcja zdrowotna |
| [Genes that Regulate Sleep and Circadian Rhythms](https://www.youtube.com/watch?v=AIB3E70QzEY) | EN, Michael Young, Nobel Prize, publikacja 08.01.2019, wykład w Chinach 2018 | Kontekst historii badań podstawowych |
| [The Molecular Circadian Clock and its Impact on Health and Disease](https://www.youtube.com/watch?v=vu36H9NnV5s) | EN, Fred Turek, OIST, Japonia, publikacja 25.11.2022 | Kontekst międzynarodowych badań zegarów biologicznych; nie wskazówki kliniczne |

Sprawdzono publiczne opisy i adresy 26.12.2026; nagrań nie odtwarzano, napisów ani licencji nie potwierdzono. Nie kopiujemy żadnych nagrań ani grafik. Arkusz zawiera samodzielny polski odpowiednik matematycznej praktyki.

- [Klucz i rubryka samooceny](1_2_praktyka_faza_kolowa_i_srednia_klucz.md)
- [12 pytań samosprawdzenia](1_2_praktyka_faza_kolowa_i_srednia_samosprawdzenie.md)
- [Interaktywny H5P](../h5p/1_2_praktyka_faza_kolowa_i_srednia.h5p) — cztery punkty odkrywania, cztery fazy, jednorazowa animacja, trzy pytania i alternatywa; statycznie zweryfikowany, render Moodle niepotwierdzony.
- Alternatywa: tarcza 0–7, fazy 7 i 1, dystans 2, kierunek średni 0; przeciwległe 0 i 4 — wektory sumują się do zera, brak średniego kierunku.
