# 🧩 9.1 — Bariera lokalna, szczyt profilu i zmiana końcowa

**Samodzielna praktyka formująca, nieoceniana.** Semestr I, biochemia medyczna. Cel: odróżnić różnicę między stanem końcowym i początkowym od wysokości bariery na poszczególnych etapach fikcyjnego profilu, uwzględnić poziom odniesienia oraz wyjaśnić ograniczenia wnioskowania z niekompletnego diagramu.

Wszystkie wartości są wymyślonymi liczbami na papierowych planszach. Nie odpowiadają substancjom chemicznym, energii rzeczywistych reakcji, warunkom eksperymentu, organizmowi, procesowi chorobowemu ani działaniu preparatu. Nie wykonujemy żadnych reakcji, pomiarów, doświadczeń, procedur i nie dobieramy warunków chemicznych lub klinicznych. Zadanie nie jest poradą medyczną. Celem jest rozumowanie na podstawie jawnych etykiet profilu, a nie obliczanie szybkości prawdziwych reakcji.

## 📖 Znaczenie słownika w biochemii

W ogólnych podstawach chemii diagram energetyczny przedstawia zmiany wybranej wielkości energii wzdłuż drogi reakcji. Różnica wartości początkowej i końcowej opisuje zmianę między określonymi stanami. Bariera aktywacji wiąże się natomiast z różnicą między stanem wyjściowym a odpowiednim stanem przejściowym. W bardziej złożonych opisach może istnieć wiele etapów, a każdy etap ma własny punkt odniesienia. Rozpatrując wykresy trzeba sprawdzić, czy oś pionowa przedstawia energię potencjalną, entalpię, energię swobodną czy inną wielkość. Nie utożsamiamy ich automatycznie. Oś postępu reakcji nie musi oznaczać czasu. Diagramy nie są kompletnym opisem kinetyki, dlatego sam rysunek nie pozwala obliczyć rzeczywistej szybkości bez dodatkowych założeń i informacji.

Otwarty podręcznik OpenStax przedstawia pojęcia profilu, bariery i różnicy stanów w rozdziale o teorii zderzeń oraz w chemii organicznej. Enzymy jako katalizatory biologiczne występują w opisie ogólnej biochemii, ale nasza lekcja nie analizuje konkretnych enzymów, szlaków metabolicznych, produktów ani sposobów oddziaływania na reakcje. Nie wnioskujemy też o równowadze, tempie reakcji czy skuteczności czegokolwiek na podstawie pojedynczego profilu papierowego. Ograniczamy się do rozróżnienia trzech konkretnych wielkości.

Pracownia ilustracji dostaje plansze z poziomami umownymi P (początek), K (koniec), S (szczyt), I (stan pośredni), a przy dwóch etapach S1 i S2. W każdym zadaniu wartości są tylko oznaczeniami poziomów odczytanymi z tabeli. Szybkość, czas i prawdopodobieństwo przejścia nie zostały zdefiniowane. Nie obliczamy ich. „Bariera” w grze oznacza prostą różnicę dwóch podanych poziomów.

| wielkość | definicja w grze | na co uważać |
|---|---|---|
| D | K minus P | liczba ze znakiem, niezależna od wybranego szczytu |
| B1 | S1 minus P | wysokość pierwszego szczytu względem początku pierwszego etapu |
| B2 | S2 minus I | wysokość drugiego szczytu względem lokalnego początku drugiego etapu |
| G | największy podany szczyt minus P | zasięg szczytu względem początku całego profilu |
| B1w | S1 minus I | bariera tego samego pierwszego etapu w kierunku odwrotnym |
| B2w | S2 minus K | bariera drugiego etapu w kierunku odwrotnym |

W profilu jednoetapowym pomijamy I i oznaczamy szczyt S. B=S−P, Bw=S−K. W dwuetapowym profilu B2 liczymy od I, a nie zawsze od P. Jeżeli I jest znacznie niżej od P, drugi szczyt może być niższy od pierwszego w skali bezwzględnej, ale jego lokalna bariera może być większa. Nie nazywamy jej automatycznie etapem ograniczającym szybkość prawdziwej reakcji. To osobne, bardziej złożone pytanie niż porównanie liczb w naszym modelu.

