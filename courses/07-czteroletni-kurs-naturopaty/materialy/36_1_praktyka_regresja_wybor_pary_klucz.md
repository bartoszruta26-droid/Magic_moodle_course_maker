# 36.1. Klucz samodzielny — skrajny pierwszy zapis i regresja ku średniej

Nieoceniany materiał formujący, bez progu zaliczenia. Wszystkie odpowiedzi odnoszą się wyłącznie do zamkniętych katalogów papierowych. Klucz nie jest instrukcją pomiaru, oceny stanu zdrowia lub działania klinicznego.

## 🔑 Stacja 1

| ID | X | Y | Y − X |
|---|---:|---:|---:|
| B1 | 26 | 27 | 1 |
| B2 | 24 | 20 | −4 |
| B3 | 22 | 19 | −3 |
| B4 | 18 | 21 | 3 |
| B5 | 16 | 17 | 1 |
| B6 | 14 | 16 | 2 |

Wysoka grupa B1, B2, B3 ma sumę X = 72 i sumę Y = 66, średnie 24 i 22, odległości od M odpowiednio 4 i 2. B1 stanowi wyraźny wyjątek: odległości pojedynczej karty od 20 wynoszą 6 i 7. Dodatkowy składnik wzrósł, ale baza pozostała niezmienna. W niskiej grupie B4, B5, B6 sumy wynoszą 48 i 54, średnie 16 i 18, odległości 4 i 2. Średnie obu pełnych kolumn to 20, ponieważ sumy 120 są takie same.

Prawidłowa odpowiedź opisuje oba kierunki i nie wartościuje liczb. Przykład: „Dla trzech kart wybranych według najwyższego X średnia przesunęła się z 24 do 22 względem M = 20. B1 odbiegła od tego kierunku, a wszystkie bazy pozostały równe 20.” Można też wskazać B3, która przekracza środek. W tej wysokiej grupie średnia bezwzględnych odległości Y wynosi (7 + 0 + 1)/3, czyli 8/3, natomiast odległość średniej 22 wynosi 2. To różne operacje arytmetyczne, nie wolno zamieniać ich nazw.

## 🔑 Stacja 2

Arkusz wyboru X obejmuje C1 i C2: średnia X = 15, średnia Y = 10,5. Odległości od 10 wynoszą 5 i 0,5. Arkusz wyboru Y obejmuje C3 i C2: średnia Y = 14, średnia X = 12,5; odległości 4 i 2,5. Przecięciem jest C2. Różnica identyfikatorów świadczy o tym, że nie obliczamy dwóch średnich dla tego samego warunku. Nie porównuj odległości 5 i 2,5 jako wyniku zmiany w jednej grupie. Są to wartości początkowe odpowiadające odmiennym wyborom.

C3 ma trzecie największe X, lecz największe Y. Stwierdzenie o niezmiennym porządku jest zatem fałszywe w tej konkretnej tabeli. Dobre sformułowanie brzmi: „Wybranie dwóch największych liczb z jednej kolumny nie gwarantuje zachowania kolejności tych samych kart w drugiej kolumnie.” Bez identyfikatorów i reguły selekcji same średnie nie ustalają, które wartości są parowane. Można je obliczyć dla wielu różnych zestawień. Nie twierdzimy, że następująca kolumna powoduje wcześniejszą. Odwrócenie warunku porównania jest operacją opisu, a nie odwróceniem przebiegu zdarzeń.

## 🔑 Stacja 3

W obu katalogach wybrane wysokie X wynoszą 16, 14 i 12, więc średnia to 14. W D wartości Y wynoszą 14, 12 i 10, średnia 12. W E wartości Y pozostają 16, 14 i 12, średnia 14. Odległości od 10 wynoszą odpowiednio 4 przed, 2 po w D i 4 po w E. Dla niskiej grupy średnia X wynosi 6; w D średnia Y wynosi 8, w E 6. Obie odległości początkowe to 4, lecz w D spadają do 2, a w E pozostają takie same.

Dane E są kontrprzykładem do uniwersalnego zdania o nieuniknionej regresji. Nie ma losowego dopełnienia ani niepełnej zgodności między kolumnami. Sam wybór skraju nie wytwarza zmiany. Dla F dopisujemy Y: 18, 16, 14, 10, 8, 6. Pełna średnia Y = 12. Średnia grupy wysokiej wynosi 16, niskiej 8. Odległość od 10 rośnie do 6 po stronie wysokiej i maleje do 2 po stronie niskiej. Względem nowej wspólnej średniej Y = 12 obie odległości nadal są równe 4. Powstało stałe przesunięcie, nie zaś zmiana skali zależności w obrębie grup. Jeśli ktoś dobierze punkt odniesienia dopiero po zobaczeniu wyniku, może opisać inną własność niż pierwotnie zadeklarowana. W raporcie należy jawnie wymienić przyjęte M i wskazać, czy pełne marginesy rzeczywiście mają wspólną średnią.

