# 5.2 🔑 Klucz formujący: droga, ruch i pauza

Wszystkie wartości są umownymi wielkościami w grze papierowej. Odpowiedzi nie stanowią rekonstrukcji żadnego obrazu ani instrukcji rzeczywistego pomiaru. Nie oceniaj zdrowia lub kompetencji klinicznych; punkty samooceny mają wskazać wyłącznie miejsca do powtórki. Korzystaj z tabel, nawet jeśli samodzielny wynik udało się uzyskać w pamięci. Rozpisanie składników pozwala dostrzec błędy ukryte przez przypadkowo poprawną sumę.

## Stacja 1 — sumy i odcinki

| Karta | d1 | d2 | droga łączna | czas odcinka 1 | czas odcinka 2 | cały czas | połowa drogi |
|---|---:|---:|---:|---:|---:|---:|---:|
| R | 8 | 8 | 16 | 4 | 4 | 8 | 8 |
| S | 10 | 6 | 16 | 5 | 3 | 8 | 8 |
| T | 3 | 9 | 12 | 1,5 | 4,5 | 6 | 6 |
| W | 8 | 12 | 20 | 4 | 6 | 10 | 10 |

Jedynie R ma obie drogi równe połowie ich sumy. W S połowa 16 wynosi 8, lecz pierwszy odcinek wynosi 10, a drugi 6. W T i W połowa jest analogicznie średnią arytmetyczną odcinków. Czas dla drogi R i S wynosi 8 żetonów, więc ten jeden wynik nie pozwala rozpoznać, którą z dwóch kart wybrano. Wniosek o długości w pierwszą stronę wymaga dodatkowego warunku albo bezpośrednio podanej długości. Jeśli znamy całkowitą długość i pierwszy odcinek, można odjąć go od całkowitej drogi, uzyskując drugi. Nie ma powodu, żeby w tym przypadku dzielić sumę przez dwa, ponieważ informacja o jednym odcinku już jest dostępna.

Porządek drogi łącznej rosnący: T, R=S, W. Porządek d1: T, R=W, S. R i W mają ten sam d1, ale różny d2 i czas całkowity; R i S mają równe sumy, ale różny pierwszy odcinek. Nowa karta V z dwoma równymi odcinkami może mieć d1=d2=6, łącznie 12 i T=6. Zatem V i T są równoważne dla porównania całego obiegu, nie dla porównania szczegółowej trasy. W tej rodzinie wystarczy znać d1 (albo czas pierwszego odcinka przy znanej regule) by odróżnić R i S. W innej rodzinie z nieznanymi prędkościami sam czas pierwszego odcinka mógłby nie wystarczyć. To dlatego wyjaśnienie musi wskazać warunki gry.

Jeśli Twój wynik d1 dla S wyniósł 8, prawdopodobnie pomyliłeś połowę sumy z pierwszym odcinkiem. Jeśli całkowity czas R wyniósł 4, obliczono czas tylko jednej strony. W każdym przypadku rozdziel etykietę wielkości od liczby. Odpowiedź „8” może występować w kilku różnych kolumnach i nie oznacza to, że te kolumny opisują ten sam obiekt.

## Stacja 2 — efektywna szybkość

| Model | d1 | d2 | czas 1 | czas 2 | suma drogi | czas razem | szybkość efektywna | zwykła średnia szybkości |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| M | 8 | 8 | 2 | 4 | 16 | 6 | 8/3 | 3 |
| N | 8 | 8 | 2 | 2 | 16 | 4 | 4 | 4 |
| O | 4 | 12 | 2 | 3 | 16 | 5 | 16/5 | 3 |

M: czasy wynikają z 8/4=2 i 8/2=4. Średnia dwóch reguł ruchu to (4+2)/2=3, ale całkowita droga podzielona przez całkowity czas daje 16/6=8/3. Różne szybkości dotyczyły różnych długości czasu, mimo że odcinki miały równe długości. Średnia efektywna waży szybkość proporcjonalnie do trwania odcinka: (4×2+2×4)/(2+4)=16/6. W O czasy 4/2=2 oraz 12/4=3; efektywna szybkość 16/5=3,2, a prosta średnia wartości 2 i 4 to 3. Tym razem szybszą regułę stosowano dłużej, więc średnia efektywna różni się od zwykłej w przeciwnym kierunku niż dla M. W N reguła jest stała, więc oba wyniki wynoszą 4.

