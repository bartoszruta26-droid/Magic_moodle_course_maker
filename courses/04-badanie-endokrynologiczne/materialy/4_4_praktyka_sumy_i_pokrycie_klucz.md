# 4.4 | Klucz formujący — sumy i pokrycie

Porównaj rozwiązania z [warsztatem](4_4_praktyka_sumy_i_pokrycie.md). To ćwiczenie algebry na fikcyjnych liczbach żetonów, a nie interpretacja medyczna. Wszystkie rozwiązania muszą respektować konwencję: pola są rozłączne, ich wartości nieujemne i całkowite, a poszczególne sumy odnoszą się do wskazywanych wersji. Własne kontrprzykłady są poprawne, jeżeli spełniają podane warunki.

## A. Ustal, co policzono podwójnie

| Zakres | A | B | C |
|---|---:|---:|---:|
| S1 | 1 | 1 | 0 |
| S2 | 0 | 1 | 1 |
| Suma współczynników | 1 | 2 | 1 |

**A1–A2.** Jedynka w tej tabeli nie jest liczbą żetonów, lecz współczynnikiem pokazującym, ile razy dane pole wchodzi do określonej sumy. Zero w kolumnie C dla S1 oznacza, że S1 nie obejmuje C; nie wyznacza wartości C. Po dodaniu S1 i S2 uzyskujemy 18=A+2B+C. Pole B jest liczone dwa razy. Przy B=2 mamy A=8 i C=6, rzeczywista suma pól 8+2+6=16. Suma raportów 18 różni się o dwukrotnie uwzględnione B, tj. jeden nadmiarowy składnik 2. Jeśli B wynosiłoby zero, raporty i pełna suma przypadkowo byłyby równe liczbowo, ale nie dlatego, że pokrycie było rozłączne.

**A3.** Przykładowe zgodne warianty:

| B | A | C | A+B | B+C | A+B+C |
|---:|---:|---:|---:|---:|---:|
| 0 | 10 | 8 | 10 | 8 | 18 |
| 2 | 8 | 6 | 10 | 8 | 16 |
| 5 | 5 | 3 | 10 | 8 | 13 |
| 8 | 2 | 0 | 10 | 8 | 10 |

Każdy wiersz spełnia oba równania i nieujemność. Stworzenie co najmniej dwóch różnych zgodnych wierszy wystarcza do dowodu niejednoznaczności poszczególnych wartości. Nie wystarczy policzyć tylko pierwszego, a potem zapisać go jako jedyne rozwiązanie. Trzeba także sprawdzić, czy każdy proponowany wariant respektuje obie sumy jednocześnie.

**A4.** A=10−B, C=8−B. Nieujemność A wymaga B≤10, nieujemność C wymaga B≤8, a B samo nie może być ujemne. Zatem B może przyjąć całkowite wartości od 0 do 8. Pełna suma to A+B+C=(10−B)+B+(8−B)=18−B. Największa suma 18 przy B=0, najmniejsza 10 przy B=8. Oba końce są osiągalne w podanej tabeli. To nie jest probabilistyczny przedział ufności ani ocena pomiaru, lecz zbiór możliwości zgodnych z fikcyjną regułą. Dodatkowe ograniczenie, np. że B musiałoby być dodatnie, zmieniłoby zakres; takiego warunku w zadaniu nie podano.

**A5.** Z kartą S3 równą A+B+C=13 uzyskujemy B=18−13=5, A=5, C=3. Sprawdzamy podstawieniem: 5+5=10, 5+3=8, 5+5+3=13. W drugiej wersji S3 podaje A+2B+C=18, czyli dokładnie sumę S1 oraz S2. Nie rozstrzyga B: wszystkie cztery warianty z tabeli ją spełniają. Dodatkowy dokument jest zgodnym podsumowaniem, ale nie nowym rozstrzygającym warunkiem.

**A6.** „Przed dodaniem S3 oba raporty częściowe nakładają się w B. Na podstawie nieujemności B może wynosić 0–8, a pełna suma 10–18. Po potwierdzeniu S3 jako zgodnej pełnej sumy 13 składowe zostały wyznaczone algebraicznie: 5,5,3. Gdyby S3 była tylko zależną sumą A+2B+C, nie rozstrzygałaby składowych”. Uzupełnij notatkę o zakresy i zachowanie pierwotnych zapisów.

## B. Suma może być dokładna mimo niewyznaczonych części

