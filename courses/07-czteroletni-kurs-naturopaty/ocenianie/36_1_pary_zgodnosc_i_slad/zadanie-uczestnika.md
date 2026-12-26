# 36.1 • Zadanie oceniane: pary, zgodność i ślad powiązania 🧩

**Czteroletni kurs naturopaty, semestr III, moduł 36.** Powiązanie: [lekcja 36.1 – ocena wiarygodności pomiaru](../../36_1_diagnostyka_biofizyczna_psychofizjologiczna_i_komplementarna.md). Opracowanie dydaktyczne do recenzji, nie instrukcja pomiarów fizjologicznych, diagnozowania ani pracy z aparaturą. Wszystkie liczby odnoszą się do zdobionych papierowych kart z wymyślonej gry liczbowej. Nie są wynikami biologicznymi, wartościami referencyjnymi ani parametrami rzeczywistego sprzętu.

## Cele i przebieg

Czas: 145 minut, z czego 15 minut wprowadzenia, 15 minut rozwiązania przykładu, 105 minut pracy samodzielnej w czterech stanowiskach (25, 30, 25, 25), 10 minut podsumowania. Można wykonać zadanie bez komputera. Uczestnik potrzebuje papieru w kratkę, ołówka oraz tabel. Karty są fikcyjne i nie przypominają prawdziwej dokumentacji; nie zbieramy danych ludzi, nie kontaktujemy się z osobami z zewnątrz i nie wykonujemy żadnych rzeczywistych pomiarów.

Po zakończeniu użytkownik rozpoznaje różnicę między osobnymi rozkładami wartości a ich powiązaniami parami, umie odmówić odtworzenia zależności z samej listy uporządkowanych liczb, odróżnia podobny kierunek zmian od identyczności wartości, zauważa znaczenie brakujących identyfikatorów oraz poprawnie dokumentuje zmianę po odzyskaniu klucza. Ostateczny wniosek ma zawierać jednostkę gry, liczebność par i źródło ich powiązania. Ten warsztat rozwija kompetencje analizy informacji, a nie kwalifikowanie kogokolwiek do badań albo świadczeń.

## 1. Fundament: liczby mogą być te same, ale ich relacja inna

W metrologii pojęcia dokładności, precyzji i odtwarzalności dotyczą różnych cech wyniku i warunków jego uzyskania. Podręczniki NIST omawiają konieczność rozróżnienia tych pojęć oraz znaczenie udokumentowanego odniesienia do źródła. W tym zadaniu ograniczamy się do abstrakcyjnej relacji między dwiema liczbami zapisanymi na kartach. Nie stosujemy procedur metrologicznych do rzeczywistych przyrządów. Żadne obliczenie nie pozwala wnioskować o stanie organizmu.

W zbiorze dwóch list osobna średnia każdej listy nie mówi, które obserwacje odpowiadają sobie nawzajem. Jeżeli obok zapisano tę samą liczbę w obu zestawach, może to oznaczać identyczną liczbę na jednej karcie, ale może też pochodzić z dwóch różnych kart. Powiązanie można uzasadnić tylko przez informację, która określa tożsamość pary w danym modelu. Kolor, położenie w uporządkowanym wydruku lub podobna liczba nie stanowią takiego dowodu. Tożsamość i wynik porównania są odrębnymi pytaniami.

Różnica podpisana jako D = Y − X jest przydatną cechą pary w grze, jeżeli oba pola mają wspólną jednostkę umowną. Znak rozróżnia, czy wartość Y jest większa czy mniejsza od X. Wartość bezwzględna nie wskazuje kierunku. Średnia różnica może wynosić zero zarówno wtedy, gdy wszystkie pary są równe, jak i wtedy, gdy dodatnie i ujemne różnice się równoważą. Należy więc wiedzieć, czy wniosek dotyczy średniego przesunięcia, podobieństwa porządku, czy wartości poszczególnych par.

Korelacja liniowa, o której można poczytać we wprowadzeniu Khan Academy, opisuje rodzaj współzmienności. Dwie listy uporządkowane w tej samej kolejności mogą mieć dodatnią zależność, nawet jeśli ich wartości różnią się stale o kilka umownych żetonów. W tej pracowni nie potrzebujemy liczyć współczynnika korelacji; wystarczy odtworzyć pary, narysować wykres punktowy i rozróżnić chmurę punktów od prostej równości Y = X.