![Infografika: dwa szczyty S1 i S2, stan pośredni I, różnica D, osobne lokalne bariery.](9_1_praktyka_bariera_i_profil.svg)

```mermaid
flowchart TD
 A["P: poziom początkowy"] --> B["S1: pierwszy szczyt"]
 B --> C["I: stan pośredni"]
 C --> D["S2: drugi szczyt"]
 D --> E["K: poziom końcowy"]
 A -.-> F["D = K − P"]
 E -.-> F
 B -.-> G["B1 = S1 − P"]
 C -.-> H["B2 = S2 − I"]
 D -.-> H
```

Alternatywa: profil przechodzi od P przez S1 do I, następnie przez S2 do K. Zmiana końcowa D zależy tylko od P i K. Lokalna bariera B1 wykorzystuje P i S1, a B2 wykorzystuje I oraz S2. Najwyższy podany szczyt względem P określa G, ale G nie zastępuje obu lokalnych barier.

## 🔍 Przykład rozwiązany krok po kroku

Plansza A ma P=4, S1=11, I=1, S2=9, K=3.

1. Obliczamy zmianę końcową D=3−4=−1. Koniec ma o jeden umowny poziom mniej niż początek. Nie jest to opis ciepła, energii swobodnej ani korzyści dla organizmu.
2. Pierwsza bariera B1=11−4=7. Druga bariera B2=9−1=8. Zatem niższy bezwzględny szczyt S2 wiąże się z większą spośród dwóch lokalnych różnic w tym przykładzie. Nie można wybierać większej bariery przez samo porównanie wysokości S1 i S2.
3. Najwyższy szczyt to S1=11. G=11−4=7. To nie jest B2, ponieważ B2 ma inny stan odniesienia. Nie sumujemy B1+B2 jako zmiany końcowej: suma wynosi 15, natomiast D wynosi −1.
4. Odwrócenie porządku daje K→S2→I→S1→P. Pierwsza bariera w nowym kierunku to S2−K=6, kolejna S1−I=10. Zmiana końcowa w kierunku odwrotnym wynosi P−K=+1. Profile odwrotne nie powstają przez zmianę znaku każdej bariery; zmienia się punkt odniesienia.
5. Dodajmy 10 do wszystkich poziomów w kopii A*. Kolejne wartości to 14,21,11,19,13. D, B1, B2 i G nie zmieniają się. Wspólne przesunięcie skali zmienia etykiety, lecz nie ich różnice. Jeżeli natomiast zmienimy wyłącznie I, zmieni się B2 i B1w, mimo że D i bezwzględne szczyty pozostaną te same.

Przykład można sprawdzić bez rysunku przez uporządkowaną tabelę. Nie oznacza on, że dany proces zachodzi szybciej ani że zmiana poziomu jest możliwa w świecie realnym. Jest to wyłącznie gotowy profil liczb.

## 📝 Pracownia pięciu stacji

Wykorzystaj kartkę lub tabelę tekstową. Każda stacja zawiera cztery decyzje. Zachowuj etykiety P,I,S,K i zapis obliczenia; w przypadku profilu odwróconego zapisz nową kolejność. Nie używaj prawdziwych jednostek energii ani nie zamieniaj osi postępu na czas. Jeśli brakuje informacji, wskaż konkretne puste pole zamiast nadawać mu zero. Dopiero po samodzielnej próbie przejdź do klucza. 

### A. Jeden szczyt i dwa punkty odniesienia

| profil | P | S | K |
|---|---:|---:|---:|
| A1 | 2 | 9 | 5 |
| A2 | 2 | 7 | 5 |
| A3 | 5 | 12 | 2 |
| A4 | 12 | 19 | 15 |

