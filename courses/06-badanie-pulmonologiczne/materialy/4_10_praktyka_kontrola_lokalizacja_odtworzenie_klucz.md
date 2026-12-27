# 🔑 Klucz i samoinformacja — 4.10 kontrola niespójności

Materiał wyłącznie formujący, bez progu zaliczenia, do samodzielnej pracy. Nie ocenia kwalifikacji klinicznych ani nie służy rzeczywistej korekcie wyników. Otwórz po ukończeniu [pracowni](4_10_praktyka_kontrola_lokalizacja_odtworzenie.md). Wszystkie liczby odnoszą się do wymyślonych żetonów wystawy. Uczymy się rozumowania pod ustalonymi założeniami, nie postępowania z rzeczywistymi danymi.

## 1. Sama suma wiersza nie lokalizuje błędu

Widoczna suma W1 = 2+4+1 = 7, W2 = 3+0+2 = 5. Różnice: W1 8−7 = +1, W2 5−5 = 0. Przy jednym błędnym polu wewnętrznym, poprawnych sumach odniesienia i nieujemnych liczbach całkowitych pole to musi należeć do W1, ale nie wiadomo które. Trzy dopuszczalne pierwsze wiersze po zmianie to (3,4,1), (2,5,1) oraz (2,4,2). W każdym wariancie suma jest równa 8. W2 pozostaje (3,0,2). Rozbieżność jest więc wykrywalna, rząd można określić, lecz dokładne pole oraz cała tablica nie są jednoznaczne.

Po dodaniu potwierdzonych sum kolumn: K1=5, K2=5, K3=3 widoczne sumy wynoszą 5,4,3. Oczekiwane minus widoczne daje (0,+1,0). Jedna niezerowa różnica wiersza i jedna niezerowa różnica kolumny wskazują przecięcie W1K2 **przy ustalonym pojedynczym błędzie**. Wartość 4 musi zmienić się na 5: W1 daje (2,5,1), a sumy kolumn to 5,5,3. To jednoznaczne rozwiązanie w ograniczonym modelu. Pierwsze oraz trzecie rozwiązanie z poprzedniego wariantu nie spełniają wszystkich nowych warunków.

**Informacja zwrotna:** jeśli od początku wskazałeś W1K2 bez danych o kolumnach, ułóż tabelę po zmianie W1K1. Ona też spełniała wtedy jedyny dodatkowy warunek. Nie wolno używać informacji z drugiego wariantu, gdy rozwiązujemy pierwszy. Zgodnie z przyjętą konwencją +1 to konieczność dodania jednej jednostki, nie odejmowania. Jednostki są liczbami żetonów w modelu, nie wynikiem pomiarowym.

## 2. Rozbieżności w dwóch wierszach

Pierwotna tablica:

| Pole | K1 | K2 | K3 | Suma widoczna |
|---|---:|---:|---:|---:|
| W1 | 2 | 3 | 1 | 6 |
| W2 | 4 | 2 | 2 | 8 |
| Suma widoczna | 6 | 5 | 3 | 14 |

W kopercie wiersze mają 7 i 9, kolumny 6,5,5. Różnice wierszy to +1,+1. Różnice kolumn 0,0,+2. Jedna wewnętrzna komórka należy tylko do jednego wiersza, dlatego jej zmiana nie może bezpośrednio wyrównać dwóch niezależnych niezerowych różnic wierszy. Model pojedynczego błędu jest w tej sytuacji sprzeczny z podanymi poprawnymi sumami. Jeżeli przyjęto dokładnie dwa zmienione pola, jedno w każdym wierszu, to każdą wartość należy zwiększyć o 1 w K3, aby kolumna zwiększyła sumę o 2, a pozostałe nie uległy zmianie. Otrzymujemy W1=(2,3,2), W2=(4,2,3). Sumy: 7 i 9 oraz 6,5,5.

W drugim wariancie nowe sumy kolumn to 6,6,4. Oczekiwane minus widoczne wynosi 0,+1,+1. Wiersze nadal wymagają zwiększenia o 1. Dwie różne możliwe korekty:
- W1K2 i W2K3: W1=(2,4,1), W2=(4,2,3).
- W1K3 i W2K2: W1=(2,3,2), W2=(4,3,2).

Obie tablice mają sumy wierszy 7 i 9, kolumn 6,6,4. Istnienie niespójności jest potwierdzone. Liczba dwóch zmienionych pól jest założeniem modelu, nie wnioskiem z samych sum. Przy tym założeniu każde z rozwiązań dopuszcza dwa pola, ale nie jest jasne, która para odpowiada prawdziwemu zapisowi. Nie można ustalić dokładnej tablicy bez dodatkowego trafnego warunku.

**Informacja zwrotna:** po znalezieniu pierwszej korekty nie zatrzymuj sprawdzania możliwości. Odpowiedź „spełnia warunki” nie jest równoznaczna z „jest jedyną spełniającą warunki”. Przy odtwarzaniu należy wykazać jednoznaczność. Druga tablica jest kontrprzykładem do twierdzenia, że pierwsze rozwiązanie jest jedyne.

## 3. Zgodność wszystkich sum

C1 ma wiersze 5,5 oraz kolumny 6,4. C2 ma też wiersze 5,5 oraz kolumny 6,4. Wszystkie cztery pola są różne. Tablica różnic C2−C1:

| Pole | K1 | K2 |
|---|---:|---:|
| W1 | −1 | +1 |
| W2 | +1 | −1 |

