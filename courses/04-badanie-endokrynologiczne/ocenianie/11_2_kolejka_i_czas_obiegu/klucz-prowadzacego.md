# 11.2. Klucz prowadzącego: kolejka, przepustowość i czas obiegu

**Zakres oceny:** wyłącznie gra papierowa. Żadna liczba ani reguła zadania nie jest parametrem laboratoryjnym, progiem klinicznym lub zaleceniem organizacji rzeczywistego procesu. Nie wolno oceniać uczestnika na podstawie szybkości liczenia ani dostępu do interaktywnego pakietu. Oceniamy zachowanie granic i tożsamości obiektu, bilanse, odpowiednio zastosowane jednostki i uzasadnienie.

## 🔑 A. Rekonstrukcja trzech modeli (8 pkt)

**A1 (2 pkt).** W modelach A0 i A1 najmniejszą nominalną pojemność ma B: 3 karty/okres. W A2 również B, tym razem 4 karty/okres. Nominalne granice nie mówią, ile kart wyszło w pierwszym okresie. W każdym eksperymencie C nie dostaje w T1 żadnej karty; wyjście to zero. Dwa punkty za wskazanie wszystkich trzech ograniczeń i poprawne wyjaśnienie rozruchu, jeden jeśli uczestnik poprawnie wskazuje B, ale nie rozumie rozruchu, zero za traktowanie nominalnej pojemności C jako pierwszego faktycznego wyjścia. Nie trzeba utożsamiać stacji B z rzeczywistym typem aparatu.

**A2 (2 pkt).** Model A1 ma osiem kart zakończonych na A podczas T1 i cztery podczas T2. B nadal może przejąć tylko trzy z gotowych na poprzednim końcu okresu. Oto rozwiązanie:

| Okres | A | B | C | Bufor A–B | Bufor B–C |
|---|---:|---:|---:|---:|---:|
| 1 | 8 | 0 | 0 | 8 | 0 |
| 2 | 4 | 3 | 0 | 9 | 3 |
| 3 | 0 | 3 | 3 | 6 | 3 |
| 4 | 0 | 3 | 3 | 3 | 3 |
| 5 | 0 | 3 | 3 | 0 | 3 |
| 6 | 0 | 0 | 3 | 0 | 0 |

Stan bufora po T1 jest większy niż w A0 (8 wobec 6). Maksymalny stan obu buforów A–B jest jednak taki sam, 9 po T2. Ostatnie wyjście zachodzi w T6 w obu modelach. Dwa punkty za prawidłowe zestawienie i oba porównania, jeden za tabelę z drobną arytmetyczną pomyłką, zero jeśli uczestnik zakłada, że wszystkie karty mogą przekroczyć trzy stacje w jednym okresie. Warto podkreślić różnicę między chwilowym stanem a najwyższym stanem w oknie.

**A3 (2 pkt).** Model A2:

| Okres | A | B | C | Bufor A–B | Bufor B–C |
|---|---:|---:|---:|---:|---:|
| 1 | 6 | 0 | 0 | 6 | 0 |
| 2 | 6 | 4 | 0 | 8 | 4 |
| 3 | 0 | 4 | 4 | 4 | 4 |
| 4 | 0 | 4 | 4 | 0 | 4 |
| 5 | 0 | 0 | 4 | 0 | 0 |

Łącznie 12 wyjść; po cztery karty w T3, T4 i T5. Średni czas obiegu w modelu A2 wynosi dodatkowo (4×3 + 4×4 + 4×5)/12 = 4 okresy. Maksimum A–B to 8, nie 9. Nie trzeba stosować ogólnej formuły przepustowości dowolnej sieci, ponieważ tutaj każda karta ma z góry zadane identyczne etapy. Dwa punkty za całą tabelę, poprawne momenty i bilans; jeden gdy dobrze uzyskano moment końcowy, ale pomylono jeden stan; zero gdy przepływy nie równoważą 12 kart.

**A4 (2 pkt).** Przykładowa nota: „Zwiększenie A zmienia stan bufora po pierwszym okresie, ale w A1 stacja B nadal wyznacza najwolniejszy etap i momenty wyjściowe pozostają takie jak w A0. W A2, przy innych niezmienionych regułach tej gry, cztery karty mogą przekroczyć B co okres i ostatnie wyjście jest w T5”. Dwie poprawne odpowiedzi powinny wiązać stan i przepustowość z chwilą oraz granicą danego etapu, a nie z uniwersalną sugestią działania w świecie rzeczywistym. Dwa punkty za właściwe wyjaśnienie i zachowanie granic, jeden za sam wniosek o B, zero za twierdzenie, że zwiększenie pojedynczego etapu zawsze skraca czas wszystkich obiektów.

## 🔑 B. Różne granice czasu (6 pkt)

**B1 (2 pkt).** Średni czas ukończenia C w obu modelach to (2×2 + 2×3 + 4×5)/8 = 30/8 = 3,75 okresu. Średni czas udostępnienia R to również 3,75. W S każdy dostęp następuje w T6, więc średni czas udostępnienia wynosi 6 okresów. Dwa punkty za wszystkie trzy wartości i wskazanie granic, jeden gdy średnie poprawne, ale brak definicji, zero gdy średnia z momentów grup jest nieważona, mimo że grupy mają różne liczebności.

**B2 (2 pkt).** S: D1–D2 czekają dodatkowo 4 okresy, D3–D4 trzy, D5–D8 jeden okres. Dodatkowy średni czas to (2×4 + 2×3 + 4×1)/8 = 18/8 = 2,25 okresu. Sprawdzenie: 3,75 + 2,25 = 6. Nie zmieniono ukończenia technicznego C, zmieniono czas przekazania do publicznej teczki. To ważne rozróżnienie nawet wtedy, gdy później pojawia się identyczny zestaw kart. Dwa punkty za trzy czasy i rozróżnienie granic, jeden gdy brak jednego składnika, zero gdy czas oczekiwania na publikację zalicza się automatycznie do wcześniejszego etapu C.

