# 4.12 — Klucz i samoocena: niezmiennik wspólnej skali

Wszystkie liczby odnoszą się do fikcyjnych papierowych katalogów, bez jednostek fizycznych. Porównujemy algebraiczną relację q przy wspólnej transformacji afinicznej. Nie wyznaczamy klinicznych parametrów lub wskaźników z, norm, progów, interpretacji badań ani rzeczywistych procedur. Jeżeli otrzymałeś ułamki lub przybliżenia, sprawdź przede wszystkim regułę przekształcenia i podstawę odniesienia.

## 1. Przesunięcie i mnożenie

| Wersja | x | m | s | x−m | q |
|---|---:|---:|---:|---:|---:|
| K | 18 | 10 | 4 | 8 | 2 |
| K1 | 25 | 17 | 4 | 8 | 2 |
| K2 | 36 | 20 | 8 | 16 | 2 |
| K3 | 43 | 27 | 8 | 16 | 2 |

W K1 przesuwamy wszystkie liczby o siedem. Średnia wzrasta o siedem, różnica x−m pozostaje osiem i odchylenie standardowe nie zmienia się. W K2 mnożnik dwa skaluje wszystkie liczby i odchylenie standardowe; różnica zwiększa się dwukrotnie. W K3 łączymy obie operacje. W każdej wersji q pozostaje równe dwa. 

Możliwy dodatkowy przykład: transformacja x'=3x−4 daje x'=50, m'=26, s'=12, czyli q=24/12=2. Własny przykład powinien zachować tę samą funkcję dla wszystkich wartości. Mnożnika nie stosuje się tylko do jednej kolumny. Uzasadnienie: po odjęciu średniej przesunięcie b znika, a pozostały mnożnik a skraca się z takim samym dodatnim mnożnikiem w mianowniku. W tym argument nie zależy od konkretnych liczb. 

Jeżeli uczestnik napisał, że q jest niezmienne dlatego, że x i m zmieniają się jednakowo, warto poprosić o doprecyzowanie: w K2 przyrost obu liczb nie jest jednakowy, lecz różnica skaluje się tak samo jak odchylenie standardowe. Jest to inny powód niż znikanie wspólnego przesunięcia. Obie zależności występują w transformacji K3. Nie jest to ogólne twierdzenie o każdej zmianie zapisu, tylko o jednej wyraźnie określonej rodzinie funkcji.

## 2. Błędne połączenie skal

| Wersja | x | m | s | q |
|---|---:|---:|---:|---:|
| L, oryginał | 10 (stara) | 6 (stara) | 2 (stara) | 2 |
| L', poprawna | 37 (nowa) | 21 (nowa) | 8 (nowa) | 2 |
| X, mieszana | 37 (nowa) | 6 (stara) | 2 (stara) | 15,5, formalnie |
| Y, mieszana | 37 (nowa) | 21 (nowa) | 2 (stara) | 8, formalnie |

W poprawnej wersji x' = 4·10−3 =37, m'=4·6−3=21, s'=4·2=8; q'=16/8=2. Mieszana wersja X zawiera różnicę 31 i formalny iloraz 31/2=15,5. W Y różnica jest już obliczona we wspólnej osi: 37−21=16. Jednak mianownik nadal pochodzi ze starej skali, stąd formalny iloraz 8, który nie odpowiada q ani w starej, ani w nowej skali. 

Możliwa korekta: „Wzór przekształcenia zastosowano tylko do części informacji, dlatego końcowy iloraz nie opisuje określonej relacji w tym katalogu. Po przejściu wszystkich wartości na wspólną skalę otrzymujemy q=2”. Nie oceniamy wiarygodności autora zapisu ani wartości obiektu. Wskazujemy dokładnie kolumnę, której podstawa nie jest zgodna. 

Kiedy patrzysz na ostatnie dwie linie, nie nazywaj ich wynikami błędnymi jedynie ze względu na wysokie wartości. Błąd wynika z połączenia niezgodnych opisów. Jeśli ktoś uzyskałby nawet przypadkiem liczbę 2 z niezgodnych pól, nadal nie byłoby uzasadnienia interpretacji. Najpierw ustalamy kompatybilność relacji, potem obliczamy. Rachunek jest narzędziem, które nie usuwa braku definicji.

