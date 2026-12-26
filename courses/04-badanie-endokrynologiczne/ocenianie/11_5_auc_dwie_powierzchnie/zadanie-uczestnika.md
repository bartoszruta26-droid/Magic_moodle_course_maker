# 11.5 – Zadanie oceniane: dwie powierzchnie pod tym samym przebiegiem

**Kurs: Badanie endokrynologiczne, moduł 11, temat 11.5 Diagnostyka funkcjonalna i dynamiczna.** Praca na wymyślonych kartach danych, nie na pacjentach. Żadna liczba ani odstęp czasowy nie pochodzi z protokołu klinicznego. Nie wykonujemy testu, pobrania, stymulacji, hamowania, zmiany leczenia ani pomiarów człowieka. Używamy puli abstrakcyjnych żetonów X i kroków zegara Z. Nie interpretujemy wyniku jako prawidłowej lub nieprawidłowej czynności osi hormonalnej. W sytuacji rzeczywistego zagrożenia kwalifikowana pomoc ma pierwszeństwo przed pracownią.

🎯 Celem jest odróżnienie powierzchni wyznaczonej względem zera (AUCg) od powierzchni względem poziomu początkowego (AUCi), rozpoznanie skutków różnej długości przedziałów oraz rozróżnienie danych źródłowych od obliczonego skrótu. Uczestnik potrafi przedstawić obliczenie z jednostkami i znakiem, wyjaśnić przyczynę rozbieżności pomiędzy dwiema liczbami oraz zatrzymać rachunek, gdy brakuje istotnego elementu. Nie wybiera badań ani działań medycznych. Zadanie rozszerza ćwiczenia 11.5 o zagadnienie niewystępujące w podstawowej lekcji: suma ważona czasem, alternatywne odniesienie i powierzchnia ze znakiem.

## 1. Materiał do przygotowania

Potrzebujesz wyłącznie kartki w kratkę, ołówka oraz poniższych tabel. Kalkulator jest opcjonalny. Wszystkie wartości są umownymi liczebnościami żetonów; oś Z jest wymyślonym zegarem modelu. Żaden żeton nie jest nazwą hormonu ani jednostką laboratorium. Kolejne punkty traktujemy jako współrzędne w zadaniu geometrycznym, nie jako harmonogram rzeczywistego badania. Między punktami modelowo rysujemy odcinki proste. Takie połączenie nie zamienia nieobserwowanego stanu w zmierzoną wartość.

W badaniach nad powtarzanymi pomiarami hormonów stosuje się rozmaite skróty opisu przebiegów. Artykuł Pruessnera i współautorów z 2003 roku przedstawia dwa wskaźniki wyprowadzane z reguły trapezów: względem zera i względem początkowego poziomu. Podobne rozróżnienie znalazło zastosowanie w badaniach metodologicznych powtarzanych pomiarów, ale nie jest pojedynczym uniwersalnym testem endokrynologicznym. Współrzędne poniżej stworzono wyłącznie na potrzeby nauczania matematyki raportu.

- Pole trapezu w przedziale od Z1 do Z2: średnia z dwóch wysokości pomnożona przez szerokość tego przedziału. Sumę pól nazywamy G.
- Pole prostokąta bazowego: pierwsza wysokość razy całkowita długość odcinka. Nazywamy je B. 
- Skrót I to G pomniejszone o B. Jeżeli fragment przebiegu jest niżej niż pierwsza wysokość, jego wkład do I ma odpowiedni ujemny znak. Nie zastępuj wartości ujemnej jej modułem.
- Jednostka G, B i I to żeton razy krok Z. Różnica wysokości końcowej i początkowej ma natomiast jednostkę żeton. Nie dodajemy tych wielkości bez sensownego powiązania.
- Czas planowany, czas przypisany w fikcyjnym formularzu oraz czas potwierdzony w karcie źródłowej są różnymi polami; używamy wyłącznie zdefiniowanego w zadaniu potwierdzonego zegara Z.

## 2. Rozwiązany przykład przygotowawczy

| Z | 0 | 2 | 6 |
|---|---:|---:|---:|
| Żetony X | 2 | 6 | 2 |

