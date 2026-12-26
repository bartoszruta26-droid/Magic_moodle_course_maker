# 4.8. Klucz: tor, wektor i takty papierowej planszy

**Nieoceniana samokontrola, bez przesyłania wyników.** Powróć do [arkusza praktyki](4_8_praktyka_tor_wektor_takty.md), jeśli potrzebujesz danych. Rozwiązania dotyczą wyłącznie fikcyjnych pionków i umownych współrzędnych. Nie stanowią instrukcji pomiarowej, laboratoryjnej ani medycznej. Nie wolno przenosić wyniku na rzeczywiste osoby, próbki lub ruch biologiczny.

## A. Długość i wektor

| Sekwencja | Odcinki | T | W | Długość W |
|---|---|---:|---|---:|
| A1 | 3, 4 | 7 | (3,4) | 5 |
| A2 | 3, 4 | 7 | (3,−4) | 5 |
| A3 | 3, 4 | 7 | (7,0) | 7 |

W A2 drugi odcinek prowadzi w przeciwnym znaku osi y, ale jego długość nadal wynosi 4. Nie odejmujemy długości odcinków przy obliczaniu T. Wektor A2 ma składowe (3,−4); długość jest pierwiastkiem z 9+16, czyli 5. A1 ma taką samą długość wektora, ale dodatnią składową y. A3 ma wektor wzdłuż osi x i długość 7 równą całemu torowi, ponieważ oba odcinki są współliniowe o zgodnym zwrocie.

Liczba odstępów taktów w każdej sekwencji wynosi 2, zatem długość toru na odstęp to 7/2 = 3,5 jednostki umownej na takt. Długość W na odstęp w A1 i A2 wynosi 5/2 = 2,5, w A3 7/2 = 3,5. Nie można nazywać obydwu ilorazów tą samą wielkością. Dalsza różnica dotyczy składowych wektora: w A1 są to (1,5; 2), w A2 (1,5; −2), w A3 (3,5; 0). Można na umownej planszy uzyskać te same długości, zachowując inny zwrot.

Przykład A4: (0,0) → (0,3) → (0,7). T=3+4=7, W=(0,7), długość 7. A3 i A4 mają tak samo długą łamaną oraz wektor, ale różnią się kierunkiem. Zdanie prawidłowe: „Wszystkie A1–A3 mają T=7; w A3 długość W=7, a w A1 i A2 wynosi 5”. Drugie: „A1 i A2 mają tę samą długość wektora, ale różnią się znakiem składowej pionowej”. Zdanie błędne utożsamia wielkości skalarne z kierunkiem. Jeśli otrzymałeś dla A2 T=−1, przypomnij, że znak składowej nie oznacza ujemnej długości.

## B. Powrót do początku

B1: 4+4=8 i W=(0,0); B2: 0+0=0 i W=(0,0); B3: 4+4=8 i W=(0,0). Z wektora zerowego nie wynika, że każdy punkt jest taki sam jak początkowy. Dotyczy to jedynie różnicy między końcami. W fikcyjnej kopii K, obejmującej wyłącznie 0 i 2, skrócony odcinek ma długość 0 dla wszystkich. Nie możemy z niego wnioskować o pełnej łamanej. W tym modelu znamy oryginały, więc możemy jednoznacznie powiedzieć, jaką informację stracono; w przypadku samej kopii nie bylibyśmy w stanie odtworzyć punktu środkowego.

B4 przykładowo: (0,0) → (3,0) → (0,0), T=3+3=6. W=(0,0). Możliwe są inne przykłady, np. (0,0) → (0,3) → (0,0), mające tę samą sumę, ale inny środek. Aby odróżnić B1 od B3, potrzebujemy współrzędnych pośredniej pozycji oraz legendy osi, która pozwala zrozumieć, co oznacza x i y w przedstawionej planszy. Sam fakt występowania trzeciej karty jeszcze nie mówi, gdzie był punkt. Nie należy uzupełniać brakującego punktu poprzez arbitralny wybór jednego z możliwych torów.

## C. Skrócona reprezentacja

| Reprezentacja | Kolejne odcinki | T reprezentacji | W | T / 3 |
|---|---|---:|---|---:|
| C | 3, 4, 3 | 10 | (4,0) | 10/3 |
| C′ | 5, 3 | 8 | (4,0) | 8/3 |
| C″ | 4 | 4 | (4,0) | 4/3 |