Każdy wiersz sumuje się do zera, podobnie każda kolumna. Nie zmieniono sum odniesienia, mimo zmiany wszystkich pól. Możliwa trzecia tablica C3: W1=(5,0), W2=(1,4). Sprawdzenie: 5+0=5, 1+4=5, 5+1=6, 0+4=4. Istnieją też inne przykłady, np. W1=(2,3), W2=(4,1).

Po podaniu potwierdzonej wartości W1K1=4, z sumy pierwszego wiersza wynika W1K2=1. Z sumy K1=6 wynika W2K1=2, a z sumy W2=5 wynika W2K2=3. Ostatnie sprawdzenie K2=4 jest zgodne. Teraz w obrębie tego modelu wszystkie pola mają jednoznaczne wartości. Nie wynikało to jednak z samych sum bez dodatkowego wpisu. Przykładowe zdanie uczestnika: „Równość sum z kopertą potwierdza zgodność badanych własności tablicy, a nie jej tożsamość z pierwotnym zapisem”.

**Informacja zwrotna:** jeśli uznałeś C1 i C2 za identyczne, zacznij od porównania W1K1. Samo odtworzenie sum wierszy nie odzyskuje każdej liczby z osobna. Wprowadzenie jednego potwierdzonego pola pozwala rozwiązać tę konkretną małą tabelę, ale nie oznacza, że jeden dodatkowy wpis w każdej większej tablicy daje zawsze jednoznaczność.

## 4. Niepewna suma odniesienia

Widoczna tabela ma sumy wierszy 4,4 oraz kolumn 5,3, czyli sumę całości 8. Koperta ma sumy wierszy 5,4, razem 9, oraz kolumny 5,3, razem 8. Nie istnieje żadna tablica spełniająca te cztery podane sumy jednocześnie. Suma liczb we wszystkich polach musi być taka sama niezależnie od sumowania w kolejności wierszy lub kolumn. To wykrycie sprzeczności między informacjami, a nie identyfikacja konkretnego błędnego pola.

Wariant pierwszy: korekta W1 z 5 na 4 daje sumy 4,4 i 5,3. Widoczna tabela już spełnia je wszystkie. Wariant drugi: korekta K2 z 3 na 4 daje sumy wierszy 5,4 i kolumn 5,4. W porównaniu z widoczną tablicą pozostają różnice W1 +1, W2 0, K1 0, K2 +1. Przy dodatkowym założeniu pojedynczej pomyłki i poprawności zmienionych sum można wyznaczyć W1K2=3. W1=(2,3), W2=(3,1) spełnia nowy zestaw sum.

Obydwa warianty są hipotetyczne. Pierwszy nie dowodzi, że pierwotnie nie było innego błędu, drugi nie dowodzi, że pozycja W1K2 była naprawdę zmieniona. Aby rozstrzygnąć, trzeba uzyskać niezależny potwierdzony wpis właściwej koperty, jej sumy całkowitej lub jednej z istotnych wartości, przy wyraźnie ograniczonym modelu błędu. Większa liczba podań sum nie oznacza automatycznie, że są one poprawne. Każde z nich ma określony status, a sprzeczność może dotyczyć samych założeń.

## 5. Podsumowanie i korekty

A pierwszy wariant: wykryto +1 w W1; przy jednej błędnej komórce i poprawnej kopercie możliwe są trzy pozycje w pierwszym wierszu; brak jednoznacznej korekty. A drugi wariant: dodatkowo różnica +1 w K2 przyjęta jako potwierdzona; przy jednej pomyłce wskazano W1K2 i odtworzono 5. B drugi wariant: wykryto dwie różnice wierszy i dwie różnice kolumn; przy dwóch pomyłkach istnieją co najmniej dwa rozwiązania; nie odtwarzamy jednoznacznej tablicy. C: sumy obu tablic zgodne, ale wszystkie cztery liczby różnią się, dlatego sama kontrola ich nie rozróżnia.

Pierwszy błędny komunikat obala C1/C2. Drugi obalają trzy możliwe warianty A przed uzyskaniem sum kolumn. Własny kontrprzykład może mieć sumy wierszy 4,4 i kolumn 4,4: tablice (1,3;3,1) oraz (2,2;2,2). W1K1 ma odmienne wartości, a sumy są takie same.

## Rubryka samoinformacji (bez zaliczenia)

- **3 pkt:** poprawna wykryta różnica A, trzy możliwe lokalizacje i warunkowo jednoznaczna korekta w drugim wariancie.
- **3 pkt:** poprawna odrębność rozbieżności B, wykazanie ograniczenia pojedynczego błędu i dwie różne korekty.
- **3 pkt:** kontrprzykład identycznych sum przy różnych polach, poprawna rekonstrukcja po dodatkowej informacji.
- **3 pkt:** rozpoznanie sprzecznych sum koperty, dwa warianty z jawnymi założeniami, ograniczone uzasadnienie w podsumowaniu.

Punkty są pomocą do autorefleksji, nie zaliczeniem. Zastanów się, czy najtrudniejsze było obliczenie różnicy, lokalizacja czy dowód jednoznaczności. Przejdź do ćwiczenia, które odpowiada tej trudności. [12 pytań GIFT z indywidualnym feedbackiem](4_10_praktyka_kontrola_lokalizacja_odtworzenie.gift), format zweryfikowany statycznie, bez importu do Moodle.