**B1.** A+B i C+D są rozłączne i obejmują cały zdefiniowany katalog. Pełna suma wynosi 7+11=18. Nie ma podwójnie policzonego pola; podział jest pełny. Nie znamy jeszcze rozkładu poszczególnych sum na składowe, ale nie przeszkadza to w rozstrzygnięciu tego szczególnego pytania.

| Wariant | A | B | C | D | A+B | C+D | B+C |
|---|---:|---:|---:|---:|---:|---:|---:|
| B=2 | 5 | 2 | 6 | 5 | 7 | 11 | 8 |
| B=5 | 2 | 5 | 3 | 8 | 7 | 11 | 8 |

**B2.** W obu wariantach całkowita liczba żetonów wynosi 18, lecz wartości każdego z czterech pól są różne. To pokazuje, że jednoznaczność sumy nie wymaga jednoznaczności wszystkich jej części. Nie można z równej sumy wyciągnąć wniosku, że rozkład składowych jest identyczny.

**B3.** Z B+C=8 wynika C=8−B. Pierwsze równanie daje A=7−B, drugie D=11−C=3+B. Nieujemność A ogranicza B do najwyżej 7, nieujemność C do najwyżej 8, D jest nieujemne przy B≥0. Zatem B może wynosić 0,1,2,3,4,5,6,7. Wszystkie te całkowite wartości są dopuszczalne: podstawienie daje trzy jawne sumy 7,11,8. To nie jest twierdzenie o nieznanym modelu biologicznym; wynika wyłącznie z arytmetyki fikcyjnych ograniczeń.

**B4.** A+D=(7−B)+(3+B)=10. Algebraicznie możemy również odjąć od pełnej sumy A+B+C+D=18 sumę B+C=8, uzyskując ten sam wynik. Nie trzeba wybierać wartości B, która znosi się w wyrażeniu. Składowe A, D nie są określone osobno, ale ich suma jest określona dokładnie.

**B5.** Karta V o treści A+D=10 jest zależną informacją z wcześniejszych danych, nie nowym pomiarem pojedynczych pól. W dwóch wariantach A i D są różne: 5+5=10 oraz 2+8=10. Karta V nie odrzuca żadnego z nich. Może pomóc zauważyć arytmetyczną niezgodność, gdyby w kopii podano inny wynik, ale zgodna karta nie zawęża do jednej czwórki.

**B6.** „Przy zgodnych wersjach oraz rozłącznych zakresach A+B i C+D pełna suma wynosi 18. Dodatkowo suma A+D wynosi 10 na podstawie podanych trzech raportów. Wartości poszczególnych pól pozostają niejednoznaczne”. Nie ma potrzeby wymyślania brakujących składowych, aby odpowiedzieć na pytanie o sumę. To przykład wystarczającej informacji do jednego celu, przy brakach względem innego celu.

## C. Ograniczenia i sprzeczność

**C1–C2.** Po dodaniu A+B, B+C, A+C każde pole ma współczynnik dwa. Suma równań wynosi 2(A+B+C)=7+5+8=20, więc A+B+C=10. A otrzymujemy odejmując B+C=5 od 10, stąd A=5. B=10−8=2, C=10−7=3. Sprawdzenie:

| Wyrażenie | Wynik |
|---|---:|
| A+B | 5+2=7 |
| B+C | 2+3=5 |
| A+C | 5+3=8 |

Wszystkie wartości są nieujemnymi liczbami całkowitymi. W tym modelu rozwiązanie jest jednoznaczne, ponieważ całkowita suma wyznacza każdą składową w połączeniu z sumą dwóch pozostałych.

**C3.** W T' suma trzech raportów wynosi 7+5+9=21, więc pełna suma 10,5. A=10,5−5=5,5, B=10,5−9=1,5, C=10,5−7=3,5. Dają prawidłowe sumy w liczbach rzeczywistych, ale nie spełniają definicji nieujemnej całkowitej liczby żetonów. W zadaniu nie możemy zaokrąglić wartości, gdyż zmienilibyśmy warunki. Na przykład zaokrąglenie wszystkich w górę da A+B=6+2=8 zamiast 7. Należy zachować status: rozwiązanie równań istnieje w liczbach rzeczywistych, nie istnieje w dozwolonej dziedzinie liczb całkowitych.