Pierwszy przedział ma długość 2 i wysokości 2 oraz 6. Pole to średnia 4 pomnożona przez 2, czyli 8. Drugi przedział ma długość 4; jego pole to 4 razy 4, czyli 16. G wynosi więc 24 żetony×krok Z. Początkowa wysokość 2 rozciągnięta na całe 6 kroków daje B równe 12. I wynosi 12. Różnica końcowej wysokości i początkowej wynosi zero. To ważne: przebieg wrócił do poziomu startowego, ale nie oznacza to zerowego pola względem poziomu bazowego. W środku modelowego odcinka miał wysokości większe od pierwszej.

Własną kartę opisu zapisz jako: model A, okno 0–6, rzeczywiste w modelu punkty Z 0/2/6, poziom bazowy 2, G 24, B 12, I 12, różnica końca i początku 0, założenie odcinków prostych. Wartości I i G nie są zamienne. Rachunek jest pełny tylko w określonym modelu geometrycznym. Nie mówi, jakie wartości istniały między punktami, ani jaki mechanizm wytworzył kartę.

![Autorski diagram modelu A: dwa trapezy G, prostokąt B i różnica I, z oddzielną informacją o czasie oraz wysokościach.](../../materialy/11_5_auc_dwie_powierzchnie.svg)

```mermaid
flowchart LR
 A["A: Punkty i czasy"] --> B["B: Pola trapezów AUCg"]
 B --> C["C: Odejmij prostokąt bazowy"]
 C --> D["D: AUCi ze znakiem"]
 A --> E["Brak czasu lub poziomu bazowego: wstrzymaj odpowiedni rachunek"]
 D --> F["Opis modelu, nie diagnoza"]
```

Alternatywa: najpierw ustal współrzędne i ich potwierdzone czasy, policz pola trapezów, odejmij prostokąt bazowy, zapisz różnicę ze znakiem. Brak czasu lub poziomu bazowego może uniemożliwić odpowiedni skrót. Wynik jest geometrycznym opisem danych papierowych.

[Interaktywna mapa modelu A H5P](../../h5p/11_5_auc_dwie_powierzchnie.h5p) zawiera cztery punkty odkrywania: współrzędne, sumę trapezów, prostokąt bazowy i pole ze znakiem; cztery statyczne plansze przełączane ręcznie, oryginalną animację czterech klatek 1,8 s każda bez zapętlenia, trzy pytania wyjaśniające oraz tekstową alternatywę. Odkrywając kolejne warstwy, porównuj dane i wynik. Gdy nie chcesz oglądać ruchomej grafiki, użyj nieruchomej planszy i opisu. ZIP, biblioteki i odczyt zawartości sprawdzono statycznie, render i działanie w Moodle nie zostały potwierdzone. Nie jest to bank ocenianych pytań; odrębny bank GIFT znajduje się w repozytorium i będzie użyty przez prowadzącego po recenzji.

## 3. Stacja A – przesunięcie wysokości, nie zmiana kształtu

| Z | 0 | 2 | 6 |
|---|---:|---:|---:|
| U | 2 | 6 | 2 |
| V | 5 | 9 | 5 |
| W | 6 | 2 | 6 |

Oblicz dla każdego z trzech wierszy pierwsze i drugie pole trapezu, G, B, I oraz różnicę końca i początku. Zapisz jednostki przy każdym rodzaju wyniku. Na osobnej kartce przedstaw dwie krzywe U i V, tak by było widoczne stałe przesunięcie wysokości o trzy żetony. Nie wolno zmieniać położenia punktów na osi Z podczas porównywania wykresów.

Następnie odpowiedz na trzy pytania. Które krzywe opisują taką samą zmianę względem własnego poziomu pierwszego? Czy podobne G gwarantuje podobne I? Co oznacza znak minus, jeśli obliczony I okaże się ujemny? Czy z tego znaku wynika wystąpienie lub brak jakiejkolwiek choroby? Pokaż różnicę między całkowitą powierzchnią a geometryczną zmianą poziomu. Na końcu napisz trzy zdania przeznaczone wyłącznie do fikcyjnej redakcji metodologicznej, w których nie ma słów „prawidłowy”, „patologiczny” ani „odpowiedź kliniczna”.