A1. Oblicz D, B, Bw dla wszystkich czterech profili. Uporządkuj wyniki w tabeli zachowującej numery plansz.
A2. Wskaż pary o tym samym D oraz pary o tym samym B. Uzasadnij, dlaczego te zestawienia nie muszą zawierać tych samych numerów. Podaj konkretną parę o równym D i różnych B.
A3. Które dwie plansze różnią się wyłącznie wspólnym przesunięciem poziomu? Oblicz to przesunięcie, a następnie sprawdź, czy wszystkie trzy różnice pozostały równe. Nie wystarczy porównać wysokości samych szczytów.
A4. Oceń zdanie „plansza ze szczytem 19 ma największą barierę, ponieważ 19 jest największą liczbą”. Przywołaj obliczenia, aby wyjaśnić, dlaczego potrzebny jest odpowiedni poziom początkowy. Zastąp zdanie poprawnym komunikatem ograniczonym do modelu.

### B. Dwa lokalne początki

| profil | P | S1 | I | S2 | K |
|---|---:|---:|---:|---:|---:|
| B1 | 5 | 12 | 2 | 11 | 4 |
| B2 | 5 | 12 | 7 | 13 | 4 |
| B3 | 5 | 13 | 3 | 10 | 4 |

B1. Oblicz D, obie lokalne bariery oraz G. Zaznacz, dla którego profilu niższy bezwzględny szczyt odpowiada większej lokalnej barierze.
B2. Wypisz B1w oraz B2w dla wszystkich profili. Wyjaśnij różnicę między zamianą początku i końca całego profilu a odwróceniem pojedynczego etapu.
B3. Porównaj profile B1 i B3: mają takie samo D, ale inny układ poziomów. Czy G i największa lokalna bariera są równe? Podaj liczby i określ, czy różne wielkości odpowiadają na pytanie o tę samą cechę profilu.
B4. Napisz notatkę do ilustracji, która odróżnia „najwyższy podany szczyt” od „największej lokalnej bariery”. Wyraźnie zaznacz, że ranking barier nie jest rankingiem rzeczywistych szybkości procesów. Wyjaśnij, jakich informacji nie podano w zadaniu.

### C. Zmiana odniesienia a rzeczywista zmiana tabeli

Pasek C to P=8, S1=14, I=6, S2=13, K=10. Powstają trzy kopie: C1 dodaje do wszystkich pól 4; C2 dodaje 4 jedynie do I; C3 odejmuje 2 jedynie od K. Pozostałe wartości zachowujemy.

C1. Wypisz komplet pięciu poziomów dla C i każdej kopii. Nie mieszaj wartości z dwóch kopii. Oblicz D, B1, B2 oraz G.
C2. Dla każdej kopii wskaż, które wielkości zmieniły się względem C. Uzasadnij odpowiedź odpowiednią parą pól: jeśli oba składniki różnicy przesunęły się o to samo, różnica powinna mieć tę samą wartość.
C3. Oblicz B1w oraz B2w dla C i C2 oraz C3. Wskaż, jak zmiana jedynie I wpływa na dwie bariery, które wykorzystują I w mianowanym kierunku strzałki. Uzasadnij bez założenia, że zmiana jednego poziomu oznacza zmianę wszystkich wielkości.
C4. Sporządź legendę trzech kopii: „zmiana całej skali”, „zmiana stanu pośredniego”, „zmiana stanu końcowego”. Opisz, dlaczego bez identyfikatora wersji porównywanie pojedynczych liczb z różnych kopii może prowadzić do nieprawidłowego wyniku.

### D. Nieznany stan pośredni

Otrzymujesz planszę D: P=3, S1=10, I=?, S2=8, K=2. W modelu stan I ma mniejszą wartość niż oba szczyty, ale dokładna liczba nie jest znana. Nie przewidziano dalszych wymagań dla I.

