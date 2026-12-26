# 5.8. 🔑 Klucz i rubryka samooceny: dwie etykiety, dwie składowe

Materiał wyłącznie do nauki algebry na fikcyjnych żetonach. Nieoceniany, bez progu zaliczenia, nie dotyczy aparatów, procedur, rzeczywistych sygnałów i danych klinicznych. Nie uczy rekonstrukcji ani interpretacji badań DXA. Rozwiązania są warunkowe wobec jawnych reguł papierowej gry; liczby i współczynniki nie mają znaczeń fizycznych.

## 1. Gra A

U=X+Y, V=2X+Y. Odejmowanie V−U daje X; podstawienie do U wyznacza Y=U−X. 

| karta | X | Y | sprawdzenie U | sprawdzenie V | dopuszczalność |
|---|---:|---:|---:|---:|---|
| A1 | 3 | 3 | 6 | 9 | tak |
| A2 | 4 | 6 | 10 | 14 | tak |
| A3 | 0 | 7 | 7 | 7 | tak |
| A4 | 6 | -2 | 4 | 10 | nie: Y ujemne |

A1 przy U=6 dopuszcza (0,6),(1,5),(2,4),(3,3),(4,2),(5,1),(6,0). Po dodaniu V=9 pozostaje (3,3), ponieważ V−U=3. Wszystkie inne pary zapewne spełniają pierwsze równanie, lecz nie drugie. A3 ma X=0 na podstawie dwóch zgodnych wartości U=7,V=7. Jeśli brakuje V, możliwe są np. (0,7) albo (2,5). Różnicę między tymi sytuacjami można pokazać w tabeli „U7 V7” / „U7 V?”. Pierwsza zawiera informację o dwóch etykietach, druga o jednej. Nie wolno zastępować braku zapisu przez zero ani przez wartość wynikającą z preferencji.

A4 formalnie spełnia oba równania (6,-2), ale żetonów w modelu nie może być ujemna liczba. Należy odnotować: „Przy regułach gry A i etykietach U=4,V=10 układ ma rozwiązanie formalne X=6,Y=-2, poza dziedziną dopuszczalnych żetonów”. Nie modyfikuj V, aby przekształcić je w wygodniejszą wartość. Nie nazywaj tego rozpoznaniem błędu urządzenia: w zadaniu nie istnieje urządzenie i nie znamy żadnej przyczyny rozbieżności.

## 2. Zależne reguły

V=3U jako reguły liniowe. Wyznacznik macierzy współczynników wynosi 1·3−1·3=0. W liczbach rzeczywistych równania są zależne, gdy prawa strona V jest trzy razy większa od U, lub sprzeczne, gdy nie jest. W dziedzinie całkowitych nieujemnych żetonów mamy jednak skończone możliwości.

| karta | zależność reguł | zgodność wydruków | liczba par żetonów |
|---|---|---|---:|
| B1 | zależne | 12=3·4 | 5 |
| B2 | zależne | 11≠3·4 | 0 |
| B3 | zależne | 0=3·0 | 1 |
| B4 | zależne | 15=3·5 | 6 |

B1: (0,4),(1,3),(2,2),(3,1),(4,0). B2 nie dopuszcza żadnej pary, ponieważ jeżeli U=4, to V musi wynosić 12 dla wszystkich takich par. Nie ma tu znaczenia kolejność sprawdzania. B3 jedyną parą nieujemną jest (0,0), choć rzeczywiste równanie X+Y=0 dopuszcza nieskończenie wiele par, jeśli zniesiemy ograniczenie nieujemności. To ważne: niezależność liniowa dotyczy przestrzeni warunków, a jednoznaczność aktualnej karty może zależeć od dziedziny.

B4: (0,5),(1,4),(2,3),(3,2),(4,1),(5,0). Dodając W=X+2Y=8, odejmujemy U=5, otrzymując Y=3 i X=2. Wstawiamy do trzech reguł: U=5,V=15,W=8. W=5X+5Y przy wartości 25 byłoby natomiast piątką razy U, a więc każdy z sześciu układów nadal jest poprawny; liczba zapisów wzrosła, liczba rozstrzygniętych niewiadomych nie. 

