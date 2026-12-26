# 36.1 • Klucz prowadzącego i rubryka

Materiał wyłącznie do recenzji dydaktycznej i papierowej analizy fikcyjnych danych. Nie zastępuje zajęć z metrologii, pracy w laboratorium, procedur aparaturowych ani decyzji zdrowotnych. [Zadanie](zadanie-uczestnika.md), [lekcja](../../36_1_diagnostyka_biofizyczna_psychofizjologiczna_i_komplementarna.md), [bank pytań](../../question-bank/36_1.gift).

## Przygotowanie

Wydrukuj cztery stanowiska osobno. Karty z przykładu można położyć na stole, nie wykonując żadnej rzeczywistej czynności pomiarowej. Jeśli uczestnik nie może rysować wykresów, może wypisać współrzędne i wskazać, czy każda para znajduje się na linii równości, nad nią lub pod nią. Nie różnicuj oceny z powodu wykorzystania takiej alternatywy. Czytając odpowiedź, sprawdzaj najpierw identyfikatory i mianownik, a dopiero później arytmetykę. Częstym błędem jest bezwiedne dopasowanie wartości na podstawie porządku, bez potwierdzenia, że porządek odpowiada tożsamości.

W zadaniu każde z pól ma wartość wyrażoną w tej samej jednostce umownej. Nie używamy wyrażeń takich jak „norma”, „odchylenie patologiczne”, „dokładność diagnostyczna”. Oceniamy wyłącznie relacje w dostarczonych tabelach. Zwróć uwagę, że porównanie średnich osobnych list ma sens jako opis list, nawet kiedy połączenie par jest nieznane. Średnia różnica zaś jest wtedy wyrażalna jako różnica średnich tylko w modelu pełnych par jeden do jednego; jej rozkład i średnia bezwzględna nie są określone przez tę informację.

## A — trzy możliwe parowania

Każda kolumna Y jest permutacją liczb 2,4,6,8,10,12. Wszystkie średnie wynoszą 7 przy n=6. Potwierdzone są rozkłady list, lecz nie ich wzajemne połączenie.

| Możliwość | Różnice Y−X | Średnia podpisana | Suma bezwzględna | Średnia bezwzględna | Równe |
|---|---|---:|---:|---:|---:|
| Y1 | 0,0,0,0,0,0 | 0 | 0 | 0 | 6/6 |
| Y2 | 10,6,2,−2,−6,−10 | 0 | 36 | 6 | 0/6 |
| Y3 | 2,−2,2,−2,2,−2 | 0 | 12 | 2 | 0/6 |

W Y1 wszystkie punkty są na linii równości, w Y2 trzy są nad i trzy pod linią, tworząc linię opadającą; w Y3 trzy są nad i trzy pod linią naprzemiennie. Dla ucznia bez możliwości rysowania wystarczy lista par wraz z położeniem każdego punktu względem równości. Znak różnicy odpowiada temu położeniu, więc każdy z sześciu punktów jest możliwy do opisania dokładnie.

Odpowiedź redaktorowi: „Średnie list pozostają identyczne dla wszystkich prawidłowych permutacji żetonów. Wybór Y1 dałby sześć par równych, ale Y2 oraz Y3 nie dają żadnej. Potrzeba oryginalnego klucza przypisania kart do żetonów lub równoważnego zapisu ich tożsamości”. Nie rozstrzygamy, czy któryś z modeli jest bardziej prawdopodobny. Nie ma informacji o mechanizmie przypisania, dlatego nie liczymy prawdopodobieństwa konkretnej permutacji. Uczestnika należy pochwalić za zapis warunkowy, nawet jeśli nie potrafi narysować wykresu w skali.

## B — rozwiązanie

| Zestaw | Różnice | Średnia | Suma bezwzględna | Średnia bezwzględna | Równe |
|---|---|---:|---:|---:|---:|
| B−R | 3,3,3,3,3,3 | 3 | 18 | 3 | 0/6 |
| C−R | 0,0,0,0,0,0 | 0 | 0 | 0 | 6/6 |
| D−R | 5,3,1,−1,−3,−5 | 0 | 18 | 3 | 0/6 |
| E−R | 0,1,−1,1,−1,0 | 0 | 4 | 2/3 | 2/6 |

