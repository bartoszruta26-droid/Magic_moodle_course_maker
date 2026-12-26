# 5.10 • Klucz formujący: pary i jednostka zliczania

Samokontrola bez stopni. Rozwiązania odnoszą się wyłącznie do fikcyjnych papierowych zbiorów. Nie używaj ich jako instrukcji łączenia rzeczywistych danych klinicznych. Równoważne tabele i schematy są poprawne, jeżeli zachowują tożsamość elementów, regułę połączenia i ograniczenia źródeł.

## A. W obrębie grupy, nie w całym iloczynie

| Obiekt | Fotografia | Opis |
|---|---|---|
| A | F1 | O1 |
| A | F1 | O2 |
| A | F1 | O3 |
| A | F2 | O1 |
| A | F2 | O2 |
| A | F2 | O3 |
| B | F3 | O4 |
| B | F3 | O5 |

Zestawienie ma dwa różne obiekty, trzy różne fotografie, pięć różnych opisów oraz osiem par: sześć dla A i dwie dla B. Można to ustalić na dwa sposoby, wypisując każdy wiersz albo obliczając 2×3+1×2=8. Iloczyn wszystkich fotografii przez wszystkie opisy dałby 3×5=15 par, spośród których siedem wiąże odmienne obiekty. Te siedem to cztery połączenia dwóch fotografii A z dwoma opisami B oraz trzy połączenia fotografii B z trzema opisami A. Nie spełniają warunku zgodnego identyfikatora obiektu. Nie jest to błąd samej operacji matematycznej, jeżeli celem jest wypisanie wszystkich możliwych par bez warunku; staje się błędem dopiero wtedy, gdy taki wynik opisujemy jako zachowujący tożsamość obiektu. Nawet w ośmiu poprawnie zestawionych parach nie ustaliliśmy rzeczywistej relacji konkretnego zdjęcia i opisu. Wspólny obiekt uzasadnia kombinację, nie stwierdzenie, że dane zdjęcie było źródłem opisu. Nazwij pierwszą tabelę „Dokumenty źródłowe według identyfikatora obiektu”, drugą „Kombinacje fotografia–opis zgodne z identyfikatorem”. Jeśli masz tylko sześć par dla A oraz jedną parę dla B, wróć do O4,O5 i odnotuj, że ta sama fotografia może wystąpić z dwoma odrębnymi opisami. Jeżeli liczysz osiem fotografii, policz każdą kartę F tylko raz, według jej własnego identyfikatora, i porównaj z listą źródłową.

## B. Wiersze bez dopasowania

| Obiekt | Dopasowana notatka w modelu zachowującym lewą stronę |
|---|---|
| C | N1 |
| C | N2 |
| D | brak dopasowania |
| E | N3 |
| F | brak dopasowania |

Wynik wewnętrzny składa się tylko z C–N1, C–N2, E–N3: trzy wiersze, dwa obiekty. Wariant zachowujący lewą stronę ma pięć wierszy i wszystkie cztery obiekty C,D,E,F. Osobno pozostaje G–N4, notatka nieprzypisana do żadnego znanego obiektu w tym katalogu. Nieprzypisany dokument jest pojedynczym elementem listy notatek; obiekt bez dopasowania jest pojedynczym elementem katalogu. Są to różne jednostki, więc nie ma powodu oczekiwać tych samych liczb. W naszym zadaniu dwa spośród czterech znanych obiektów mają dopasowanie, czyli 2/4, niezależnie od tego, że liczba dopasowanych notatek wynosi trzy. Zestawienie wewnętrzne samo nie pokazuje, ile obiektów pominięto, dlatego potrzebny jest zakres katalogu jako mianownik. Poprawna notatka kontrolna: „W rejestrze C–F potwierdzono przypisane notatki dla C i E. D i F bez dopasowania w tej liście. N4 z identyfikatorem G pozostaje nieprzypisane do rejestru C–F”. Nie znaczy to, że G nie istnieje w żadnym innym katalogu. Nie znaczy to też, że D i F nie mają notatek w żadnym innym źródle. Gdy raport podaje „trzy z czterech obiektów z notatką”, wskazuje błąd jednostki: trzy to liczba dopasowanych dokumentów, w tym dwa dla jednego obiektu. Policz odrębne identyfikatory obiektów, a nie liczby wierszy.