**Warunek oceny:** nie wystarczy wskazać większą lub mniejszą wartość. Potrzebne jest pełne rozróżnienie odniesień oraz rachunek przedziałów. Najpierw wykonaj stację samodzielnie; klucz udostępnia prowadzący po oddaniu.

## 4. Stacja B – nierówna szerokość przedziału

W dwóch wymyślonych dokumentach pojawiają się identyczne wysokości i to samo okno końcowe, ale inny zegar pośredni:

| Karta | Z początek / środek / koniec | Wysokości |
|---|---|---|
| P | 0 / 2 / 6 | 2 / 6 / 4 |
| Q | 0 / 3 / 6 | 2 / 6 / 4 |

Oblicz G, B i I dla każdej karty. Ustal, czy długość okna jest taka sama, czy różne są szerokości poszczególnych trapezów. Fikcyjny system eksportu zachował wyłącznie kolejność próbek i uznał je za równo rozłożone. Użył wiersza Q do obliczenia wskaźnika karty P.

Przygotuj notatkę wyjaśniającą, jaką informację utracił eksport, jaki błąd powstał w wyniku G i I oraz dlaczego poprawna kolejność sama nie potwierdza prawidłowości skrótu. Nie dopasowuj wartości na nieznanej osi przez wyliczanie fikcyjnego „prawdziwego” czasu. Jeśli dane pochodzą z karty P, użyj wyłącznie układu P; jeśli z Q, nie oznaczaj ich jako P w raporcie.

W wariancie drugim zegar Q usunięto z dokumentu, ale zachowano wysokości. Wiadomo jedynie, że są trzy zapisane punkty; nie znamy żadnej długości odcinka ani okna. Wskaż, które informacje nadal można rzetelnie opisać (np. różnice wysokości), a których nie (np. pole z czasem). Zaproponuj neutralne zdanie o braku bez podstawiania domyślnego odstępu. To nie jest brak danych lecz brak elementu niezbędnego do określonej operacji: nie należy usuwać istniejących wysokości z powodu niemożności obliczenia pola.

## 5. Stacja C – dodatnie, ujemne i netto

| Z | 0 | 2 | 6 |
|---|---:|---:|---:|
| X | 4 | 8 | 2 |

Na rysunku zaznacz linię bazową wysokości 4. Oblicz G i B, a następnie I. Przyjmując odcinki proste tylko dla modelu, ustal czy krzywa w drugim przedziale przechodzi z obszaru powyżej poziomu bazowego do obszaru poniżej. Jeśli potrafisz, podziel drugi trapez względem poziomu bazowego na dwa trójkąty o przeciwnych znakach, zaznacz na wykresie ich podstawy i oblicz pola.

Fikcyjny redaktor chce zsumować wartości bezwzględne obu części, lecz nadal nazwać wynik I. Czy to poprawne? Wyjaśnij różnicę między polem netto ze znakami i sumą wielkości odchyleń. W raporcie wpisz oba rodzaje skrótu, jeżeli obliczono je zgodnie z odrębnymi definicjami, ale nie zastępuj jednego drugim. Wartość bezwzględna nie jest tu „lepszym wynikiem”; jest wynikiem innego pytania. Nie interpretuj żadnej z nich klinicznie.

W wariancie C2 początkowa wysokość wynosi 4 i istnieją tylko dwa pozostałe punkty o tej samej wysokości 4. Co dzieje się z I i G, mimo że wykres jest poziomy? Podaj argument geometryczny; nie wystarczy stwierdzić, że wykres się nie zmienia.

## 6. Stacja D – audit zakresu i przekazania skrótu

Otrzymujesz cztery karty do fikcyjnego raportu końcowego:

| Karta | Zawartość | Pytanie |
|---|---|---|
| D1 | G 24, I 12, B 12, okno 0–6, współrzędne przykładu | Czy rachunek oraz etykiety są spójne? |
| D2 | „AUC 24”, bez punktów, jednostki i definicji odniesienia | Czego nie można ustalić? |
| D3 | G 42, B 30, I 12, punkty V; nazwano I wynikiem G | Jak opisać korektę bez usunięcia danych? |
| D4 | Brak pierwszej wysokości, ale dostępne dwa dalsze punkty z ich potwierdzonymi czasami | Który skrót można obliczyć wyłącznie dla skróconego fragmentu, a którego nie wolno oznaczać jako pełnego? |

