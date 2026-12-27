# 4.2 — Dwa czynniki i minor: klucz oraz samoocena

Sprawdź po samodzielnym rozwiązaniu. Wszystkie liczby odnoszą się do fikcyjnych papierowych plansz, nie wyników laboratoryjnych. Wartość przewidywana przy założeniu iloczynowym nie jest odzyskaną wartością źródłową. Rozdziel czynnik, iloczyn, status pola i przyjętą normalizację.

## Stacja A

1. a(A)=1, a(B)=6/4=3/2, a(C)=8/4=2; b=(4,6,10). Wiersz A jest z definicji równy b; wiersz B: 6,9,15; wiersz C: 8,12,20. Każdy iloczyn zgadza się z pełnymi wpisami. Nie potrzebowaliśmy innych zmiennych ani mechanizmów. Jest to konstrukcja dwóch list, których iloczyn zewnętrzny odtwarza papierową tablicę. Wskazanie tych list jest świadectwem rozdzielności.
2. Minory: dla A,B i 1,2 mamy 4·9−6·6=36−36=0. Dla A,B i 1,3 mamy 4·15−10·6=60−60=0. Dla A,C i 1,2: 4·12−6·8=48−48=0. Dla A,C i 1,3: 4·20−10·8=80−80=0. Wspólna niezerowa kotwica umożliwia obliczenie pozostałych pól z pierwszego wiersza i pierwszej kolumny. Ponieważ wszystkie cztery przewidywane pola są zgodne, konstrukcja z A.1 pokrywa całą tablicę. Nie chodzi wyłącznie o liczbę sprawdzonych prostokątów, lecz o to, że każdy niekotwicowy element ma własne sprawdzenie.
3. Dla B,C i 2,3 minor: 9·20−15·12=180−180=0. Wynik wynika z pełnej rozdzielności, którą już wykazano. Nie zastępuje jednak kompletnego dowodu: można byłoby zmienić wpis A1, a ten prostokąt nie zmieniłby się wcale. Wówczas obliczony minor pozostałby zerowy nawet przy sprzeczności z rozdzielnością pełnego prostokąta. Zgodność fragmentu nie przenosi się automatycznie na brakujące w sprawdzeniu pola.
4. Przyjmując t=4, a staje się (4,6,8), b=(1,3/2,5/2). Wszystkie iloczyny: (4,6,10), (6,9,15), (8,12,20). W tej normalizacji b(1)=1, lecz żadne pole M się nie zmieniło. Jest to dokładnie to samo rozdzielenie pod względem macierzy, w innym zapisie czynników. Nie uzasadnia wyboru jednej listy jako rzeczywistego mechanizmu.
5. Przy C3=21 minor z A,C oraz 1,3 wynosi 4·21−10·8=84−80=4, więc postać jednego iloczynu niemożliwa. Minor z A,B oraz 1,2 nadal wynosi 0. Kontrprzykład dotyczy całej zmienionej tablicy, mimo że pierwsze dwa wiersze pozostały rozdzielne. Nie można uznać C3 za błędne wyłącznie opierając się na tym warunku; stwierdzamy konflikt z modelem.
6. W prostokącie (4,6), (6,9) iloczyny krzyżowe wynoszą 36 i 36. Sumy krzyżowe: 4+9=13 oraz 6+6=12. Zatem tablica spełnia warunek iloczynowy, ale nie warunek addytywny. Nie są to równoznaczne warunki. Zadanie nie przypisuje tej różnicy żadnej interpretacji biologicznej, jedynie rozróżnia postać algebraiczną dwóch rodzin tabel.

## Stacja B — zera