**C4.** T wymusza łączną sumę 10. Czwarta karta Z daje 11, więc żadna czwórka raportów nie może być jednocześnie dokładna w założonej wersji i zakresie. Nie jest to brak wartości ani wieloznaczność. Jest to sprzeczność formalna, której przyczyny w modelu nie znamy. Nie możemy bez dodatkowych informacji stwierdzić, który raport jest błędny, czy pomylono wersje, zakresy, czy liczby. Możemy wskazać konkretne dwie niezgodne wartości tej samej sumy.

**C5–C6.** W z treścią 2A+2B=14 wynika dokładnie z pomnożenia pierwszego raportu przez dwa. Nie daje osobnego warunku oddzielającego A od B. Proponowane statusy: T — „zgodne, wszystkie wartości całkowite”; T' — „rozwiązanie rzeczywiste, poza żetonowym zakresem liczb całkowitych”; T+Z — „formalna sprzeczność pełnej sumy 10 i 11”. Ważne, by zachować różnicę między ograniczeniem dodatkowym i niespójnością samych równań. Oba problemy mogą prowadzić do braku dopuszczalnego rozwiązania w modelu, lecz ich uzasadnienia są odmienne.

## D. Wymóg tej samej wersji

**D1.** Wersja 1 ma A+B=12 i B+C=9, więc suma raportów wynosi 21=A+2B+C. Pełna suma wciąż nie jest znana. Kopia R nie wnosi nowego pola; policzenie jej jak nowego raportu dałoby 2A+3B+C, co nie odpowiada całemu katalogowi.

**D2.** Przy warunku, że T odnosi się do zgodnej wersji 1 i pełnego zakresu, B=21−16=5, A=12−5=7, C=9−5=4. Sprawdzenie: 7+5=12, 5+4=9, 7+5+4=16. Jest to rozwiązanie *warunkowe*. Potwierdzenie rachunku nie jest potwierdzeniem tożsamości wersji. Nie ma podstaw do usunięcia słowa „jeśli” przed poznaniem odpowiedniego metadatum.

**D3.** Jeżeli T dotyczy wersji 2, nie ogranicza nieznanych A,B,C wersji 1. Przykładowo B=2 daje A=10, C=7, suma wszystkich 19. B=6 daje A=6, C=3, suma 15. Oba warianty spełniają 12 oraz 9. Karta wersji 2 o sumie 16 dotyczy oddzielnego zestawu i nie wybiera jednej z tych trójek. Sam fakt, że liczba 16 leży pomiędzy 15 i 19, nie ustanawia relacji między wersjami.

**D4.** Wspólny identyfikator źródłowy pierwszej karty, np. „U-v1-AB-001”, pozwala rozpoznać, że R jest kopią. R może mieć własny identyfikator dokumentu „R-kopia-007”; zachowuje odniesienie do źródła, wersję 1, zakres A+B i liczbę 12. Dokumentów mogą być dwa, ale źródłowe zestawienie jest jedno. Nie licz na podstawie samych nazw dokumentów.

**D5–D6.** Status trzech liczb: „wyprowadzone algebraicznie z sum przy warunkowo potwierdzanej tożsamości wersji i pełnego zakresu”. Nie są bezpośrednio odczytanymi składowymi. Zapytanie może brzmieć: „Czy karta T zawierająca 16 dotyczy wersji 1 oraz dokładnie A+B+C, bez innych pól? Proszę potwierdzić identyfikator i zakres”. Jeśli warunek otrzyma potwierdzenie, trójka 7,5,4 staje się wynikiem ustalonym w obrębie tego modelu. Jeśli nie, trzy liczby pozostają tylko hipotetycznym rozwiązaniem, a wersja 1 jest niejednoznaczna.

## 🧭 Samoocena bez punktów

| Umiejętność | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Pokrycie | Rozróżniam współczynniki i wartości | Mylę zero pokrycia z zerem żetonów | A1–A2 |
| Identyfikowalność | Wyznaczam sumę bez wszystkich składowych | Wybieram nieuzasadnioną liczbę | A3–B5 |
| Sprzeczność | Odróżniam równania od warunku całkowitości | Zaokrąglam mimo warunku | C2–C6 |
| Wersja | Odróżniam źródło, kopię i warunkowy wniosek | Mieszam wersje | D1–D6 |

Nie sumuj kategorii samooceny. Narysuj nowy mały model czterech pól, określ dwie nakładające się sumy, zbuduj dwa zgodne warianty, potem zdecyduj, która dodatkowa informacja pozwoli rozstrzygnąć konkretny cel. Pamiętaj, że wszystkie te przykłady odnoszą się tylko do matematyki papierowych kart.
