# 3.5 | 🔑 Klucz i rubryka samooceny: składowe oraz suma

Materiał wyłącznie do [zadań papierowych](3_5_praktyka_skladowe_suma_niejednoznacznosc.md). Nie zawiera dźwięków klinicznych, wyników badań, zaleceń medycznych ani procedur; wszystkie liczby są umownymi strzałkami. Nieoceniane samosprawdzenie, bez progu zaliczenia.

## Pracownia 1

| Pole | R | Długości X i Y razem |
|---|---:|---:|
| A1 | +5 | 5 |
| A2 | −5 | 5 |
| A3 | 0 | 6 |
| A4 | −3 | 5 |
| A5 | +2 | 2 |
| A6 | 0 | 0 |

W A1 i A2 wartości mają zgodny znak, dlatego długości składowych dodają się do długości sumy. W A3 wartości znoszą się całkowicie, w A4 częściowo. W A5 i A6 występują zera. A3 i A6 mają R=0, ale odmienną sumę długości składników. Gdy dostępna jest tylko wartość R, nie możemy jednoznacznie opisać składowych. A1 i A2 mają ten sam moduł wyniku równy pięciu, a przeciwne znaki; nie należy mylić wielkości ze znakiem z długością.

Suma algebraiczna całej R to 5−5+0−3+2+0=−1. Suma długości R wynosi 5+5+0+3+2+0=15. Suma długości wszystkich składników wynosi 5+5+6+5+2+0=23. To trzy różne opisy: pierwszy zachowuje znak, drugi sumuje moduły wypadkowych, trzeci moduły poszczególnych składników. Wartości nie są fizyczną intensywnością ani energią; są liczbami na papierowych planszach. Dobrze sporządzona odpowiedź nazywa, który licznik został użyty.

## Pracownia 2

| Pole | P | Q w prawidłowej kolejności | R | R przy błędnej kolejności |
|---|---:|---:|---:|---:|
| B1 | 2 | −2 | 0 | 4 |
| B2 | 1 | −1 | 0 | 2 |
| B3 | −2 | 2 | 0 | −4 |
| B4 | −1 | 1 | 0 | −2 |

W obu przypadkach suma całej R wynosi 0. Taka zgodność całkowita nie pokazuje, że wszystkie pola były zgodnie zestawione. Przy poprawnej kolejności wypadkowa każdego pola jest zerowa, przy błędnej powstaje wzór dodatnich i ujemnych wartości znoszących się dopiero po agregacji. Jeśli Q2 ma inne przypisanie wartości do identyfikatorów, na przykład B1=+1, B2=+2, B3=−1, B4=−2, to R=[+3,+3,−3,−3]. Jeśli natomiast Q2 wyłącznie zmienia kolejność wyświetlania, zachowując przypisanie Q, wynik pozostaje [0,0,0,0]. Należy jawnie zastrzec, którą operację wykonano.

Przykładowa reguła czytania: przed dodaniem ustaw obie listy według wspólnego identyfikatora, sprawdź tożsamość przypisanej wielkości i konwencji znaków, następnie zachowaj źródłowe wartości oraz osobno wynik. W tym zadaniu nie chodzi o projekt techniczny lub modyfikację rzeczywistego systemu pomiarowego; to ręczne porównanie czterech etykiet.

### Dodatkowy komentarz

Dwa warianty Q2 wymagają innych dowodów. W wariancie porządkowania odczytujemy dokładnie te same cztery pary i zmieniamy tylko sposób ich wyświetlania. W wariancie nowego przypisania co najmniej jedna para identyfikator-wartość jest inna. Czytelnik może zweryfikować tę różnicę, zestawiając etykiety, zamiast polegać na podobieństwie list liczbowych. Gdy zaczyna od sumy końcowej, oba warianty mogą wydawać się identyczne, ponieważ agregacja traci informację o kierunku i położeniu. Uczestnik powinien zachować jedną małą tabelę porównawczą, w której pierwsza kolumna jest wspólnym kluczem, dwie następne przechowują wartości źródeł, a ostatnia ich sumę. Takie objaśnienie pozwala innemu uczniowi samodzielnie odtworzyć wynik. Wszystko pozostaje w zakresie papierowej wystawy i nie jest modelem obsługi urządzenia lub badania.

## Pracownia 3

| Pole | Możliwe pary (x,y) | Liczba |
|---|---|---:|
| C1 | (−2,2),(−1,1),(0,0),(1,−1),(2,−2) | 5 |
| C2 | (−1,2),(0,1),(1,0),(2,−1) | 4 |
| C3 | (−2,−1),(−1,−2) | 2 |
| C4 | (2,2) | 1 |

Jednoznaczność w C4 wynika wyłącznie z umownego ograniczenia pięciu liczb. Bez niego istniałyby inne pary sumujące się do czterech. Po V2: x(C1)=+1 daje y(C1)=−1. y(C2)=−1 daje x(C2)=+2. W C3 i C4 nie zmieniły się zbiory możliwości, ponieważ nie ma dodatkowego powiązania między polami. V3 z x(C3)=+2 wymagałoby y(C3)=−5, a taka liczba jest poza regułą tej gry. Niespójność nie wskazuje sama w sobie, czy nieprawidłowo zapisano R, x, czy założenia.