## C. Powielenie wartości a właściwe ziarno

| Obiekt | Etykieta | Powtórzona wartość W |
|---|---|---|
| P | L1 | 5 |
| P | L2 | 5 |
| Q | L3 | 7 |
| Q | L4 | 7 |
| Q | L5 | 7 |
| R | L6 | 7 |

Suma ze wszystkich wierszy wynosi 5+5+7+7+7+7=38. Wartość liczoną raz na obiekt określa 5+7+7=19. Różnica 19 jest skutkiem powtórzeń wartości P i Q w pochodnych wierszach: dodatkowe 5 od P i 2×7 od Q. Nie pojawiły się żadne nowe pudełka. Jeżeli ktoś postanowi sumować tylko unikalne wartości liczbowe, uzyska 5+7=12, co również jest błędem, ponieważ pomija niezależne pudełko R z wartością identyczną jak Q. Unikalność liczby nie jest unikalnością obiektu. Właściwa jednostka agregacji to identyfikator obiektu, a wartość W należy do niego, a nie do każdej etykiety osobno. Zapis roboczy powinien przechować źródłowy wykaz P=5,Q=7,R=7 i powiązania etykiet z obiektami jako dwa oddzielne zbiory. Suma 38 może być sensownie zdefiniowana jako suma W ważona liczbą etykiet, gdy rzeczywiście o to pytamy: 2×5+3×7+1×7. Nie jest jednak poprawną odpowiedzią na pytanie o łączną W wszystkich trzech pudełek. Gdyby powstała dodatkowa kopia L6, wierszy byłoby siedem, suma ważona pokazaniami wyniosłaby 45, ale suma na poziomie obiektów nadal 19. Dobrze przygotowana odpowiedź wymienia warunek, według którego zlicza się etykiety: czy identyfikatory etykiet oznaczają odrębne dokumenty, czy jedynie kopie. Nie należy rozstrzygać tego na podstawie równości samych wartości W.

## D. Reguła złożona

Łączenie wyłącznie po H daje 3×3=9 kombinacji. F10 i F11 mają v1, więc każda z tych fotografii może zostać połączona z O10 z v1 i O11,O12 z v2. F12 ma v2 i łączy się z O10 v1 oraz O11,O12 v2. Gdy wymagamy zgodności wersji, pozostają F10–O10, F11–O10, F12–O11, F12–O12. To cztery wiersze, a pięć pozostałych łączy różne wersje. Ich usunięcie z zestawienia zgodnego z wersjami nie usuwa dokumentów źródłowych z archiwum. Informację o niezgodnych wersjach można zachować osobno, gdy celem jest kontrola dokumentacji. Nie należy również automatycznie potwierdzać relacji zdjęcie–konkretny opis w czterech parach, gdyż jedyny warunek to identyczność obiektu i wersji. Potwierdzenie wymaga dodatkowego źródła relacji. Jeżeli F12 nie ma ustalonej wersji, pozostaje dokumentem przypisanym do H, ale nie można go jednoznacznie przypisać do zestawienia H/v1 lub H/v2. Etykieta: „H, F12; wersja nieustalona; możliwe powiązanie z opisami H, brak potwierdzonego dopasowania wersji”. Pozostałe dwie fotografie nadal mają zgodność z O10. Wariant, który automatycznie przydziela F12 do wszystkich trzech opisów jako pochodzących z tej samej wersji, nie jest uzasadniony. Można zapisać osobną listę kandydatów, ale wyraźnie oznaczoną jako nierozstrzygnięta. Klucz (obiekt, wersja) jest bardziej specyficzny niż sam obiekt; wersja pozwala odróżnić stany tego samego identyfikatora. Nie oznacza to, że każda wersja ma już odrębne jawne relacje.

## E. Kandydat a zapis relacji

| Zdjęcie | D1 | D2 | D3 |
|---|---|---|---|
| A1 | zapisano | zapisano | kombinacja |
| A2 | kombinacja | kombinacja | kombinacja |
| A3 | kombinacja | kombinacja | zapisano |