## 3. Wrażliwość

Dla (3,5) gra S daje U=8,V=11, gra T U=8,V=83. Wyznaczniki wynoszą odpowiednio 1·1−1·2=−1 i 1·10−1·11=−1. Dla S X=V−U, Y=2U−V; dla T X=V−10U, Y=11U−V. To jedynie formuły wynikające z wymyślonych punktów, nie wzory na rozdzielanie rzeczywistych materiałów.

| gra | U | V | X | Y | ΔX | ΔY |
|---|---:|---:|---:|---:|---:|---:|
| S | 8,1 | 11 | 2,9 | 5,2 | −0,1 | +0,2 |
| T | 8,1 | 83 | 2 | 6,1 | −1 | +1,1 |
| S | 8 | 11,1 | 3,1 | 4,9 | +0,1 | −0,1 |
| T | 8 | 83,1 | 3,1 | 4,9 | +0,1 | −0,1 |
| S | 7,9 | 11 | 3,1 | 4,8 | +0,1 | −0,2 |
| T | 7,9 | 83 | 4 | 3,9 | +1 | −1,1 |

Sprawdzenie przykładowe S przy U=8,1: 2,9+5,2=8,1; 2·2,9+5,2=11. T przy U=8,1: 2+6,1=8,1; 11·2+10·6,1=83. Pozostałe wiersze należy sprawdzić w taki sam sposób; np. T po zmianie V: 3,1+4,9=8, 11·3,1+10·4,9=83,1. Przy U=7,9 otrzymujemy T 4+3,9=7,9 i 44+39=83. Wszystkie rozwiązania są nieujemne w danej dziedzinie rzeczywistej. 

Ta sama celowo zadana zmiana U prowadzi do większej różnicy X/Y w grze T niż w S. Natomiast zmiana V o +0,1 daje identyczne zmiany w obu. Wyznacznik jest na tej konkretnej parze układów taki sam, a wrażliwość na zmianę jednego wydruku różna. Nie wystarczy zatem powiedzieć „wyznacznik niezerowy, więc wynik odporny na zmianę”. Nie można także stwierdzić, że gra S zawsze jest lepsza: wnioski ogranicza dobór punktowych zmian, współczynników i sposobu wartościowania różnicy. Nie wyznaczono miary błędów pomiarowych i nie istnieje tu rzeczywisty sygnał. 

## 4. Wersje reguł

W A: U=X+Y=8, V=2X+Y=11, zatem X=3,Y=5. W C: U=X+Y=8,V=X+2Y=11, zatem Y=3,X=5. Obydwie pary mają sumę 8, obie spełniają swoje reguły i zachowują te same dwie etykiety, lecz różnią przypisaniem składowych. Nie można z samych etykiet wybrać wersji A ani C.

W3 przy założeniu tylko dwóch możliwych wersji ma dwa rozwiązania warunkowe: jeśli A, to (3,5); jeśli C, to (5,3). W innym wariancie A z brakującym V znamy jedynie U=8, które dopuszcza dziewięć par (0,8),(1,7),...,(8,0). Znajomość reguły V=2X+Y bez wydrukowanej wartości V nie rozstrzyga dodatkowo żadnej z nich; dla każdej można obliczyć inne oczekiwane V. Nie zastępuje to informacji o wartości etykiety. 

Przykładowa karta W1: „wersja A; U=8,V=11; X=3,Y=5; kontrola 3+5=8 oraz 2·3+5=11; dziedzina całkowita nieujemna”. W3: „wersja nieustalona, U=8,V=11; przy A (3,5), przy C (5,3); bez identyfikacji wersji wynik niejednoznaczny wobec dwóch znanych możliwości”. Uczestnik może użyć innych równoważnych form, ważne by nie przypisać pewnej wartości bez określenia reguły.

## 5. Trzy klasy i dodatkowa etykieta