Prawidłowy opis: „W V1 C1 miało pięć możliwych rozkładów. Po niezależnym odczycie x=1 w V2 oraz przy założeniu poprawności R wyliczamy y=−1”. Nie pisz „w V1 odczytano y=−1”, gdyż jest to informacja uzyskana później. Odpowiedź powinna respektować wersję, warunek i sposób uzyskania wartości. Nie wolno interpretować przypisanej liczby jako rezultatu rzeczywistego pomiaru.

## Pracownia 4

Znane pola D1,D3,D4,D6 dają sumę +1, sumę długości 2+2+0+1=5, cztery wpisy. Dwa brakujące wpisy mogą razem dać od −4 do +4. Suma całej planszy może więc wynosić od −3 do +5, przy czym skrajne przypadki odpowiadają odpowiednio D2,D5 równym −2,−2 oraz +2,+2. Zero jest możliwe, np. D2=−1,D5=0. Cała plansza nie może być zerowa, ponieważ trzy znane pola mają niezerowe wartości. W V2 z D2=−1 suma znanej części to 0, suma wartości bezwzględnych 6, liczba znanych pól pięć. Suma całej planszy mieści się teraz od −2 do +2. Nieznana wartość D5 pozostała nieznana, mimo poprawionej informacji o D2.

W D4 zerowa wypadkowa może mieć składowe przeciwne albo obie zerowe. Jeśli w modelu otrzymamy niezależną wartość jednej składowej przy zachowaniu wspólnej definicji i poprawności R, można wyliczyć drugą. W przeciwnym razie opisujemy zbiór możliwości. Nie można z wypadkowej zero odróżnić braku składowych od ich znoszenia. W tym przykładzie nie istnieje rzeczywisty sygnał: wnioski dotyczą wyłącznie symbolicznych wartości.

## Pracownia 5

Korekta pierwsza: listy w pracowni 2 zawierają te same liczby, lecz kolejność identyfikatorów się różni. Właściwe porównanie wymaga zgodności pól. Korekta druga: −5 oraz +5 mają tę samą długość w pracowni 1, znak opisuje kierunek. Korekta trzecia: wzór [+4,−4] ma sumę zero, ale dwa niezerowe pola. Korekta czwarta: A3 ma wypadkową zero przy składowych +3 i −3; A6 ma obie zerowe, więc nie da się rozstrzygnąć z samego wyniku. Korekta piąta: D2 i D5 są nieznane, nie oznaczają zera; warianty skrajne pokazują, jak wpływają na zakres agregatu.

Nowy kontrprzykład: P=[+1,−2,+1] ma sumę algebraiczną 0, lecz sumę długości 4. Sekwencja Q=[0,0,0] ma sumę 0 oraz długości 0. Nie są równoważne. Inny przykład: w jednym polu +1 i −1 oraz 0 i 0 dają tę samą wypadkową, z różnymi składnikami. Dobry raport wskazuje konkretne etykiety, zakres kompletności i rodzaj sumy, a w przypadku niejednoznaczności nie przypisuje obserwacjom nieznanej przyczyny.

## 🎨 Materiał interaktywny

[Rzeczywista treść H5P](../h5p/3_5_praktyka_cztery_warstwy_sumy.h5p) oparta na zweryfikowanym lokalnym wzorcu kursu zawiera cztery hotspoty, cztery fazy nawigacji, opcjonalny jednokrotny GIF oraz trzy pytania z feedbackiem. Dostępny odpowiednik tekstowy:

1. Składowe: wspólna definicja pola i znaku przed sumowaniem.
2. Suma: +3 i −2 dają +1, długości składników razem 5.
3. Wygaszenie: +3 i −3 oraz 0 i 0 dają wypadkową 0.
4. Granica wniosku: różne składowe i kolejności mogą prowadzić do tej samej agregacji; nieznane pozostaje nieznane.

Każde pytanie można rozwiązać bez grafiki ani odtwarzania animacji. Autorski [SVG](../assets/3_5_praktyka_skladowe_suma_niejednoznacznosc.svg) ma tekstową alternatywę. Pakiet sprawdzono statycznie, nie importowano go ani nie testowano renderu w Moodle. Nie zawiera muzyki ani dźwięku.

## Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)

- **2 pkt:** poprawna tabela pracowni 1 oraz trzy różne sumy.
- **2 pkt:** prawidłowe przypisanie P/Q, rozróżnienie kolejności i nowego układu.
- **2 pkt:** wszystkie pary rozwiązań C1–C4 i warunkowy odczyt V2/V3.
- **2 pkt:** zakresy D, jawne skrajne przypadki i odróżnienie znanych od brakujących.
- **2 pkt:** pięć korekt oraz własny kontrprzykład.
- **2 pkt:** zrozumiały raport, wskazujący wspólne odniesienie, zakres i granice.

Dwa punkty oznaczają poprawne rozwiązanie z uzasadnieniem, jeden częściowe rozwiązanie lub brak pełnego objaśnienia, zero potrzebę ponownego ćwiczenia. Liczby nie stanowią oceny umiejętności klinicznej. Na koniec opisz jeden wniosek, który przed wykonaniem obliczeń wydawał Ci się oczywisty, a później okazał się nieuprawniony. Przygotuj drugi kontrprzykład wyłącznie na papierowych strzałkach. Podstawa teorii: [OpenStax, Interferencja fal](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/16-5-interferencja-fal); metadane czterech multimediów dostępne w zadaniu.