## 🔑 Stacja 4

P1 to (12,12), P2 to (12,8), P3 to (8,12), P4 to (8,8). Średnie pełne wynoszą 10. Dla wysokiego X wybór P1/P2 daje średnie Y = 10, dla niskiego X wybór P3/P4 daje również 10. P1 nie rusza się względem początkowej pozycji, P2 przechodzi przez środek. Z kolei P4 pozostaje przy 8, a P3 przechodzi przez środek w drugą stronę.

Po nadaniu wag 3 i 1 średnia Y dla wysokiego X wynosi (3 × 12 + 8)/4 = 11. Dla niskiego X wynosi (12 + 3 × 8)/4 = 9. Pełna ważona średnia pozostaje 10, bo liczby po obu stronach są układane symetrycznie: liczba 12 i 8 występują po cztery razy w każdej kolumnie. Odległość średniej warunkowej od M nie jest już zerem, lecz jednym punktem; wciąż jest mniejsza niż początkowe 2. Im większa waga podtrzymywania znaku, tym mniej druga wartość w tym modelu różni się przeciętnie od pierwszej. Zmiana wag jest zmianą modelu probabilistycznego, a nie wykryciem empirycznej właściwości obiektu.

Dobrym dodatkowym sprawdzeniem jest wyzerowanie wag P2 i P3 tylko w tej matematycznej konstrukcji. Pozostają wtedy (12,12) i (8,8); zbliżenie zanika. Warto przy tym podać, że wynik dotyczy innej instrukcji. Pojedyncza para nadal przyjmuje wyłącznie 8 albo 12. Wartość 11 jest średnią ważoną możliwych zapisów, nie trzecią możliwą odpowiedzią pojedynczej karty.

## 🔑 Stacja 5

Suma pełnego X wynosi 60, suma pełnego Y również 60. Średnie są równe 10. W zielonej grupie G1, G2 średnie X i Y wynoszą 17 i 13 (oddalenie 7 i 3). Dwie najniższe wartości X to G5, G6, o średnich 3 i 7 (oddalenie 7 i 3). W obu grupach wynik potwierdza grupowe zbliżenie do wspólnego odniesienia. Białe G3 i G4 nie należą do grupy dwóch najniższych X, więc nie dodajemy ich do obliczeń tylko dlatego, że mają ten sam nagłówek.

W katalogu H liczby i identyfikatory pozostają takie same. Dla grupy dwóch wysokich X nadal otrzymujemy 17 i 13. Gdybyśmy natomiast wybrali wszystkie białe nagłówki, grupa liczyłaby sześć kart i obie pełne średnie wynosiłyby 10. Trzeba odróżnić zmianę etykiety, zmianę definicji grupy oraz zmianę liczby. Żadna z tych operacji nie stanowi dowodu, że kolor powoduje określony wynik. „Zapis po wyborze wysokiego X ma niższą średnią” jest wnioskiem obliczeniowym. „Wybrany kolor spowodował niższą średnią” jest twierdzeniem wykraczającym poza katalog. Nawet przy znajomości obu pełnych średnich nie ustalono mechanizmu przyczynowego.

## 🧭 Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)

Przyznaj sobie każdy punkt za element rzeczywiście występujący w notatkach. Nie używaj wyniku do oceny kompetencji zawodowych, sprawności lub osoby. Wróć tylko do odpowiedniej stacji.

- **2 pkt:** poprawna tabela B i zgodność różnic X/Y; osobny punkt za każdą część.
- **2 pkt:** obie średnie wysokiej/niskiej grupy B oraz uzasadniony pojedynczy wyjątek.
- **2 pkt:** oba zbiory C z identyfikatorami, średnimi i przecięciem; jeden punkt za selekcję, drugi za interpretację.
- **2 pkt:** kontrprzykład E i odrębne wyjaśnienie przesunięcia w F.
- **2 pkt:** obliczenia bez i z wagami w katalogu P; jeden punkt za każdą wersję.
- **2 pkt:** wyliczane grupy G/H i poprawiony raport niewyprowadzający związku przyczynowego z samej zmiany.

Po samoocenie wróć do [12 pytań](36_1_praktyka_regresja_wybor_pary.gift). Jeśli odpowiedź wymaga ogólnego zdania, zaznacz przyjęty model, zamiast zapamiętywać regułę, że każda skrajność musi zmaleć. Zestaw [H5P](../h5p/36_1_praktyka_regresja_wybor_pary.h5p) powtarza cztery kroki i pozwala samodzielnie sprawdzić trzy zagadnienia. Wszystko jest możliwe do odczytu bez animacji.