## 2. Przykład rozwiązany 📐

Cztery karty mają wartości X kolejno 1, 2, 3, 4. Wydruk Y zawiera tę samą listę 1, 2, 3, 4, ale nie ma identyfikatorów. Rozpatrz dwie możliwości uporządkowania par, bez rozstrzygania, która jest prawdziwa:

| Karta | X | Y w modelu A | Y w modelu B |
|---|---:|---:|---:|
| P1 | 1 | 1 | 4 |
| P2 | 2 | 2 | 3 |
| P3 | 3 | 3 | 2 |
| P4 | 4 | 4 | 1 |

Obie listy mają średnią 2,5 niezależnie od modelu, a średnia różnica wynosi zero. W modelu A różnice to 0,0,0,0, a średnia bezwzględna różnica wynosi zero. W modelu B różnice to 3,1,−1,−3; średnia bezwzględna różnica wynosi (3+1+1+3)/4=2. Wykres A leży na rosnącej prostej równości, B na opadającej prostej. Obie możliwości są zgodne z samymi rozkładami. Wobec utraty klucza nie wiemy, czy rzeczywiste pary przypominają A, B, czy inny układ. Nie wystarczy wybrać porządku, który wydaje się naturalny.

![Mapa czterech warstw informacji o parach](../../assets/36_1_pary_zgodnosc_i_slad.svg)

*Rysunek 1. Oryginalny schemat dydaktyczny: osobne listy, tożsamość pary, odmienność od równości i korekta. Nie przedstawia danych fizjologicznych.*

```mermaid
flowchart LR
 A["Osobne listy X i Y"] --> B["Czy istnieje klucz par?"]
 B -->|Tak| C["Pary z identyfikatorami"]
 B -->|Nie| D["Wnioski jedynie o listach i możliwościach"]
 C --> E["Różnica i kierunek osobno"]
 D --> F["Nie imputuj klucza"]
 E --> G["Zapis wersji i źródła"]
 F --> G
```

Alternatywa tekstowa: jeżeli istnieje potwierdzony klucz, rekonstruujemy pary i odrębnie opisujemy różnicę oraz kierunek. Jeśli go nie ma, możemy opisywać osobne listy i możliwe układy, lecz nie wolno uznać domyślnego połączenia za udokumentowane. Na końcu zapisujemy wersję źródła i ograniczenie.

## 3. Stanowisko A — trzy możliwe parowania, 25 minut

Koperta X zawiera sześć kart z identyfikatorami. Koperta Y zawiera sześć odrębnych żetonów, których etykiety są chwilowo zakryte. Liczby Y występują w zbiorze 2,4,6,8,10,12. Żaden żeton nie jest kopią. Każda karta X musi otrzymać dokładnie jeden żeton; nie wiemy który.

| Karta | X | Możliwość Y1 | Możliwość Y2 | Możliwość Y3 |
|---|---:|---:|---:|---:|
| A1 | 2 | 2 | 12 | 4 |
| A2 | 4 | 4 | 10 | 2 |
| A3 | 6 | 6 | 8 | 8 |
| A4 | 8 | 8 | 6 | 6 |
| A5 | 10 | 10 | 4 | 12 |
| A6 | 12 | 12 | 2 | 10 |

1. Sprawdź, czy każda kolumna Y jest prawidłowym wykorzystaniem sześciu żetonów. Oblicz średnie X i Y w każdej możliwości. Zapisz liczebność i jednostkę umowną.
2. Dla każdej możliwości oblicz sześć różnic ze znakiem i bez znaku, średnią różnicę i średnią bezwzględną różnicę. Zaznacz liczbę par dokładnie równych.
3. Narysuj trzy wykresy na osobnych kartkach. Nanieś te same osie od 0 do 12. W każdym zaznacz linię równości. Zapisz, gdzie leżą punkty względem linii. Nie potrzebujesz obliczać współczynnika korelacji.
4. Redaktor wybiera Y1, ponieważ średnie są identyczne i linia wygląda elegancko. Napisz, dlaczego jego wniosek zależy od niepotwierdzonego wyboru. Wskaż, jakie informacje mogłyby rozstrzygnąć, ile par naprawdę jest równych.