Istnieje dziewięć kombinacji przy wspólnym identyfikatorze, ale tylko trzy zapisane relacje. Wśród tych trzech występują dwa różne zdjęcia A1,A3 i trzy różne opisy D1,D2,D3. A1 powtarza się dwukrotnie, lecz nie są to dwa zdjęcia. Brak A2 w spisie relacji nie usuwa go z listy zdjęć. W niekompletnym spisie nie pozwala także dowieść, że żadna relacja z A2 nie istnieje. Jeżeli wykaz jest kompletny i poprawny dla dokładnie v5, możemy powiedzieć, że w zdefiniowanym zakresie v5 nie ma żadnej zapisanej relacji z A2, a przy dodatkowej regule ścisłego odzwierciedlenia wszystkich relacji także, że taka relacja nie istnieje w modelu v5. To wciąż nie jest twierdzenie o innych wersjach archiwum. Jeśli dostępny jest tylko fragment, status pozostałych kombinacji nie jest ustalony. Poprawna notatka rozróżnia „trzy relacje udokumentowane” i „dziewięć kombinacji o wspólnym identyfikatorze”; nie mówi „dziewięć udokumentowanych relacji”. W pierwszej kolumnie spisu powinien pozostać identyfikator źródłowego powiązania lub wskazanie materiału, z którego wynika. W tym ćwiczeniu nie ma osobnych identyfikatorów powiązań, lecz każda para jest wymieniona jawnie. Wypisanie sześciu niepotwierdzonych kombinacji jako „zaprzeczone” również byłoby zbyt silne, jeśli przyjęto wariant niekompletny.

## F. Złożony raport

| Obiekt | Fotografie | Opisy | Kombinacje | Relacje zapisane |
|---|---:|---:|---:|---:|
| K | 2 | 2 | 4 | 2 |
| L | 1 | 3 | 3 | 1 |
| M | 1 | 0 dostępnych | 0 | brak przypisania |
| N | 0 dostępnych | 2 | 0 | brak przypisania |
| Razem | 4 | 7 | 7 | 3 potwierdzone |

Pełny katalog zawiera cztery obiekty, cztery fotografie i siedem opisów. Wewnętrzny wynik fotografia–opis ma siedem wierszy, ale obejmuje tylko K,L, czyli dwa z czterech obiektów. Wskutek tego M i N nie występują w tym wyniku. Nie znaczy to, że przestały istnieć w katalogu albo że nie mają jakiejś informacji w innych źródłach. Jeśli celem jest zachowanie wszystkich obiektów, trzeba wrócić do katalogu jako podstawy raportu, a nie użyć tylko zestawienia zdjęć z opisami. Trzy jawne relacje są częścią siedmiu potencjalnych kombinacji. Przykładowa notatka: „Zakres: K,L,M,N. Dokumenty źródłowe: cztery fotografie oraz siedem opisów. Wewnętrzne dopasowanie po obiekcie tworzy siedem kombinacji dla K,L. Potwierdzone relacje: trzy według osobnego spisu. M nie ma dostępnego opisu w tym wykazie, N nie ma dostępnego zdjęcia. Nie ustalono istnienia pozostałych relacji ani kompletności dokumentów spoza podanego zakresu”. W tym zadaniu różne jednostki zliczania to między innymi obiekt, dokument, para i jawna relacja. Wartości siedem dla opisów i siedem dla kombinacji przypadkowo są takie same, choć oznaczają odmienne rzeczy. Nie wolno ich utożsamiać ani wyciągać z tej równości wniosku, że do każdego opisu istnieje dokładnie jedna kombinacja. K ma dwa opisy i cztery kombinacje, co przeczy takiemu wnioskowi.

## Rubryka samokontroli

| Umiejętność | Potrafię samodzielnie | Wrócę do |
|---|---|---|
| Kontroluję iloczyn w każdej grupie | Wskazuję wykluczone pary | A |
| Zachowuję brakujące dopasowania | Rozróżniam dokument i obiekt | B |
| Zliczam na właściwym poziomie | Wyjaśniam 38,19,12 | C |
| Sprawdzam identyfikator oraz wersję | Nie mieszam wersji | D |
| Odróżniam relację od kombinacji | Zachowuję status nierozstrzygnięty | E |
| Raportuję zakres i liczebności | Wymieniam jednostki | F |

Jeśli potrzebujesz powtórki, wykonaj podobny model z trzema wymyślonymi kartami. Nie stosuj tych ćwiczeń do oceny kompetencji klinicznych. Nie wymagają systemu bazodanowego ani rzeczywistej dokumentacji.