V−U=3 daje X=3, a z U wynika Y+Z=5. Pary Y/Z to (0,5),(1,4),(2,3),(3,2),(4,1),(5,0), wszystkie z X=3. W obu równaniach Y i Z mają takie same współczynniki, więc nie da się rozdzielić ich indywidualnie. Różne współczynniki X umożliwiły odtworzenie X. 

W=Y+2Z=7, Y+Z=5; odejmujemy drugie od pierwszego, otrzymujemy Z=2,Y=3,X=3. Sprawdzamy: U=3+3+2=8; V=6+3+2=11; W=3+4=7. W' jest wielokrotnością U i dla każdego rozwiązania pierwszych dwóch warunków przyjmuje 24, więc pozostawia sześć par. Przy W=11 dostajemy Z=6,Y=−1, X=3. Formalnie wszystkie trzy równania są spełnione, ale Y jest ujemne. Nie istnieje rozwiązanie w dziedzinie nieujemnych żetonów. 

Przykład własnej karty: X=2,Y=1,Z=3; U=6,V=8,W=7. U i V rozstrzygają X=2 oraz Y+Z=4, dodatkowy W rozdziela Y=1,Z=3. Uczestnik może użyć innych wartości, jeśli wszystkie równania zostaną poprawnie sprawdzone. Ważne jest oddzielenie niejednoznaczności od braku dopuszczalnego rozwiązania i od zależnego warunku. W żadnym z tych przypadków nie wnioskujemy o rzeczywistym obrazie, jego źródle lub przyczynie błędu.

## 🪞 Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)

- **2 pkt:** poprawna tabela A1–A4 i odróżnienie formalnego wyniku od dopuszczalnego.
- **2 pkt:** rozpoznane zależne reguły, zgodność i liczby par w grze B.
- **3 pkt:** poprawne wyniki zmian U/V (2), wyjaśnienie odrębności jednoznaczności i wrażliwości (1).
- **2 pkt:** obie możliwości dla nieokreślonej wersji i poprawne ograniczenie wniosku.
- **3 pkt:** trzyklasowe rozwiązania i zbiór możliwości (1), dodatkowy niezależny i zależny warunek (1), wyjaśnienie dziedziny i własny przykład (1).

Wynik służy wyłącznie samodzielnej powtórce. Nie ustanawia się progu klinicznego, zaliczenia lub uprawnień. Gdy nie zgadzają się wartości, powtórz podstawienie każdego rozwiązania, sprawdź wersję reguły i dziedzinę. Pozostań przy modelu papierowym.

## 🎬 H5P

Rzeczywisty pakiet [cztery warstwy rozdzielenia](../h5p/5_8_praktyka_cztery_warstwy_rozdzielenia.h5p) bazuje na zweryfikowanym lokalnym wzorcu kursu, z czterema hotspotami, czterema fazami, trzema pytaniami i indywidualnym feedbackiem; oryginalny GIF bez audio, cztery fazy po 0,8 s, jednokrotnie, alternatywa tekstowa. Odtwarzanie animacji nie jest wymagane. Wariant tekstowy: 1. odczytaj U i V, 2. zastosuj dwie reguły, 3. porównaj zależność warunków i dopuszczalność, 4. zapisz ograniczenie. Własny [SVG](../assets/5_8_praktyka_dwie_etykiety_skladowe.svg). [Samotest GIFT](5_8_praktyka_dwie_etykiety_skladowe.gift) z informacją zwrotną. Weryfikacja statyczna pakietu; bez importowania lub testowania renderu Moodle.

Źródła i metadane odsyłaczy: [karta uczestnika](5_8_praktyka_dwie_etykiety_skladowe.md), przede wszystkim [OpenStax 4.1](https://openstax.org/books/intermediate-algebra/pages/4-1-solve-systems-of-linear-equations-with-two-variables) i [11.1](https://openstax.org/books/algebra-and-trigonometry-2e/pages/11-1-systems-of-linear-equations-two-variables). Bez cudzych nagrań, muzyki i obrazów. Wszystkie ilustracje autorskie, wyłącznie model punktowy.