Oddaj jedną tabelę porównawczą trzech możliwości i trzy krótkie opisy. Nie nazywaj możliwości Y2 błędem źródła tylko dlatego, że liczby nie tworzą prostej równości. Jest ona prawidłową kombinacją żetonów, a nie potwierdzonym faktem. Nie wybieraj połączenia według najniższej różnicy.

## 4. Stanowisko B — zgodność i kierunek, 30 minut

Tym razem klucz tożsamości jest dostępny. W każdej kolumnie B, C i D wartości pochodzą z sześciu kart o tych samych identyfikatorach. Pole R jest umownym odniesieniem gry, a nie standardem rzeczywistego pomiaru.

| Karta | R | B | C | D |
|---|---:|---:|---:|---:|
| T1 | 1 | 4 | 1 | 6 |
| T2 | 2 | 5 | 2 | 5 |
| T3 | 3 | 6 | 3 | 4 |
| T4 | 4 | 7 | 4 | 3 |
| T5 | 5 | 8 | 5 | 2 |
| T6 | 6 | 9 | 6 | 1 |

1. Narysuj wykresy R względem B, C i D. Które zestawy rosną wraz z R, który maleje? Czy rosnąca zależność dowodzi równości? Napisz zdanie odróżniające te dwie własności.
2. Oblicz różnice B−R, C−R oraz D−R; dla każdej kolumny podaj średnią różnicę, średnią bezwzględną i liczbę par równych. Wyjaśnij, dlaczego nie wolno na podstawie średniej różnicy uznać C i D za jednakowo zgodne.
3. W dodatkowej grze otrzymujesz zbiór E: 1,3,2,5,4,6 przypisany kolejno do T1–T6. Porównaj E z C. Czy równość wartości skrajnych wystarcza do stwierdzenia, że pozostałe pary są identyczne? Podaj liczbę równych i średnią bezwzględną różnicę.
4. Redaktor proponuje przedstawić B jako idealne dopasowanie, bo wszystkie wartości biegną równolegle. Przygotuj zdanie, które zachowuje prawdziwą informację o kierunku, ale ostrzega przed myleniem jej z równością. Wyjaśnij także, dlaczego nie obliczamy żadnego rzeczywistego progu zgodności.

W pracowni nie ma celów optymalizacyjnych dotyczących aparatury. Umowne litery nie reprezentują metod medycznych. Wykresy są wyłącznie dowodem matematycznym dotyczącym konkretnej tabeli.

## 5. Stanowisko C — niepełne klucze i odzyskanie tożsamości, 25 minut

Sześć kart X i sześć żetonów Y istnieje. Tym razem archiwum potwierdziło trzy pary; pozostałe Y mają zakryte identyfikatory. Liczby pozostające do przypisania to 3,5,7. X i Y mają wspólną jednostkę w obrębie gry.

| Karta | X | Y potwierdzone |
|---|---:|---:|
| K1 | 1 | 1 |
| K2 | 3 | U |
| K3 | 5 | 5 |
| K4 | 7 | U |
| K5 | 9 | 9 |
| K6 | 11 | U |

1. Wśród potwierdzonych par policz liczbę równych i mianownik. Oddziel liczbę sześciu kart od liczby trzech znanych połączeń.
2. Zbadaj wszystkie możliwości przypisania trzech pozostałych liczb do kart K2, K4 i K6. Wypisz sześć permutacji Y w tej kolejności. Dla każdej policz liczbę dodatkowych równych par i bezwzględną sumę różnic. Ustal możliwe wartości minimalne/maksymalne dla liczby równych par ogółem.
3. W t2 archiwum potwierdza K2=7 i K4=3, a K6 odnosi się do pozostałego żetonu. Zapisz wersję v2. Oblicz liczbę równych i bezwzględną średnią różnicę wszystkich sześciu par. Nie porównuj tych liczb z żadnym progiem. Opisz, jak zmieniła się wiedza o parach.
4. W t3 przychodzi wiadomość „K2=3, K6=5”, lecz nie wiadomo, czy jest korektą starszej karty, czy pomyłką w opisie. Przy założeniu jednorazowego wykorzystania każdego żetonu zestaw ją z wcześniejszą kartą. Nie traktuj jej jako potwierdzonej wersji; opracuj pytanie, które pozwoliłoby ustalić pochodzenie i kompletność zapisu.