1. A1=0 nie może być mianownikiem. Wybierz B1=2, a(B)=1, b=(2,4,6), a(C)=3/2, a(A)=0. Iloczyn daje pierwszy wiersz zerowy, drugi 2,4,6 i trzeci 3,6,9. To rozdzielenie z listą wierszową niezerową jako całością, chociaż jeden z jej elementów jest zerem. Nie wolno usunąć całej tablicy tylko dlatego, że pierwsze pole nie nadaje się na kotwicę.
2. Tablica ma rząd jeden: istnieje jawne iloczynowe rozdzielenie i co najmniej jedno pole jest niezerowe, np. B1=2. Macierz zerowa ma rząd zero — wszystkie jej kolumny są zerowe. Minory 2×2 są zerowe zarówno dla rank-one, jak i dla macierzy zerowej. Aby spośród tych przypadków wskazać dokładnie rząd jeden, potrzebujemy testu niezerowego pola.
3. Po zmianie A2=1 minor A,B i 1,2 daje 0·4−1·2=−2. Równość iloczynów krzyżowych nie zachodzi. Jeden składnik wyrażenia jest zerowy, drugi nie. Nie można uznać minora za zerowy na podstawie samej obecności zera w jednej komórce. Tabela nie jest już iloczynem dwóch list.
4. Możemy przyjąć A2=2 jako kotwicę: a=(1,3/2,5/2), b=(0,2,4). Zerowy czynnik b(1) daje zero w całej pierwszej kolumnie, niezależnie od a(i). Pozostałe wartości zachowują relację proporcjonalności. Ta konkretna lista wybrała normalizację a(A)=1. Inna dopuszczalna normalizacja nadal ma b(1)=0, ponieważ skaluje zero przez niezerową liczbę.
5. Po zmianie C1=1 sprawdź wiersze A,C i kolumny 1,2. Minor 0·5−2·1=−2. Jeśli dwa niezerowe a(A),a(B) mają w pierwszej kolumnie zero, to wspólny b(1) musi wynosić zero. Przy tej samej liście kolumnowej nie możemy w jednym dalszym wierszu wprowadzić dodatniej wartości, nie naruszając modelu. Nie jest to dowód, która z liczb jest źródłowo pomylona.
6. Przykład tablicy zerowej: a=(0,0), b=(1,2); również a=(2,3), b=(0,0). Oba iloczyny dają cztery zera. Nie ma niezerowej kotwicy, więc nie da się ustalić czynników poprzez dzielenie. W niezerowym przypadku czynnik może być normalizowany względem niezerowego elementu; w zerowym przypadku całe rodziny wektorów jednej strony mogą pozostać niezidentyfikowane. Nie wolno wnioskować o niezerowym rank-one tylko dlatego, że wszystkie minory są zerowe.

## Stacja C — skala między blokami

1. Lewy górny blok: 4·9−6·6=0. Prawy dolny blok: 10·30−15·20=0. Lokalne rozdzielenia: a(A)=1,a(B)=3/2 dla b(1)=4,b(2)=6; a(C)=1,a(D)=2 dla b(3)=10,b(4)=15. Każdy blok można lokalnie wyjaśnić jednym iloczynem, ale obie normalizacje wybrano niezależnie. Potrzebna jest jeszcze relacja skali między nimi, aby ustalić nieznane pola krzyżowe.
2. Pierwsza pełna tablica (a=(1;1,5;1;2), b=(4,6,10,15)):
   - A: (4; 6; 10; 15);
   - B: (6; 9; 15; 22,5);
   - C: (4; 6; 10; 15);
   - D: (8; 12; 20; 30).
   Druga z a=(1;1,5;2;4), b=(4;6;5;7,5):
   - A: (4; 6; 5; 7,5);
   - B: (6; 9; 7,5; 11,25);
   - C: (8; 12; 10; 15);
   - D: (16; 24; 20; 30).
   Wpisy widoczne w obu blokach są identyczne; wszystkie pola nieznane poza nimi zmieniły wartości. Zatem dwa zupełne rozdzielenia są zgodne z tymi samymi obserwowanymi fragmentami, ale nie są tą samą pełną tablicą.
3. Globalne skalowanie a przez t oraz b przez 1/t nie zmienia żadnego pola, także tych między blokami. Tutaj zmieniono tylko czynniki drugiego bloku, więc np. A3 zmienia się z 10 na 5, a D1 z 8 na 16. Widoczne C3 pozostaje 10, ponieważ skala a(C) została zwiększona tyle razy, ile b(3) zmniejszona. Różnica dotyczy względnej skali między blokami, nie tylko umowy normalizacji całej tablicy.
4. A3=5 oznacza przy a(A)=1, że b(3)=5. Z C3=10 otrzymujemy a(C)=2, z D3=20 a(D)=4; b(4)=15/2=7,5. a(B)=1,5, b(1)=4 i b(2)=6 jak wcześniej. Wynika druga tablica C.2. Dodatkowe pole pomiędzy blokami ustala względną skalę w tym modelu. Nadal można globalnie przeskalować wszystkie czynniki i uzyskać identyczną pełną tablicę. Nie usunięto tej globalnej swobody przez jedno pole, tylko ustalono powiązanie dwóch wcześniej niezależnych normalizacji.
5. A3=8 odrzuca obie wcześniejsze kompletacje. Przy b(3)=8 otrzymujemy a(C)=10/8=5/4, a(D)=20/8=5/2, b(4)=15/(5/4)=12. Możemy przyjąć a=(1;1,5;1,25;2,5), b=(4,6,8,12). Widoczny górny blok pozostaje taki sam, a C,D w kolumnach 3,4 mają odpowiednio 10,15 oraz 20,30. A3=8 jest zgodne z tymi nowymi listami. To odrzucenie dwóch konkretnych tablic nie jest odrzuceniem iloczynowej postaci.
6. Przykładowe podsumowanie: „Potwierdzone pola to dwa bloki diagonalne, dodatkowo A3, jeśli jest jawnie wpisane. Pozostałe uzupełnienia zależą od założenia iloczynowego. Względną skalę może rozstrzygać połączenie z blokiem; globalną skalę czynników ustalono umownie przez a(A)=1.” Zastąpienie znaków zapytania iloczynami bez statusu likwiduje różnicę między założeniem a obserwacją. Nie można wówczas uczciwie wykorzystać uzupełnionych pól jako dodatkowego niezależnego potwierdzenia modelu.