B i C rosną wraz z R, lecz B ma stałe przesunięcie +3. D maleje wraz z rosnącym R. W B oraz D średnia bezwzględna jest identyczna, ale rozkład różnic i kierunek zależności zupełnie inne. B nie ma ujemnych różnic, D ma trzy dodatnie i trzy ujemne. C i D mają taką samą średnią różnicę zero, ale C ma wszystkie wartości równe, D żadnej. To trzy osobne pary porównań, każda udowadnia niedostateczność jednej wybranej miary dla innego pytania.

E pokazuje jeszcze inny mechanizm: skrajne wartości są równe na odpowiednich kartach, lecz środkowe są zamienione parami. Wniosek oparty na pierwszym i ostatnim wierszu przeoczyłby cztery różniące się pary. Zapis „2/6 równe, przeciętna bezwzględna różnica 2/3 jednostki gry” jest odtwarzalny. Nie oznacza jakości żadnego rzeczywistego przyrządu.

Model odpowiedzi dla redaktora: „W sześciu potwierdzonych parach B i R zmieniają się w tym samym porządku. Każda wartość B przekracza R o trzy umowne żetony. Nie ma jednak par równych. To pokazuje, że stwierdzenie o kierunku nie jest stwierdzeniem o identyczności wartości”. Nie należy wprowadzać do tego zadania rzeczywistych progów, tolerancji, granic interpretacji ani porównań z danymi fizjologicznymi. Nie jest to pełna analiza zgodności pomiarów; gra służy wyłącznie wyjaśnieniu jednego problemu logicznego.

## C — rozwiązanie niepełnych kluczy

W chwili v1 istnieje sześć kart i sześć żetonów. Potwierdzono K1,K3,K5: wszystkie trzy pary równe, więc 3/3 wśród znanych połączeń. Nie oznacza to 100% równych w pełnym zbiorze. Na K2,K4,K6 pozostały wartości 3,5,7. Wypisujemy sześć możliwości (kolejność odniesienia X to 3,7,11):

| Przypisanie | Dodatkowe równe | Suma bezwzględna |
|---|---:|---:|
| 3,5,7 | 1 | 6 |
| 3,7,5 | 2 | 6 |
| 5,3,7 | 0 | 10 |
| 5,7,3 | 1 | 10 |
| 7,3,5 | 0 | 14 |
| 7,5,3 | 0 | 14 |

K6 z X=11 nigdy nie będzie równą parą, bo brak żetonu Y=11 wśród pozostałych. To ograniczenie zawęża możliwą liczbę równych par do 3–5/6. Nie ma podstaw do przyjęcia górnej lub dolnej granicy jako obserwowanego stanu. Średnia bezwzględna wszystkich sześciu par może przyjąć wartości 6/6, 10/6 lub 14/6; nie wszystkie liczby pomiędzy nimi są realizowalne przy danych żetonach. Uczeń może zapisać same wartości ułamkowe, bez zaokrąglania.

W t2 klucz daje K2=7, K4=3, K6=5, zatem rozpatrujemy piątą możliwość. Trzy pary równe, 3/6. Bezwzględna różnica w parach K2, K4, K6 to 4,4,6, razem 14, a średnia pełnego zbioru = 14/6 czyli 7/3. Wszystkie trzy poprzednio znane różnice pozostają zerowe. Nie zmieniono liczb na kartach, ujawniono połączenia. Wartość 3/3 w v1 i 3/6 w v2 ma inne mianowniki; pierwsza opisuje potwierdzone połączenia, druga pełny zbiór.

W t3 informacja K2=3 i K6=5 nie wystarcza do ustalenia nowej wersji. Jeżeli jest poprawną korektą i nadal obowiązuje jednorazowe wykorzystanie żetonów, K4 musiałoby otrzymać 7 zamiast 3. To inna permutacja (3,7,5). Ale wiadomość jest sprzeczna z v2 w odniesieniu do K2 i nie podaje statusu K4. Przykładowe pytanie: „Czy wiadomość t3 zastępuje zweryfikowany klucz t2 dla całego kompletu? Jeśli tak, proszę o dokument z pełnym przypisaniem trzech żetonów i identyfikatorem wersji”. Nie wysyłamy takiego pytania do żadnej realnej instytucji; to część ćwiczenia komunikacyjnego. Dopóki nie ustalimy odpowiedzi, zachowujemy t2 i odnotowujemy konflikt.