Oddaj tabelę możliwości oraz kartę v1 i v2. „U” oznacza brak potwierdzonego klucza w określonej chwili, a nie brak wartości Y jako takiej. Nie wolno zastępować go zerem.

## 6. Stanowisko D — redakcja wniosku, 25 minut

Materiały reklamowe fikcyjnej gry zawierają cztery zdania: „W A średnie są równe, więc każda karta ma równą parę”; „W B linia jest rosnąca, zatem wartości są identyczne”; „W C v1 mierzono tylko trzy karty”; „W C wynik zmienił się po przypisaniu klucza, zatem liczby na kartach się zmieniły”.

W tabeli przygotuj własne odpowiedzi: twierdzenie, źródło kontrprzykładu, wynik liczbowy, ograniczenie, poprawiony zapis. Odwołaj się do konkretnej tabeli oraz wersji. Na końcu stwórz dwie krótkie notatki dla odrębnych odbiorców: redaktora katalogu i osoby uczącej się odczytu wykresów. Pierwsza ma zawierać ślad pochodzenia i stan rozstrzygnięcia klucza, druga ma posługiwać się prostym przykładem dwupunktowym, pokazującym linię rosnącą poza linią równości.

Nie wymagamy języka statystycznego na poziomie akademickim w notatce dla początkującego. Wymagamy, aby uproszczenie nie zmieniało znaczenia. Samo stwierdzenie „tak wygląda wykres” nie jest uzasadnieniem, jeśli brakuje osi i informacji o tym, co jest parą. Nie wolno nazywać żadnego wyniku oceną zdrowotną.

## 7. Multimedia i samokontrola

Źródła terminologiczne: [NIST: Measurement Uncertainty](https://www.nist.gov/itl/sed/topic-areas/measurement-uncertainty), [NIST TN1297: Terminology](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-d1-terminology). Są to źródła na temat metrologii, nie regulaminy gry. Zadania nie stosują rzeczywistych metod pomiarowych.

Publiczne multimedia (sprawdzono metadane 26.12.2026, nie odtwarzano nagrań, linki bez kopiowania):
- [Konstruowanie wykresu punktowego](https://www.youtube.com/watch?v=NmwbVArH-Uw), KhanAcademyPoPolsku, Krzysztof Kwiecień, PL, 29.08.2017, CC BY-NC-SA według opisu, tylko link.
- [Representing Correlation in Scatterplots, Video 3](https://www.youtube.com/watch?v=KA819TPn77k), KhanAcademyRussian, RU, 08.04.2019, dubbing, licencja niepotwierdzona, tylko link. Porównaj kierunki wykresów, nie wartości z zadania.
- [Kierunek na wykresach rozrzutu](https://pl.khanacademy.org/math/ap-statistics/bivariate-data-ap/scatterplots-correlation/v/scatter-plot-interpreting), Sal Khan/Khan Academy, PL, data niepotwierdzona, CC BY-NC-SA według strony, tylko link.
- [Chyby teploměru](https://edu.ceskatelevize.cz/video/16033-chyby-teplomeru), Česká televize, CZ, data niepotwierdzona, licencja niepotwierdzona; pokazuje odrębność warunków i wskazania na przykładzie pogody, nie zastosowań medycznych.

[Pakiet H5P](../../h5p/36_1_cztery_etapy_parowania.h5p) zawiera cztery hotspoty, cztery stopniowo odsłaniane plansze, opcjonalny GIF czterofazowy jednokrotnego przebiegu (0,8 s na fazę), trzy pytania i informacje zwrotne. Struktura zweryfikowana; bez testu Moodle. Alternatywa tekstowa: lista to rozkład liczb; para wymaga klucza; kierunek rosnący nie oznacza równości; korekta zmienia stan wiedzy. Zadania są rozwiązywalne bez urządzenia i bez animacji.