## Stacja D — pętla bez pełnego minora

1. Każde dwa wiersze dzielą tylko jedną znaną kolumnę: A i B kolumnę 2, B i C kolumnę 3, A i C kolumnę 1. Nie ma pełnego znanego prostokąta 2×2. Nie wykryliśmy sprzecznego pełnego minora, ale nie wykonaliśmy testu pełnej macierzy. Potrzebujemy zbadać pozostałe relacje warunkowe.
2. a(A)=1, b1=2,b2=4. Z B2=6 mamy a(B)=6/4=3/2, a z B3=9 wynika b3=9/(3/2)=6. Z C3=12 wynika a(C)=2. Przewidywane C1=2·2=4, zgodne. Pełne warunkowe wiersze to (2,4,6), (3,6,9), (4,8,12). Trzy znaki zapytania mają warunkowe odpowiedzi A3=6, B1=3, C2=8; status pól pozostaje niepotwierdzony.
3. Po zmianie C1=5 wszystkie poprzednio ustalone czynniki z pozostałych pięciu wpisów pozostają takie same. Dają C1=4, sprzecznie z nowym 5. Normalizacja a(A)=1 jest dozwolona, ponieważ A1,A2 są niezerowe. Żadne globalne przeskalowanie nie zmieni iloczynu C1=4. Zatem nie istnieje dodatnia rozdzielna kompletacja wszystkich sześciu liczb mimo braku w pełni znanego minora 2×2.
4. Pętla: A1·B2·C3=2·6·12=144; A2·B3·C1=4·9·4=144. Po zmianie C1 na 5 prawa strona wynosi 180, lewa nadal 144. Jeśli każde pole ma postać iloczynu, oba iloczyny pętli są równe a(A)a(B)a(C)b(1)b(2)b(3). Nierówność jest więc bezpośrednim świadectwem niemożności iloczynowej kompletacji. W przeciwieństwie do minora 2×2 wykorzystujemy tu trzy wiersze i trzy kolumny, po dwa znane pola na każdym wierszu. Nie trzeba uzupełniać żadnego brakującego pola, by wykazać konflikt.
5. Z A1=2,A2=4,B2=6,B3=9 pozostają b1=2,b2=4,b3=6 oraz a(B)=3/2. Z C1=5 mamy a(C)=5/2. Wtedy C2=10 i C3=15, A3=6, B1=3. Pełna warunkowa tablica: (2,4,6), (3,6,9), (5,10,15). Usunięcie ograniczenia C3 pozwoliło na zgodne przewidywanie innego wyniku, ale nie potwierdziło wcześniejszej C3=12 — wiemy, że była sprzeczna z tym zestawem pozostałych danych. Gdyby nie znano historycznej wartości, nie wolno byłoby twierdzić, że zrekonstruowano ją jako fakt.
6. Notatka: „W D1 żaden prostokąt 2×2 nie jest kompletny; nie rozstrzyga to jeszcze istnienia rozdzielenia. D4 wykazuje sprzeczność 144 wobec 180 na pętli, bez dopisywania brakujących pól. D5 przewiduje C3=15 przy założeniu iloczynowości, nie odczytuje tej wartości z dokumentu.” Każde zdanie podaje odrębny poziom twierdzenia. Uczymy się sprawdzać model oraz jawnie wskazywać, kiedy działa jedynie warunkowo.

## ✅ Samoocena bez punktów

- **Wyjaśniam samodzielnie:** odróżniam niezerową kotwicę, zerowy minor, pełne rozdzielenie i skalowanie czynników; potrafię skonstruować dwa różne pełne modele z tych samych niepełnych bloków i sprawdzić pętlę iloczynową.
- **Potrzebuję jednego przykładu:** wracam do W, następnie A.5 lub C.2; za każdym razem zapisuję, czy dane pole było podane, czy warunkowo wyliczone z modelu.
- **Wracam do teorii:** gdy utożsamiam zgodność jednego prostokąta z pełną tablicą, traktuję zero jak nieznane albo wykorzystuję hipotetyczne uzupełnienie jako dowód, rozwiązuję ponownie B i D. Nie przenoszę matematycznych czynników na diagnostykę lub laboratoryjne wnioskowanie.
- Zadanie końcowe: napisz własną tablicę rank-one i drugą niepełną tablicę bez pełnego prostokąta, w której pętla narusza warunek iloczynu. Zaznacz jawnie wpisy źródłowe i warunkowe.

Przejdź do [12 pytań samosprawdzenia](4_2_praktyka_dwa_czynniki_i_minor_samosprawdzenie.gift).