Karta Q może mieć dwa równe odcinki po 8, stałą szybkość 16/6=8/3, a zatem czas odcinka 8/(8/3)=3. Łącznie czas 6. M ma czas 2 i 4, Q ma 3 i 3. Oba warianty mają całkowitą drogę 16 i inny rozkład czasu. Nie można z równej efektywnej szybkości wnioskować o równych szybkościach w każdym odcinku. Jeżeli w Q wybierzesz odcinki o innych długościach, ale pozostawisz łącznie 16 i stałą szybkość 8/3, również zachowasz czas całkowity. W tej grze wystarczy wyjaśnić własny wybór. W szczególności nie zmieniaj reguły M na 3 tylko dlatego, że średnia wartości 4 i 2 wynosi 3.

W razie różnicy w rachunku sprawdź, czy podzielono sumę drogi przez sumę czasów, a nie przez liczbę odcinków. Zwykła średnia dwóch liczb może mieć własne znaczenie jako średnia dwóch etykiet, lecz nie odpowiada definicji szybkości całej trasy. Równoważność dwóch modeli trzeba nazwać w odniesieniu do wybranej wielkości.

## Stacja 3 — oczekiwanie

| Model | d | droga łączna | czas ruchu | pauza | cały czas |
|---|---:|---:|---:|---:|---:|
| A | 7 | 14 | 7 | 0 | 7 |
| B | 6 | 12 | 6 | 1 | 7 |
| C | 4 | 8 | 4 | 3 | 7 |
| D | 5 | 10 | 5 | 0 | 5 |

A, B i C mają czas całkowity 7, ale każda inny czas ruchu. W A cały obieg opisuje wyłącznie ruch, w pozostałych pojawia się dodatkowa pauza. Pauza nie dodaje kroków do geometrycznej drogi w regule zadania. Nie jest też odcinkiem trasy. Przy rozpatrywaniu karty E znamy T=8 i założenie o symetrii przy szybkości 2. Czas ruchu równy jest T minus pauza; droga całkowita dwa razy czas ruchu; d równe połowie drogi całkowitej. Zatem:

| pauza | czas ruchu | droga łączna | d |
|---:|---:|---:|---:|
| 0 | 8 | 16 | 8 |
| 1 | 7 | 14 | 7 |
| 2 | 6 | 12 | 6 |
| 3 | 5 | 10 | 5 |

Cztery możliwe wartości d to 8,7,6,5 pod konkretnymi warunkami tabeli. Brak pauzy potwierdzony daje 8, pauza 2 daje 6. Nie znamy częstości występowania żadnego przypadku, więc nie przydzielamy im równych prawdopodobieństw ani nie wybieramy z góry wartości środkowej jako najbardziej prawdopodobnej. Jeśli w swoim rozwiązaniu napisałeś po prostu „d wynosi 8”, wskaż, że uzyskałeś wynik jedynie dla przypadku pauzy zero, a nie dla wszystkich wariantów. Górna granica listy nie jest potwierdzoną obserwacją. Możemy zachować całą listę i później ją zawęzić po uzupełnieniu informacji. Nie odtwarzamy brakujących danych wstecz jako faktów.

## Stacja 4 — rodzina rozwiązań

Warunki wymagają dwóch dodatnich całkowitych długości, każdej najwyżej 9, oraz sumy 14. Możliwe pary:

| d1 | d2 | czas łączny |
|---:|---:|---:|
| 5 | 9 | 7 |
| 6 | 8 | 7 |
| 7 | 7 | 7 |
| 8 | 6 | 7 |
| 9 | 5 | 7 |

Długości poniżej 5 nie spełniają warunku, ponieważ druga długość musiałaby przekroczyć 9. Powyżej 9 nie wolno wyjść zgodnie z regułą. Para (7,7) jest symetryczna. Pary (5,9) i (9,5) mają tę samą sumę, ale odmienną kolejność; zapis uporządkowany odróżnia ich role. Korekta d1 co najmniej o 2 dłuższe od d2 pozostawia (8,6) i (9,5). W odrębnym wariancie d2=8 pozostawia jedynie (6,8). Nie łączymy dopisanego warunku z poprzednią niezależną wersją korekty, ponieważ polecenie tego nie wymaga i łączny zbiór byłby pusty.