**B3 (2 pkt).** Do T3 R zawiera cztery karty, do T5 osiem, do T6 osiem. S: odpowiednio 0,0,8. Koniec T6 jest zgodny tylko pod względem liczby kart. Trajektorie dostępności są różne, a średni czas do teczki także. Przykładowa nota: „Oba scenariusze obejmują osiem kart w ostatniej teczce; po T3 i T5 ich dostępność jest odmienna. Ukończenie C pozostaje identyczne, dlatego raportujmy osobno moment ukończenia i publikacji”. Dwa punkty za wszystkie wartości oraz ostrożne zdanie, jeden jeśli poprawne są wartości, ale nie rozdzielono granic, zero jeśli odczyt tylko końcowy uznano za dowód identyczności przebiegów.

## 🔑 C. Jednostki zdarzeń i obiektów (6 pkt)

**C1 (2 pkt).** Wiersze: 6. Odrębne klucze p1–p5: 5. Karty na B: 4, X1–X4. Wiersz 2 jest kopią p1, a p3 odrębnym zdarzeniem dla już istniejącej X2. Dwa punkty za wszystkie wartości oraz uzasadnienie, jeden za co najmniej dwie, zero za utożsamienie jednostek.

**C2 (2 pkt).** Wyjścia C: trzy odrębne karty X1,X3,X4. Jedna karta z ponowieniem X2, jedna kopia wpisu X1. Powtórzenie nie tworzy nowej karty, kopia nie tworzy nowego zdarzenia, przejście B nie oznacza wyjścia C. Dwa punkty za trzy liczby i wszystkie trzy rozróżnienia, jeden jeśli wartości są poprawne, lecz wyjaśnienie niepełne, zero gdy 6 wierszy traktuje się jako 6 wyjść.

**C3 (2 pkt).** Przykładowe pola: identyfikator karty, identyfikator zdarzenia, odsyłacz do zdarzenia kopiowanego, oznaczenie granicy/etapu, czas zdarzenia z jednostką, status całkowitego ukończenia. Średni czas obiegu nie dotyczy jednej karty jako średnia z wielu kart; dla X2 nie znamy jej pełnego czasu obiegu, bo nie nastąpiło wyjście C w oknie, a tabela nie podaje momentu wejścia ani chwili zamknięcia obserwacji w jednostkach czasu. Nie można nawet obliczyć dotychczasowego czasu pobytu z tej tabeli. Dwa punkty za pola i właściwe określenie ograniczeń, jeden za częściowy opis, zero za zgadywanie czasu.

## 🔑 D. Bilans skończonego okna (4 pkt)

W T0 przed wejściem jest zero kart, bezpośrednio potem dwanaście; do T4 wyszło sześć kart i sześć pozostaje. W pierwszych czterech okresach stany tuż po rozpoczęciu to 12,12,12,9, zatem 45 kartookresów i średnio 45/4 = 11,25 kart. Tempo wyjścia to 6/4 = 1,5 karty na okres. Średni pobyt ukończonych kart wynosi (3×3 + 3×4)/6 = 3,5 okresu. Iloczyn to 5,25 karty, czyli jest niezgodny z 11,25. Nie chodzi o sprzeczność prawa Little'a: iloczyn opisuje tylko wniesiony do obserwacji czas ukończonych kart po podzieleniu przez długość okna. Sześć pozostałych kart było wewnątrz przez cztery okresy każda, zatem 24 kartookresy. Ukończone karty wniosły 21 kartookresów; 21 + 24 = 45. Po podzieleniu obu stron przez 4 mamy 5,25 + 6 = 11,25. Punkt za końcowy bilans kart, punkt za stan średni, punkt za przepływ i średnią ukończonych, punkt za poprawne wyjaśnienie różnicy i tożsamość czasu.

## 📋 Rubryka i informacja zwrotna

| Stanowisko | Maksimum | Umiejętność sprawdzana |
|---|---:|---|
| A | 8 | Przeniesienie stanu etapami, bilans i rozruch |
| B | 6 | Oddzielenie ukończenia i udostępnienia |
| C | 6 | Jednostki obiektu, zdarzenia i kopii |
| D | 4 | Średnie przy zgodnych granicach i oknie |
| Razem | 24 | Rozumowanie w modelu papierowym |

Ocena ma dotyczyć rozumowania. Jeżeli uczestnik różni się oznaczeniami początku i końca, lecz wyraźnie przesuwa wszystkie granice spójnie, porównaj jego faktyczne przedziały z regułami gry. Nie uznawaj sumy liczników etapów za liczbę wyjść. Przy poprawnej logice i pojedynczym błędzie obliczeniowym zaznacz dokładny wiersz; nie odrzucaj automatycznie całego rozumowania. Zapis „brak danych” powinien wskazywać, jakiej informacji nie można odtworzyć, a nie tylko odmawiać odpowiedzi na pytanie. Każdy otrzymuje informację o jednej mocnej stronie i jednym elemencie do ponownego przećwiczenia. Wersja tekstowa zadania i H5P sprawdzają tę samą kompetencję, niezależnie od włączonej animacji.

**Bank GIFT:** pytania 1–3 dotyczą etapów, 4–5 momentu i grupowego udostępnienia, 6–8 statusu kart, 9–12 skończonego okna i zgodnych jednostek. Zweryfikowano format statyczny; rzeczywisty import, render i ocena Moodle nie były wykonywane. Brak danych ludzi oraz instrukcji rzeczywistego pomiaru lub obsługi urządzeń.