## 3. Odwrócenie zwrotu

Pierwotnie x=10, m=8, s=2, q=1. Funkcja x'=20−x daje x'=10, m'=12, s'=2. Nowe q'=(10−12)/2=−1. Wartość bezwzględna pozostała równa jeden, znak uległ odwróceniu. Średnia przesunęła się na drugą stronę x względem nowej osi. Nie jest to ujemny rozrzut: odchylenie standardowe nie przyjmuje ujemnej wartości.

Druga funkcja x'=30−3x daje x'=0, m'=6, s'=6. Iloraz (0−6)/6=−1. Tutaj odchylenie standardowe zwiększyło się trzykrotnie, lecz znak q ponownie zmienił się na przeciwny. Wartości x=10 i m=8, które pierwotnie spełniały x>m, po obu przekształceniach spełniają x'<m'. Jest to cecha funkcji malejącej, nie zmiana treści papierowego obiektu.

Narysuj dwie osie: na pierwszej m=8 po lewej i x=10 po prawej. Na drugiej dla pierwszej funkcji x'=10 po lewej i m'=12 po prawej. Odległość od średniej bez znaku została zachowana, natomiast porządek jest przeciwny. W drugim przekształceniu odległość bezwzględna zwiększyła się w tej samej proporcji co s, dlatego bezwzględny iloraz się zachował. Wniosek: przy a<0 otrzymujemy q'=−q, a przy a>0 q'=q. Przy zerowym q oba zapisy są równe liczbowo, ale nie dowodzi to zachowania kierunku dla pozostałych liczb.

## 4. Nieliniowa relabelizacja

Oryginalny katalog N to 1,2,3,4. Średnia wynosi 2,5. Odchylenia od niej to −1,5, −0,5, +0,5, +1,5. Suma kwadratów wynosi 5, a średnia kwadratów 5/4=1,25. Odchylenie standardowe to √1,25≈1,118. Dla x=4 otrzymujemy q=1,5/√1,25≈1,342.

Po zastąpieniu wszystkich liczb ich kwadratami nowy katalog to 1,4,9,16. Średnia wynosi 30/4=7,5. Odchylenia −6,5, −3,5, +1,5, +8,5 mają kwadraty 42,25;12,25;2,25;72,25, łącznie 129. Średnia kwadratów to 129/4=32,25, s'=√32,25≈5,679. Dla nowego x=16 otrzymujemy q'=(16−7,5)/√32,25≈1,497.

| Oś | Lista | Odstępy |
|---|---|---|
| Pierwotna | 1,2,3,4 | 1,1,1 |
| Kwadraty | 1,4,9,16 | 3,5,7 |

Kolejność pozostaje zgodna: pierwsza karta jest nadal najmniejsza, ostatnia największa. Jednak odległości zmieniły się nieproporcjonalnie. Nie istnieje jeden dodatni mnożnik, który zamieniałby wszystkie odstępy 1 na 3,5,7 jednocześnie. W konsekwencji rozrzut i różnica od średniej nie skalują się wspólną stałą. W tej konkretnej sytuacji q różni się, mimo identycznego porządku. Nie oznacza to, że każda nieliniowa transformacja musi zmienić każdy q, tylko że nie ma ogólnej gwarancji z twierdzenia o wspólnej funkcji afinicznej. Jeśli nie zgadzają się ostatnie cyfry przybliżenia, porównaj wzory z pierwiastkiem.

## 5. Brak lub zerowy rozrzut

| Katalog | Informacja o s | q |
|---|---|---|
| O1 | s=0 | nieokreślone |
| O2 | brak s | nieustalone |
| O3 | s=2 | 0 |
| O4 | s'=0 | nieokreślone |

O1 zawiera trzy równe wartości. Średnia pięć i rozrzut zero to znane własności całej listy. Nie możemy podzielić zera przez zero i nazwać tego wynikiem q=0. O2 nie podaje s, więc nawet jeśli x=m, nie wiemy, czy mianownik jest dodatni. Jeśli s byłoby np. 2, iloraz wyniósłby zero; jeśli s=0, nie byłby określony. To dwa dopuszczalne scenariusze, nie odzyskana informacja. O3 ma dodatnie s i x=m, dlatego q=0. O4 ma x'=9 i m'=9, s'=0; zamiana wszystkich liczb w jedną stałą usuwa rozrzut. Nie można stosować twierdzenia o niezmienniku z dodatnim mnożnikiem do funkcji stałej.