Przygotuj końcowy arkusz z polami: identyfikator karty, zakres czasowy, dostępne współrzędne, odniesienie, jednostka, wartość lub stan braku, przyczyna, wersja zapisu. Dla D4 dopisz osobno możliwość obliczenia geometrycznego pola tylko dla potwierdzonego fragmentu i niemożność odtworzenia pełnego pola oraz odniesienia do nieznanej pierwszej wysokości. Czy przyjęcie pierwszego dostępnego punktu za nową bazę jest poprawką starego wskaźnika? Uzasadnij odpowiedź. Jeśli w modelu zdefiniowano nowe skrócone okno, wynik trzeba opisać jako odrębny skrót, a nie zastąpić nim poprzedniego bez oznaczenia.

Przed oddaniem zaznacz, że wszystkie przykłady odnoszą się do wymyślonych żetonów, nie pomiarów człowieka. W przypadku braku precyzyjnej definicji raportuj niepewność, nie zgaduj. Po wykonaniu stacji przewidziano 12 pytań GIFT do sprawdzenia wiedzy metodycznej. W ocenie liczy się uzasadnienie oraz zachowanie zakresu i jednostki, nie samo zbliżenie liczby.

## 7. Bibliografia i multimedia

- Pruessner JC i wsp. (2003), [Two formulas for computation of the area under the curve represent measures of total hormone concentration versus time-dependent change](https://pubmed.ncbi.nlm.nih.gov/12892658/), oryginalna praca metodologiczna, abstrakt publiczny; [rekord repozytorium Uniwersytetu Bazylejskiego](https://edoc.unibas.ch/entities/publication/94477dfc-3891-4f41-a94e-e2e5c7a1fb67). Nie kopiujemy danych ani warunków pomiaru.
- [Summary cortisol reactivity indicators: Interrelations and meaning](https://pmc.ncbi.nlm.nih.gov/articles/PMC4721456/), badanie zależności różnych skrótów, 2015. Użyte tylko pojęcie odrębności skrótów, bez odtwarzania badań, parametrów lub wskazań.
- [Balancing scientific accuracy and participant burden: testing the impact of sampling intensity on diurnal cortisol indices](https://pmc.ncbi.nlm.nih.gov/articles/PMC9420386/), badanie metodologiczne, 2016, kontekst wpływu częstotliwości punktów na skrót. Nie jest instrukcją wykonywania badań zdrowotnych.

| Link uzupełniający | Autor, region, data, język wg metadanych | Pytanie |
|---|---|---|
| [Numerical Integration, 20/35](https://www.youtube.com/watch?v=4iFzgYvZTwU) | D. Ginestar Peiro, UPV, Hiszpania, 17.01.2019, metadane EN | Dlaczego pole trapezu uwzględnia szerokość przedziału? |
| [Trapezoidal Method](https://www.youtube.com/watch?v=odTLaEJqZDU) | M. del Carmen Gómez Collado, UPV, 6.11.2014, metadane EN | Czym różni się aproksymacja od rzeczywiście znanej krzywej? |
| [Trapezoidal Rule: Example 1](https://www.youtube.com/watch?v=Kcka3EicAys) | NC School of Science and Mathematics, USA, ok. 2016, EN | Porównaj jednostkę pola z jednostką wysokości. |
| [Chapter 19 Numerical Integration Formulas Part 1](https://www.youtube.com/watch?v=4ph24gz4kyk) | S.-W. Lee, Soonchunhyang University, Korea Płd., 19.05.2019, tytuł EN, język nagrania niepotwierdzony | Zidentyfikuj, dlaczego wysokości i czasy są odrębnymi danymi. |

Publiczne metadane zweryfikowano 26.12.2026, filmów nie odtworzono, nie potwierdzono napisów, licencji, dostępności regionalnej ani języka ścieżki audio. Są to materiały matematyczne, nie kliniczne. Nie kopiujemy nagrań, muzyki ani grafik. Alternatywą jest przykład rozwiązany i rysunek autorski. Ocena nie wymaga oglądania filmu.
