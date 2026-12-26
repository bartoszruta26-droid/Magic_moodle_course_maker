# 4.8. Praktyka samodzielna: tor, przemieszczenie i okna papierowego modelu

**Moduł 4 – diagnostyka laboratoryjna w endokrynologii; temat 4.8 – diagnostyka zaburzeń płodności.** Kontekst programu wskazuje, że występują w nim opisy cech i wyników, w tym pojęcie ruchliwości. Ten niezależny, nieoceniany warsztat dotyczy wyłącznie matematycznego odróżnienia długości toru, przemieszczenia na płaszczyźnie i kompletności zapisanych punktów. Nie zastępuje zajęć klinicznych.

⚠️ **Granice:** wszystkie pozycje są współrzędnymi wymyślonych pionków na papierowej planszy, a takty to numery kolejnych kart. Nie jest to opis komórki, próbki biologicznej, człowieka, warunków ruchu, pomiaru laboratoryjnego, urządzenia, parametru medycznego ani sposobu uzyskania takich danych. Nie przeprowadzamy rzeczywistych badań, nie używamy obrazów, mikroskopów ani materiałów biologicznych; nie stosujemy jakiejkolwiek procedury lub klasyfikacji wyniku. Nie wolno wyprowadzać wniosków o płodności, rozpoznaniu, leczeniu lub stanie zdrowia. Nawet poprawne rozwiązanie sprawdza jedynie rozumienie geometrii. Czas przewidywany: 75–90 minut, z dowolnymi przerwami, bez limitu czasu odpowiedzi.

## 1. Fundament matematyczny 📚

W opisie zmiany położenia można zadać różne pytania. Gdzie znajdują się pierwszy i ostatni punkt? Jaką długość ma łamana łącząca wszystkie wskazane punkty? Czy zmieniła się pozycja końcowa względem początkowej? Ile odstępów upłynęło w numeracji kart? Pytania te są niezależne. Jeżeli w fikcyjnym modelu pionek wrócił na pozycję początkową, jego przemieszczenie jest zerowe, chociaż narysowana trajektoria może mieć dodatnią długość. Zapis dwóch końców nie mówi też, co znajduje się pomiędzy nimi. Te różnice występują już w podstawowej mechanice matematycznej, którą tutaj sprowadzamy do własnych rysunków, bez rzeczywistych ruchów i pomiarów.