W tabeli nie należy zastępować obu napisów „nieokreślone” i „nieustalone” przez liczbę zero. Przy braku informacji można później otrzymać dodatnie s, ale w przypadku ustalonego s=0 iloraz przy tej definicji nie istnieje. Jedynie O3 ma określoną wartość q=0. To jest matematyczne rozróżnienie, nie metoda oceny jakichkolwiek badań.

## 6. Dwa katalogi i notatka

P: q=(12−10)/2=1. Q: q=(24−20)/4=1. R: q=(12−10)/5=0,4. Dodatnia transformacja x'=2x daje zgodność wszystkich trzech liczb P oraz Q. Jednak nie wiemy, czy pełny katalog Q powstał w wyniku tej transformacji całej listy P. Dwa różne zbiory mogą mieć takie same podane średnie i odchylenia standardowe, nie będąc przekształceniem tych samych kart. Ustalenie tożsamości wymagałoby dalszej informacji o katalogach. Sama zgodność trzech liczb udowadnia jedynie istnienie arytmetycznie zgodnej reguły dla podanych danych, nie jej rzeczywiste zastosowanie w nieznanej historii.

Przykład własny: S ma x=9, m=6, s=1, więc q=3. T ma dokładnie to samo x i m, ale s=3, więc q=1. Nie ma sprzeczności: różnica wynosi trzy w obu, lecz odniesienie do rozrzutu inne. 

Notatka: „P i Q mają q=1, a podane trzy wielkości są zgodne z przekształceniem przez mnożnik dwa. Nie ustalono tożsamości pełnych katalogów ani historii przeliczenia. P i R mają równą różnicę x−m, lecz inny rozrzut odniesienia, dlatego ich q się różnią”. Tak sformułowana notatka oddziela fakt rachunkowy od hipotezy dotyczącej źródła. Nie ustanawia rzeczywistej normy ani kryterium klinicznego.

## Rubryka samodzielności

| Obszar | Już potrafię | Jeszcze ćwiczę |
|---|---|---|
| Wspólna skala | Przekształcam x,m,s | Stacja 1 |
| Spójność pól | Wykrywam mieszanie skal | Stacja 2 |
| Znak | Uzasadniam moduł mnożnika przy s | Stacja 3 |
| Nieliniowość | Odróżniam kolejność od odstępów | Stacja 4 |
| Brak lub zero | Rozróżniam statusy | Stacja 5 |
| Tożsamość | Nie utożsamiam zgodnego q z katalogiem | Stacja 6 |

Nie ma oceny punktowej. Wybierz najsłabiej wyjaśnioną umiejętność i ponów odpowiednią stację na własnych papierowych liczbach. W ramach transferu opisz dwie transformacje: dodatnią i ujemną, obie na tej samej fikcyjnej tablicy. Sformułuj wniosek tak, aby odbiorca wiedział, które liczby się zmieniły, a które relacje się zachowały.

### Dodatkowy transfer: identyczne q i utracone informacje

Własne zakończenie warsztatu może obejmować porównanie dwóch trzywierszowych kart o identycznych q po dodatnim przekształceniu, np. wpisów z katalogu K i K3. Zasłoń w obu tabelach informacje o wyjściowych wartościach x, m i s, pozostawiając tylko q. Poproś samego siebie o odtworzenie pierwotnego x. Nie jest to możliwe z samego q, ponieważ wiele dodatnich transformacji pozostawia tę relację niezmienioną. Dopiero po ponownym odsłonięciu m oraz s można odzyskać x za pomocą równania x=m+s·q. Nie wykonujemy tego na żadnym rzeczywistym zapisie. W fikcyjnym modelu widać, że zaleta niezmiennika, czyli niezależność od wspólnej dodatniej zmiany skali, jest równocześnie ograniczeniem informacji o samych wartościach. Zależnie od pytania potrzebne są inne pola raportu.