Jeśli zamiast tego dopisano, że czas całkowity wynosi 7, nie byłaby to nowa informacja o rozkładzie długości, bo wszystkie poprzednie warianty mają taki sam czas. Powtórzenie konsekwencji już ustalonego warunku nie rozróżnia wariantów. Na odwrót, potwierdzenie kierunkowej nierówności lub wartości d2 jest informacją o składniku, którego nie określała suma. Jeżeli uczestnik znalazł jedną zgodną parę, wykazał jedynie możliwość, a nie jedyność. W tej stacji celem było wypisanie pełnej rodziny, dlatego sprawdź pierwszą i ostatnią dopuszczalną wartość d1 oraz wszystkie całkowite wartości pomiędzy nimi.

## Stacja 5 — czas i wersja raportu

| Wiadomość | start | odbiór | cały czas | pauza V1 | ruch V1 | pauza V2 | ruch V2 |
|---|---:|---:|---:|---:|---|---:|---:|
| L | 5 | 13 | 8 | 2 | 6 | 2 | 6 |
| M | 8 | 15 | 7 | 0 | 7 | 0 | 7 |
| N | 11 | 19 | 8 | ? | nieustalony | 3 | 5 |

Start i odbiór są oznaczeniami momentów w dzienniku gry, czas obiegu to ich różnica. L i N mają taki sam czas całkowity, M ma czas krótszy. Po potwierdzeniu pauzy N czas ruchu wynosi odpowiednio L 6, M 7, N 5, czyli porządek rosnący N,L,M. Wcześniejszy porządek całego czasu rosnący M,L=N dotyczył innej wielkości. Gdy w nowym modelu wprowadzono symetrię i szybkość 2 na obu odcinkach, całkowita długość drogi wynosi odpowiednio 12, 14 i 10, a d w każdą stronę 6,7,5. Czas ruchu i wartość d mają w tym szczególnym modelu takie same liczby, lecz są innymi wielkościami w innych umownych jednostkach. Wynika to z relacji dwóch odcinków i przyjętej szybkości 2, a nie z uniwersalnej równości.

V1: „Czasy obiegu L=8, M=7, N=8; czasy ruchu L=6, M=7, N nieustalony, długości tras nieznane”. V2: „Potwierdzono pauzę N=3, zatem ruch N=5. Przy nowo określonej regule 2 kroków na żeton i równości odcinków, długości jednokierunkowe L=6, M=7, N=5”. Jeśli w V1 wpisano długości na podstawie samych czasów, trzeba naprawić opis. Nie możemy udawać, że później określone warunki były obecne w wcześniejszej wersji. Różnica jest ważna dla przejrzystości procesu edukacyjnego i możliwości odtworzenia obliczenia.

## 📋 Rubryka samooceny (informacyjna, bez progu)

- **2 pkt:** wszystkie wartości stacji 1 i poprawne odróżnienie połowy sumy od pojedynczego odcinka.
- **2 pkt:** czasy i efektywne szybkości stacji 2, prawidłowy przykład Q.
- **2 pkt:** rozróżnienie ruchu od pauzy oraz pełna lista warunkowych wartości E.
- **2 pkt:** pięć uporządkowanych par w stacji 4, z poprawnym zawężeniem po odrębnych korektach.
- **2 pkt:** czasy obiegu i ruchu w stacji 5 oraz oba porządki po aktualizacji.
- **2 pkt:** dwie wersje podpisu i jawne uwzględnienie dodatkowych warunków przed wnioskiem o długości.

W razie częściowo poprawnego wykonania wpisz jeden punkt, przy braku rozwiązania zero. Suma 12 jest informacją do własnej powtórki, bez oceny i formalnego zaliczenia. Sprawdź, czy nie używasz jednej nazwy dla dwóch różnych wielkości: drogi, całkowitego czasu, czasu ruchu lub pauzy. Dopisz własną papierową kartę, w której dwie różne wielkości przypadkowo mają tę samą wartość liczbową. Ustal, czy podpis pozwala je odróżnić. Nie przeliczaj jej na wartości rzeczywistej aparatury ani nie interpretuj rzeczywistych danych medycznych.