D1. Wskaż, które wielkości D, B1, B2, G, B1w, B2w można obliczyć jednoznacznie na podstawie znanych pól. Uzasadnij, które obliczenia wymagają I.
D2. Zaproponuj dwa uzupełnienia I, jedno równe 1, drugie równe 5. Oblicz B2 oraz B1w dla każdej hipotezy. Sprawdź, czy obie spełniają podany warunek.
D3. Współautor wpisał I=0 i ogłosił, że obliczone B2 jest wynikiem z oryginalnej planszy. Oceń problem, nawet gdy 0 byłoby dopuszczalną hipotezą. Podaj sposób oznaczenia źródłowego braku oraz dopisanego scenariusza. 
D4. Zaproponuj jeszcze inne dopuszczalne I, które powoduje, że B2 jest mniejsza niż B1. Pokaż obliczenie. Wyjaśnij, dlaczego bez pełnej informacji nie można ustalić jednego rankingu dwóch lokalnych barier. Nie wnioskuj o rzeczywistym procesie.

### E. Własny kontrprzykład dla podpisu wykresu

Pracownia E chce pokazać, dlaczego „ta sama różnica końcowa” nie oznacza „ten sam profil”. Wybierz wspólne P=6 i K=4. Proponujesz dwie plansze dwuetapowe.

E1. Skonstruuj profil E1 z S1=12, I=2 i S2=11. Oblicz D, B1, B2 i G, wypisując poziom odniesienia każdej różnicy.
E2. Skonstruuj E2 tak, aby pozostawić P i K, zachować ten sam najwyższy szczyt 12 oraz otrzymać większą B1 niż B2. Wybierz dopuszczalny stan I mniejszy od obu lokalnych szczytów, a szczyty umieść powyżej końców przypisanych etapów. Wypisz wszystkie wartości i różnice.
E3. Odwróć oba profile. Porównaj ich zmiany końcowe i lokalne bariery w odwrotnym kierunku. Czy zachowanie D i G w kierunku pierwotnym pozwalało przewidzieć każdą lokalną różnicę po odwróceniu?
E4. Przygotuj trzyzdaniowy podpis pod planszą: co zachowano, co zmieniono i czego nie można wywnioskować. Opracuj równoważny opis dla osoby, która nie korzysta z ilustracji: podaj kolejność wszystkich poziomów i wszystkie obliczone różnice. 

## 📚 Źródła i materiały uzupełniające

- [OpenStax Chemistry 2e, Collision Theory](https://openstax.org/books/chemistry-2e/pages/12-5-collision-theory), EN, otwarty podręcznik; wprowadzenie do pojęć bariery i zmiany poziomu.
- [OpenStax Organic Chemistry, Chapter 6 Summary](https://openstax.org/books/organic-chemistry/pages/6-summary), EN, ok. 2023; pojęcie drogi i stanu przejściowego. Rozdział wykracza poza prosty model; nie odtwarzamy żadnych reakcji.
- [Khan Academy, Enzymes and activation energy](https://www.youtube.com/watch?v=j00Ep0Byu0Y), EN, ok. 2013, lekcja pojęciowa; tylko odsyłacz do części o interpretacji bariery.
- [Lekcje zdalen – chemia, Energia aktywacji](https://www.youtube.com/watch?v=NCEHl42y3K4), PL, 24.04.2024, materiał o interpretacji wykresu.
- [Professor Igor Química, Activation Energy](https://www.youtube.com/watch?v=i9njYVFS0WY), PT, 17.06.2020; lekcja o różnicy poziomów w dwóch kierunkach. Nie wykorzystujemy opisów rzeczywistych reakcji ani nie obliczamy ich parametrów.

Linki i metadane sprawdzono 27.12.2026; materiałów wideo nie oglądano, praw ponownego użycia nie potwierdzono. Nie skopiowano żadnego nagrania, dźwięku ani grafiki. Własna infografika oraz H5P (punkty odkrywania, cztery fazy, autorski GIF, trzy pytania i alternatywa tekstowa) są materiałami dydaktycznymi. Nie potwierdzono renderu lub importu w Moodle. Przed wykorzystaniem w nauczaniu wymagana recenzja dydaktyczna.

Po pracy otwórz [klucz](9_1_praktyka_bariera_i_profil_klucz.md), a następnie [samosprawdzenie](9_1_praktyka_bariera_i_profil_samosprawdzenie.md).