## D — wzorcowa redakcja

| Niepoprawny wniosek | Poprawka przykładowa |
|---|---|
| Równe średnie A = wszystkie pary równe | W A wszystkie średnie =7, lecz Y1 ma 6/6 równych, Y2 i Y3 po 0/6. Klucz nieznany. |
| Rosnąca linia B = wartości identyczne | B rośnie wraz z R, ale B−R=3 w każdej z sześciu par. |
| W C v1 tylko trzy karty | Istniało sześć kart i sześć żetonów; trzy z sześciu połączeń potwierdzono. |
| W C po zmianie klucza zmieniły się liczby | W t2 ujawniono wcześniej nieznane połączenia; wartości żetonów pozostały takie same. |

Notatka dla redaktora: „Wersja v1 składa się z trzech potwierdzonych par i trzech niepotwierdzonych przypisań. Ujawnienie klucza v2 umożliwiło policzenie 3/6 równych i średniej bezwzględnej 7/3. Wersja t3 jest niepotwierdzoną informacją sprzeczną z v2, wymaga wyjaśnienia. Proszę zachować cały ślad, nie zmieniać etykiet bez źródła”.

Notatka dla początkującego: „Na dwóch kartach X ma wartości 1 i 2, Y ma 4 i 5. Kiedy X rośnie, Y również rośnie, ale obie wartości Y są o trzy większe od X. Para może więc należeć do rosnącej linii, nie leżąc na linii równości”. To autorskie przykłady, nie materiały źródłowe. Podobny kontrprzykład można sformułować własnymi słowami.

## Rubryka 12 pkt

- **3 pkt:** A: sprawdzenie permutacji i średnich (1), poprawne trzy zestawy różnic (1), uzasadnienie braku potwierdzonego klucza i poprawny opis wykresów (1).
- **3 pkt:** B: prawidłowe różnice B,C,D (1), E z 2/6 i średnią 2/3 (1), oddzielenie kierunku od równości (1).
- **3 pkt:** C: trzy znane pary i sześć możliwości wraz z ograniczeniem 3–5/6 (1), poprawne 3/6 i 7/3 dla v2 (1), prawidłowe wyjaśnienie t3 i zachowanie śladu (1).
- **3 pkt:** D: poprawione cztery twierdzenia (1), notatka z identyfikatorami i wersją (1), zrozumiały kontrprzykład dla początkującego (1).

Błąd zaokrąglenia nie pozbawia punktu za poprawny ułamek i mianownik. Punktacja pozostaje niezależna od urządzenia, języka materiału dodatkowego, wyboru alternatywy tekstowej i wyniku samokontroli GIFT. Po korekcie uczestnik oddaje drugą wersję z oznaczeniem zmiany i krótkim uzasadnieniem. Nie usuwamy pierwszej karty.

## H5P i dostępność

[Schemat SVG](../../assets/36_1_pary_zgodnosc_i_slad.svg) oraz [pakiet H5P](../../h5p/36_1_cztery_etapy_parowania.h5p) przedstawiają cztery warstwy: lista, para, różnica, korekta. Hotspoty i suwak pokazują kolejne objaśnienia, animacja GIF jest krótka i opcjonalna. Trzy pytania sprawdzają odróżnienie list od par, kierunku od równości oraz informacji o wiedzy od zmiany planszy. Każde ma trzy możliwości i informację zwrotną. Alternatywa: odpowiedzi na kartach A–D podane w kluczu. Nie oceniaj możliwości użycia myszy. Przed wdrożeniem sprawdzić klawiaturę, dostępność czytnika i działanie bibliotek w docelowym środowisku. Nie wykonywano importu ani testu Moodle.

Źródła terminologiczne [NIST TN1297](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-d1-terminology) i [NIST Measurement Uncertainty](https://www.nist.gov/itl/sed/topic-areas/measurement-uncertainty) stanowią kontekst pojęciowy. Wymyślone karty, ilustracje i obliczenia są materiałem autorskim. Nagrania wymienione w zadaniu są odnośnikami; nie skopiowano ich ani nie potwierdzono odtwarzania.