Odcinek przekątnej od punktu (0,0) do (4,3) ma długość 5. Wszystkie trzy reprezentacje mają ten sam początek i koniec, lecz liczba zachowanych punktów wynosi odpowiednio 4, 3 i 2; liczba zapisanych odcinków 3, 2 i 1. Nadal zakres obejmuje takty od 0 do 3, czyli trzy odstępy. Wyniki w ostatniej kolumnie oznaczają tylko długość konkretnej reprezentacji na odstęp taktów. Nie są wynikami odtwarzającymi pełną pierwotną sekwencję.

Raport „pierwotny tor jest krótszy” jest niezasadny. Poprawnie: „Kopia C′ zawiera mniej zapisanych punktów niż C, dlatego długość jej łamanej wynosi 8 zamiast 10. C″ zachowuje jedynie końce, długość tej reprezentacji to 4”. Przykładowe dwie drogi zgodne z końcami C″, ale odmienne od C: (0,0) → (2,0) → (3,0) → (4,0), T=4; (0,0) → (0,2) → (4,2) → (4,0), T=8. Oba przykłady mają te same końce i inny przebieg. Nie mamy podstaw, aby z samej skróconej kopii uznać którykolwiek za oryginał. Jeśli masz inny prawidłowy przykład, sprawdź końce i sumę długości, a następnie zaznacz jego hipotetyczność.

## D. Ważenie przez odcinki numeracji

Dane: od 0 do 1 długość 3 i odstęp 1, iloraz 3. Od 1 do 4 długość 6 i odstęp 3, iloraz 2. Zwykła średnia obu ilorazów: (3+2)/2 = 2,5. Stosunek wszystkich długości do wszystkich odstępów: (3+6)/(1+3) = 9/4 = 2,25. Pierwszy rachunek daje każdemu odcinkowi taką samą wagę, drugi przypisuje wagę odpowiadającą liczbie odstępów, których dotyczy odcinek. Można to też zapisać jako (1×3+3×2)/4=9/4. Rachunek 9/2 = 4,5 oznacza długość na zachowany odcinek, a nie długość na odstęp taktów. Dwie wartości mają różne mianowniki i nie należy ich porównywać bez objaśnienia.

Po dodaniu kart 2 (3,2) oraz 3 (3,4), długości nowych odcinków od taktu 1 wynoszą 2+2+2=6. Suma T=9 pozostaje. W tej wersji punkty leżą wprost na odcinku i są zgodnie uporządkowane. W innym wariancie po dodaniu kart 2 (5,0) i 3 (5,6) otrzymujemy T=3+2+6+2=13. To długość nowo przedstawionej łamanej, nie dowód, że poprzedni zapis był błędny: wcześniejsza łamana łączyła jedynie określone dostępne punkty. Rozróżnienie między zakresem wcześniejszej reprezentacji i pełniejszym zapisem jest ważne. Nie wolno stwierdzać, że nowe dane rzeczywiście odzwierciedlają oryginał bez dodatkowego założenia, które w tym modelu nie zostało podane.

## E. Odbicie i translacja

E1: (1,1) → (5,1) → (5,4). T=4+3=7, W=(4,3), długość W=5. E2: (−1,1) → (−5,1) → (−5,4). T=4+3=7, W=(−4,3), długość 5. E3: (11,1) → (15,1) → (15,4). T=7, W=(4,3), długość 5. Odbicie zmienia znak składowej poziomej, a nie długości. Przesunięcie układu opisu nie zmienia wektora między końcami ani długości łamanej.

Prawidłowy opis grafiki: „E2 jest odbiciem współrzędnych x względem osi pionowej, E3 translacją wszystkich współrzędnych x o +10. Skala modelu jest identyczna”. Można powiedzieć, że w przedstawionej konwencji znak W_x w E2 jest inny. Bez legendy nie znamy jednak relacji między orientacjami różnych rysunków, a więc nie można utożsamić różnicy znaku ze zmianą przedmiotu opisu. Jeżeli nie znamy skali, porównuj ostrożnie również liczby wyrażające długości. Nie przeliczamy ich na żadną realną wielkość.

## Samoocena bez punktów

| Umiejętność | Jeszcze ćwiczę | Potrafię samodzielnie |
|---|---|---|
| Tor vs W | Sumuję składowe jako długości | Osobno T, W i długość W |
| Brak punktu | Kopię uznaję za pełny tor | Zaznaczam skróconą reprezentację |
| Takty | Mylę karty, odcinki i odstępy | Ustalam właściwy mianownik |
| Średnia | Uśredniam bez sprawdzenia wag | Wyjaśniam iloraz z sum |
| Układ | Zmianę znaku uznaję za zmianę modelu | Rozróżniam konwencję i dane |

Nie wyznaczamy progu zaliczenia ani oceny. Wybierz na początek jedną trudność i rozwiąż jeszcze raz odpowiadający jej krok. Dane nie są podstawą żadnej decyzji medycznej.