Źródła pojęć: [OpenStax University Physics, 2.1 Scalars and Vectors](https://openstax.org/books/university-physics-volume-1/pages/2-1-scalars-and-vectors), [3.1 Position, Displacement, and Average Velocity](https://openstax.org/books/university-physics-volume-1/pages/3-1-position-displacement-and-average-velocity) oraz [3.2 Instantaneous Velocity and Speed](https://openstax.org/books/university-physics-volume-1/pages/3-2-instantaneous-velocity-and-speed). Polskie opracowanie tych podstaw znajduje się w [OpenStax, Fizyka dla szkół wyższych, tom 1](https://assets.openstax.org/oscms-prodcms/media/documents/Fizyka_dla_szko%C5%82_wyzszych_Tom_1.pdf) w rozdziale o kinematyce. Nie przenosimy danych ani instrukcji fizycznych do praktyki medycznej. Książki służą wyłącznie uzasadnieniu geometrycznych definicji, nie opisowi standardów medycznych. Jeżeli obliczymy „długość na takt”, jest to wyłącznie umowna cecha zapisu na papierze.

🎯 Cele: odróżnić długość łamanej od wektora między końcami, posługiwać się jednostką modelową, obliczyć sumę odcinków osiowych i przekątną w prostokącie, rozróżnić przemieszczenie z kierunkiem od jego długości, osobno opisać zakres zapisanych punktów i kompletny tor oraz odróżnić zmianę zapisu od zmiany przedmiotu opisu.

### S, K, T i W — cztery pola

| Pole | Co rozpoznajemy? | Nie mówi nam automatycznie |
|---|---|---|
| S – start i koniec | Współrzędne punktu początkowego i końcowego | Długości całego toru |
| K – kolejność kart | Kolejne punkty i numery taktów | Kształtu pomiędzy nieznanymi punktami |
| T – tor | Suma długości znanych odcinków łamanej | Czy koniec jest daleko od początku |
| W – wektor | Różnica współrzędnych końca i początku | Przebiegu toru i długości wszystkich odcinków |

W modelu punkt o współrzędnych (x,y) opisuje miejsce na płaskiej kartce. Osie pozioma (x) i pionowa (y) mają zadany zwrot dodatni. Jeśli start S = (xS,yS), a koniec E = (xE,yE), wektor W = (xE−xS, yE−yS). Jego długość to pierwiastek z sumy kwadratów dwóch składowych. Długość odcinka osiowego wynika z różnicy odpowiedniej współrzędnej. Ogólnie odległość dwóch punktów (x1,y1) i (x2,y2) jest równa pierwiastkowi z [(x2−x1)²+(y2−y1)²]. Wszystkie odległości są umowne i wyrażone w jednostkach planszy, nie rzeczywistej przestrzeni. Długość toru w modelu jest sumą długości kolejnych odcinków. Nie są to dwa wzory na tę samą wielkość.

![Cztery pola: start i koniec, kolejność kart, pełny tor po łamanej i wektor W łączący końce.](../assets/4_8_praktyka_mapa_toru.svg)

*Rycina 1. Schemat własny, neutralne punkty i odcinki na kartce, bez zewnętrznych grafik.*

```mermaid
flowchart TD
 S["📍 S — początek i koniec"] --> W["➡️ W — różnica współrzędnych"]
 K["🗂️ K — kolejne karty"] --> Q["Czy są wszystkie punkty?"]
 Q -->|tak, model łamanej| T["📐 T — suma odcinków"]
 Q -->|nie| B["Jedynie skrócona reprezentacja"]
 T --> R["📝 Oddziel długość od wektora"]
 W --> R
 B --> R
```

**Tekstowy odpowiednik:** Od początku i końca obliczamy wektor. Z kolejnych punktów, gdy są wszystkie, wyznaczamy długość łamanej. Jeżeli ich brakuje, opisujemy jedynie odcinki z zachowanych kart, bez odtwarzania nieznanego przebiegu.

## 2. Przykład rozwiązany krok po kroku

Trzy papierowe sekwencje oznaczono literami A, B i C. Każda zawiera cztery karty z punktami dla taktów 0,1,2,3. Linie między kolejnymi punktami z definicji modelu są prostymi odcinkami.

| Takt | A | B | C |
|---|---|---|---|
| 0 | (0,0) | (0,0) | (0,0) |
| 1 | (3,0) | (3,0) | (4,0) |
| 2 | (3,4) | (0,0) | (0,0) |
| 3 | (0,4) | (0,4) | (0,0) |

A: długości odcinków 3, 4, 3, suma T=10. W=(0,4), długość 4. B: odcinki 3, 3, 4, suma T=10. W=(0,4), długość 4. A i B mają tę samą długość, wektor i liczbę taktów, jednak inne punkty pośrednie. Samo poznanie sumy i końców nie pozwoli odróżnić ich torów. C: odcinki 4, 4, 0, suma T=8. W=(0,0), długość 0. Nie możemy powiedzieć, że w C wszystkie punkty były identyczne; pozycja początkowa i końcowa się zgadzają, ale karta dla taktu 1 jest inna.

Utwórzmy dodatkowe opisy wyłącznie dla umownej numeracji tych kart. A i B mają po trzy odstępy taktów (3−0), więc długość na odstęp wynosi 10/3. C ma 8/3. Wektor na odstęp dla A i B to (0,4/3), dla C (0,0). Jest to iloraz abstrakcyjnych liczb z modelu, nie rzeczywista prędkość. W szczególności nie rozpoznajemy z niej rodzaju czy sprawności ruchu. 

Co się stanie, jeżeli archiwista fikcyjnego zbioru usunie z kopii A karty 1 i 2, zachowując pozycje 0 i 3? Zestaw zachowany ma tylko odcinek łączący (0,0) z (0,4), długość 4. W pełnym A T=10. Zmiana tekstu czy rysunku polega więc na utracie szczegółowości zapisu. Nie jest zmianą pierwotnego toru i nie znaczy, że w modelu wykonano mniej czynności. Bez oryginalnego A nie znamy pełnej sumy; 4 to długość skróconej łamanej, nie pełen przebieg. Gdy zakładamy zwykłą geometrię na płaszczyźnie, długość drogi między końcami daje dolne ograniczenie dla dowolnego ciągłego toru, ale nie mówi, jak długi był ten tor.

Uwaga na liczbę punktów i odstępów. Cztery karty 0–3 wyznaczają trzy odstępy; dwie zachowane karty 0 i 3 mają jeden odcinek zapisu, ale nadal między ich etykietami są trzy odstępy taktów. Nie wolno zastąpić mianownika 3 liczbą zapisanych odcinków 1 i porównywać tych wartości tak, jakby wyrażały tę samą wielkość.

## 3. Pięć niezależnych stacji praktycznych ✍️

Pracuj na abstrakcyjnych współrzędnych i etykietach. Nie wykonuj rzeczywistych obserwacji ruchu, próbek ani materiałów klinicznych. Najpierw zapisuj dane, później działanie i opis zakresu wyniku.

### Stacja A. Ta sama długość, inny wektor

W fikcyjnych sekwencjach A1, A2 i A3 trzy karty w taktach 0,1,2 mają następujące współrzędne:

| Sekwencja | 0 | 1 | 2 |
|---|---|---|---|
| A1 | (0,0) | (3,0) | (3,4) |
| A2 | (0,0) | (3,0) | (3,−4) |
| A3 | (0,0) | (3,0) | (7,0) |

1. Oblicz długości obu odcinków i T w każdej sekwencji.
2. Oblicz wektory W i ich długości. Wskaż sekwencje mające równą długość wektora, ale inny zwrot.
3. Porównaj umowną długość toru na odstęp z długością wektora na odstęp. Zwróć uwagę, co się zgadza, a co zależy od wybranej miary.
4. Zapisz przykład sekwencji A4, która ma ten sam T i tę samą długość W co A3, ale wektor w innym kierunku.
5. Opracuj dwa prawidłowe zdania porównawcze oraz jedno zdanie, które należy odrzucić, np. „A1 i A2 poruszają się w tym samym kierunku, bo mają ten sam T”. Wyjaśnij błąd.

### Stacja B. Powrót do początku i nieruchomy zapis

Fikcyjne B1: (0,0) → (4,0) → (0,0); B2: (0,0) → (0,0) → (0,0); B3: (0,0) → (0,4) → (0,0). Karty oznaczono taktami 0,1,2.

1. Oblicz T i W dla wszystkich trzech.
2. Wyjaśnij, dlaczego samo W=(0,0) nie pozwala wybrać między B1 a B2.
3. Dwa końce zapisano w kopii K bez punktu pośredniego. Podaj długość jej skróconej reprezentacji i wskaż, czego nie możemy dowiedzieć się o pełnych sekwencjach.
4. Zbuduj sekwencję B4 z tym samym początkiem i końcem oraz T=6, wykorzystując trzy karty. Objaśnij, jak uzyskałeś wynik.
5. Wymień dwa minimalne elementy zapisu, których potrzebujesz, aby rozpoznać różnicę między B1 i B3. Nie zaglądaj do rzeczywistych źródeł ruchu; wszystkie informacje są w tabelach.

### Stacja C. Utrata punktów i przekątna

Sekwencja C: takt 0 (0,0), 1 (0,3), 2 (4,3), 3 (4,0). Kopia C′ zachowuje 0,2,3, a kopia C″ tylko 0,3.

1. Oblicz T i W pełnej C; następnie długości łamanych C′ i C″. Użyj twierdzenia Pitagorasa dla odcinka od (0,0) do (4,3).
2. Porównaj liczby kart i etykiety taktów. Czy usunięcie kart zmienia liczbę odstępów między początkiem i końcem?
3. Dla każdej reprezentacji oblicz iloraz jej długości i liczby odstępów taktów. Podaj te wartości jako cechy konkretnego zapisu, nie pełen opis ruchu.
4. Zapisz raport „pierwotny tor jest krótszy”. Czy jest uzasadniony? Popraw go.
5. Jeśli znamy tylko C″, zaproponuj dwie różne hipotetyczne łamane łączące końce, obie inne od C. Podaj ich długości i pokaż, dlaczego nie wolno wybrać żadnej jako rzeczywiście zapisanej.

### Stacja D. Średnia po odcinkach a iloraz całych liczb

Sekwencja D ma karty w taktach 0, 1, 4: (0,0), (3,0), (3,6). Pomiędzy wskazanymi kartami rysujemy odcinki zgodnie z konwencją tego modelu. Nie oznacza to, że znamy zapis pośredni w taktach 2–3.

1. Oblicz długość każdego odcinka łamanej, jego odstęp taktów i stosunek długości do odstępu.
2. Oblicz zwykłą średnią dwóch stosunków oraz stosunek sumy długości do sumy odstępów. Wskaż, czemu się różnią.
3. Porównaj wynik globalny z wartością uzyskaną przez podzielenie sumy przez liczbę zachowanych odcinków (2). Wyjaśnij różne mianowniki.
4. Do kopii dopisano pośrednie karty: 2 (3,2), 3 (3,4), bez zmiany końców. Czy suma długości tej reprezentacji wzrośnie? Uzasadnij.
5. Rozważ inny wariant dopisania: 2 (5,0), 3 (5,6). Porównaj długość łamanej z D. Czy nowa wersja dowodzi, że pierwotna była błędna? Odpowiedz tylko na podstawie reguły fikcyjnego zadania, bez interpretacji rzeczywistego ruchu.

### Stacja E. Zmiana etykiety osi i prezentacji

E1 opisano zgodnie ze standardową orientacją: (1,1) → (5,1) → (5,4). E2 jest kopią tej samej fikcyjnej planszy odbitą wzdłuż osi pionowej — współrzędne x zmieniają znak, y pozostają bez zmian. E3 jest kopią, w której początek rachunku przesunięto o wektor (10,0) — do każdej współrzędnej x dodano 10.

1. Podaj współrzędne E2 i E3.
2. Oblicz długości T i wektory W wszystkich trzech zapisów. Wskaż różnicę między składową a długością.
3. Czy z samej ujemnej składowej x E2 można wnioskować, że przedstawiony model zmienił się? Podaj informację konieczną do porównania.
4. Wymyśl trafny podpis rysunku, który wskazuje, jak zastosowano odbicie i przesunięcie. Nie przypisuj modelowi żadnych rzeczywistych orientacji ciała.
5. Zapisz dwa zdania oddzielające zmianę reprezentacji od zmiany przedmiotu. Jeżeli brak legendy, co wolno stwierdzić z samych liczb?

## 4. H5P i źródła multimedialne

[H5P: mapa toru](../h5p/4_8_praktyka_mapa_toru.h5p) zawiera cztery klikalne pola, cztery etapy ilustracji, jednorazową czterosekundową animację i trzy pytania z feedback. Tekst i statyczna mapa są równoważną alternatywą. Pakiet pozostaje szkicem w repozytorium i wymaga sprawdzenia bibliotek, klawiatury, renderowania oraz importu Moodle; nie jest elementem ocenianym.

Materiały poniżej dotyczą wyłącznie kinematyki elementarnej, nie medycyny. Publiczne tytuły i opisy zweryfikowano 26.12.2026, nie odtwarzano wideo ani nie potwierdzono licencji na reprodukcję; nie kopiujemy grafiki ani dźwięku.

- [Distance and displacement introduction](https://www.youtube.com/watch?v=vQCkYm3v3aA), Khan Academy, 06.07.2017, EN; według opisu rozróżnienie drogi i przemieszczenia na osi.
- [Física | Distancia y desplazamiento](https://www.youtube.com/watch?v=YbA-CpOeot8), WissenSync, 17.03.2018, ES; rozróżnienie wielkości skalarnej i wektorowej.
- [Перемещение. Путь. Видеоурок 8. Физика 7 класс](https://www.youtube.com/watch?v=D23PPp6vqpg), Онлайн-Школа с 1 по 11 класс, 10.02.2022, RU; opis wskazuje kolejność tematów współrzędne, przemieszczenie, droga. Link bez importowania materiałów.

[Klucz do ćwiczeń](4_8_praktyka_tor_wektor_takty_klucz.md) i [samotest 12 pytań](4_8_praktyka_tor_wektor_takty_samotest.md). Najpierw rozwiąż samodzielnie. Nie zapisuj punktów ani rzeczywistych wyników w tym materiale.
