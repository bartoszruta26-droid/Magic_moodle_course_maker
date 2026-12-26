# 7.6 | 🧩 Pracownia formująca: granica, stan i ruch papierowych znaczników

Materiał uzupełniający dla tematu 7.6 kursu badania endokrynologicznego, przeznaczony wyłącznie do nauki rozumowania o abstrakcyjnych bilansach. Nie zawiera danych, parametrów lub objawów osób, wartości medycznych, klinicznych progów, instrukcji wykonywania badań, działań nagłych ani leczenia. Pudełka i znaczniki z gry nie odpowiadają narządom, płynom, substancjom biologicznym lub metodom medycznym. Wszystkie reguły dotyczą umownej papierowej wystawy. To nieoceniane ćwiczenie samodzielne, bez progu kwalifikacyjnego.

**Czas:** 155 minut, w tym 115 minut praktyki. Materiały: kartka z dwoma narysowanymi polami, ołówek, opcjonalne papierowe żetony z symbolami X, Y. Nie są potrzebne żadne urządzenia ani substancje. Nie wykonujemy żadnych rzeczywistych pomiarów. Odpowiedzi można przygotować wyłącznie w tabeli tekstowej. Klucz [oddzielnie](7_6_praktyka_granica_stan_ruch_klucz.md).

## 🎯 Cele

Uczestnik odróżnia stan od transferu, określa granicę analizowanego układu i przewiduje, które przesunięcia są wewnętrzne, a które przekraczają granicę. Rozróżnia sumę ruchów od zmiany netto, umie zachować osobne bilanse dwóch typów znaczników, wskazuje przypadki niedookreślenia przy obserwowaniu tylko końcowych stanów. Potrafi zbudować dwie różne historie o identycznym wyniku, rozpoznać niespójny spis i zapisać ograniczenie wniosku. Efekt dotyczy formalnej interpretacji symbolicznych danych, nie działania w sytuacji medycznej.

## 📘 Teoria: co właściwie liczymy?

W fikcyjnym archiwum są dwa pudełka A i B. Na zewnętrznym stole Z leżą znaczniki. Liczba znaczników w pudełku w danej chwili jest stanem. Liczba znaczników przechodzących w określonym przedziale między pudełkami jest transferem. Te dwa pojęcia odpowiadają różnym pytaniom. Stan mówi o tym, ile znajduje się w wybranym miejscu na początku lub na końcu. Transfer mówi o zdarzeniach zachodzących między tymi chwilami. Dwie kolejne fotografie nie zawsze pozwalają opowiedzieć wszystkie zdarzenia między nimi.

W naszej grze pojedynczy znacznik pozostaje tym samym obiektem, dopóki go nie przesuniemy. Nie tworzymy ani nie niszczymy znaczników. Jeżeli przyjęta granica obejmuje A i B, każde przesunięcie pomiędzy nimi zmienia stan jednego pudełka i drugiego w przeciwnych kierunkach, ale nie zmienia sumy w obydwu. Jeśli granica obejmuje tylko A, to samo przesunięcie jest już przekroczeniem granicy. Wyrażenie „wewnętrzny transfer” nie oznacza zatem rodzaju znaczników, lecz relację do wybranej granicy. Nie można sklasyfikować transferu, nie wiedząc, co obejmuje układ.

W obliczeniu przyjmujemy konwencję: wejście do analizowanego zbioru ma dodatni znak, wyjście ujemny. Jeśli w tabeli pojawia się liczba ruchów w każdą stronę, zapisujemy je oddzielnie. Zmiana netto to wejścia minus wyjścia, a całkowita liczba zdarzeń przeniesienia to suma obu liczb. Przykładowo trzy znaczniki przeniesione z A do B, a dwa wracające z B do A dają transfer netto jednego znacznika z A do B i pięć zdarzeń przeniesienia. Nie oznacza to pięciu różnych znaczników: ten sam znacznik mógł wykonać kilka ruchów. Różne pojęcia wymagają różnego rodzaju dowodu.

Gdy obserwujemy stan początkowy i końcowy, ich różnica powinna odpowiadać wejściom pomniejszonym o wyjścia w granicach reguł gry. Jeżeli zarejestrowano jedynie zmianę o dwa, może to odpowiadać wejściu dwóch i zerowemu wyjściu, ale także wejściu pięciu i wyjściu trzech. Nie wybieramy bez uzasadnienia jednej historii. Nawet kiedy dwa zbiory mają na końcu tę samą liczebność, mogła zajść intensywna wymiana obiektów. Matematycznie stan końcowy ogranicza zbiór możliwości, a nie odtwarza całej drogi.

Znaczniki X i Y mogą być liczone osobno. Jeśli dany transfer przenosi X, nie wpisujemy go do licznika Y tylko dlatego, że oba wyglądają podobnie na uproszczonym diagramie. Bilans całkowity wynika z sumy bilansów obu rodzajów. Poprawny wynik dla całości nie gwarantuje jednak poprawnego wyniku dla każdego rodzaju. Nadmiar jednego i niedobór drugiego mogą dać zgodną sumę. Im bardziej złożony opis, tym ważniejsze jest zachowanie typów i ich źródłowych oznaczeń. Nie należy traktować zgodności sumy jako automatycznego dowodu poprawności kompletnej historii.

Rozróżniamy też liczebność obiektu oraz liczebność etykiet. W naszym archiwum zduplikowanie kartki z opisem znacznika nie tworzy nowego znacznika. Gdy w spisie znajdują się dwie kopie opisu tego samego symbolu, suma wierszy może być większa od liczby rzeczywistych fikcyjnych obiektów. W tej pracowni każdy przekaz ma swój identyfikator, a kopia wpisu pozostaje kopią. Zasada kopii jest dodatkowym ograniczeniem interpretacji, nie częścią samej arytmetyki.

![Granica A+B, przesunięcia między A i B, wejście ze stołu Z, wynik bilansu](../assets/7_6_praktyka_granica_stan_ruch.svg)

*Rysunek 1. Autorski schemat. Alternatywa: obrys obejmuje dwa pola; strzałka między nimi nie zmienia sumy w obrysie, strzałka przekraczająca obrys zmienia stan łączny. Każdy ruch ma kierunek i osobny zapis.*

```mermaid
flowchart LR
 Z["Stół Z"] -->|wejście| A["Pudełko A"]
 subgraph U["Granica A+B"]
 A -->|ruch wewnętrzny| B["Pudełko B"]
 B -->|ruch powrotny| A
 end
 B -->|wyjście| Z
```

Alternatywa: wybieramy A i B razem; tylko ruchy między Z i którymkolwiek pudełkiem przekraczają granicę. Przeniesienia w środku zmieniają rozkład, nie sumę w A+B.

## 🧩 Rozwiązany przykład

Na początku A zawiera siedem papierowych znaczników, B pięć. Na stole Z są inne znaczniki. W grze zapisano trzy ruchy: A→B trzy, Z→A cztery, B→Z dwa. Dla A wynik to 7−3+4=8. Dla B wynik to 5+3−2=6. Suma wzrosła z 12 do 14. Można to sprawdzić bez odtwarzania szczegółów wewnętrznych: wejście przez granicę A+B to cztery, wyjście dwa, netto +2. Ruch A→B nie pojawia się w bilansie całkowitym, choć jest potrzebny do obliczenia stanu A i B oddzielnie. W całej historii odnotowano dziewięć zdarzeń przeniesienia znaczników (3+4+2), z czego sześć przekroczyło granicę A+B.

W innym zapisie dodano później ruch B→A dwa i A→B dwa. Końcowy stan pozostaje 8 i 6, lecz liczba ruchów wzrosła o cztery. Jeżeli mamy tylko fotografie początku i końca, nie rozstrzygniemy, który zapis odpowiada zdarzeniom. Jeżeli mamy zapis poszczególnych unikalnych przekazów, można rozróżnić obie historie. Nie używamy końcowego wyniku do uzupełnienia konkretnych zdarzeń, których nie zaobserwowano. W ćwiczeniu nie ma podstawy do interpretowania analogii jako opisu organizmu lub wartości medycznej.

## 🛠️ Pracownia 1. Granica widoku (20 minut)

Początek: A ma 9 znaczników, B ma 6. W poniższej tabeli każdy wiersz opisuje osobne zdarzenie gry, wszystkie znaczniki tego samego typu.

| Ruch | Kierunek | Liczba |
|---|---|---:|
| R1 | Z→A | 5 |
| R2 | A→B | 4 |
| R3 | B→A | 1 |
| R4 | B→Z | 3 |
| R5 | Z→B | 2 |

1. Narysuj stan początkowy i odtwórz kolejne stany po każdym ruchu. Zapisz wynik oddzielnie dla A i B.
2. Przyjmij granicę A+B. Wybierz ruchy zewnętrzne, podaj sumę wejść, wyjść i zmianę netto. Następnie ustal liczbę ruchów wewnętrznych.
3. Zmień granicę na samo A. Które ruchy stały się zewnętrzne dla A? Podaj jego wejścia i wyjścia. Nie zmieniaj historii gry.
4. Redaktor napisów twierdzi, że R2 jest wewnętrzny niezależnie od przyjętej granicy. Wyjaśnij różnicę w dwóch zdaniach, wykorzystując konkretny fragment tabeli.
5. Przygotuj krótkie sprawozdanie, które będzie czytelne bez oglądania rysunku. Zawrzyj granicę, stan początkowy, stan końcowy, liczbę zdarzeń i zmianę netto.

Sprawdź, czy w każdym kroku wynik pozostaje nieujemny. W tym modelu jest to zwykłe ograniczenie liczby papierowych obiektów, nie próg działania. Jeżeli wynik staje się ujemny, odtwórz użyte znaki oraz założenia i sprawdź, czy nie użyłeś ruchu dwa razy.

## 🛠️ Pracownia 2. Ta sama zmiana, inna historia (25 minut)

Pudełko A miało początkowo 10 znaczników, a na końcu 13. Dysponujemy czterema hipotezami dotyczącymi wejścia i wyjścia w tym przedziale.

| Hipoteza | Wejście | Wyjście |
|---|---:|---:|
| H1 | 3 | 0 |
| H2 | 6 | 3 |
| H3 | 9 | 6 |
| H4 | 4 | 2 |

1. Ustal, które hipotezy są zgodne z końcowym stanem. Dla każdej oblicz liczbę zdarzeń oraz transfer netto.
2. Przyjmij, że dodatkowy spis mówi o łącznej liczbie dziewięciu zdarzeń przekroczenia granicy. Która hipoteza pozostaje? Wyjaśnij, dlaczego dopiero drugie źródło rozstrzyga wybór.
3. Bez tego dodatkowego spisu zaproponuj dwie inne pary wejście–wyjście zgodne ze wzrostem o trzy. Uzasadnij, dlaczego nie wolno wyprowadzić jednej dokładnej liczby ruchów z samego wyniku końcowego.
4. Do hipotezy H2 dopisano, że wszystkie wejścia nastąpiły przed wyjściami. Ułóż inną możliwą historię o tych samych liczbach, zaczynając od wyjścia. Sprawdź każdy stan.
5. Napisz, które informacje pochodzą z końcowej fotografii, które z dodatkowego spisu, a które są wyłącznie Twoimi konstrukcjami logicznymi.

W odpowiedzi odróżnij liczbę zdarzeń od liczby unikalnych znaczników. Jeśli ten sam znacznik może powrócić, żadna z par nie wystarcza do ustalenia, ile odrębnych obiektów przekraczało granicę. Potrzebne byłyby identyfikatory.

## 🛠️ Pracownia 3. Dwa typy (25 minut)

W pudełkach są znaczniki X i Y, oznaczenie każdego pozostaje trwałe. Początek A: X=6, Y=4; początek B: X=2, Y=5. Zapisano A→B trzy X, B→A dwa Y, Z→A jeden X i B→Z trzy Y.

1. Oblicz stany końcowe A i B w czterech oddzielnych polach. Podaj sumy X i Y w granicy A+B na początku i na końcu.
2. Podaj łączną liczebność na początku i końcu. Sprawdź zgodność z transferami zewnętrznymi. Który bilans jest szczegółowszy i dlaczego?
3. W wydruku P zamieniono końcowe etykiety X i Y w A, pozostawiając sumę. Sprawdź, czy zgadza się bilans całkowity, oraz czy zgadzają się bilanse obu typów. Wskaż, co pozwala znaleźć niespójność.
4. Zaproponuj przykład innego błędu opisu, który nie zmienia sumy ani w pojedynczym pudełku, ani w całej parze, ale zmienia obie liczebności typu w A. Nie manipuluj prawdziwymi danymi; tworzysz wyłącznie fikcyjny kontrprzykład.
5. Narysuj tabelę kontrolną z kolumnami: typ, stan początkowy, zewnętrzne wejście, zewnętrzne wyjście, przewidywany stan końcowy, odczytany stan końcowy. Zaznacz różnicę pomiędzy arytmetyczną zgodnością a rzeczywistą historią gry.

W liczbach używaj tylko jednostki „znacznik”. Nie podstawiaj rzeczywistych jednostek laboratoryjnych lub nazw substancji. Celem jest wykazanie, że po agregacji znika informacja o składzie.

## 🛠️ Pracownia 4. Brakująca liczba i zakres możliwości (25 minut)

Pudełko A zawierało 12 znaczników, a później zawiera 14. Wykaz wejść obejmuje R1=3 i R2=?, wyjść R3=2 i R4=?. Organizatorka przyjęła w grze, że R2 i R4 mogą przyjąć jedną z wartości 0,1,2,3. Nie jest to ograniczenie żadnej rzeczywistej substancji ani decyzji; chodzi o skończony model kombinatoryczny.

1. Zapisz równanie bilansu i znajdź wszystkie pary R2,R4 zgodne z danymi. Możesz użyć tabeli 4×4, przekreślając niemożliwe pola.
2. Oblicz dla każdego rozwiązania całkowitą liczbę wejść i wyjść, a następnie wszystkie zdarzenia przekroczenia granicy.
3. Drugi wykaz zawiera poprawiony odczyt R4=2. Wskaż, jakie możliwości pozostają i jak zmienił się zakres informacji. Zachowaj poprzedni widok jako V1.
4. Trzeci niezależny wykaz twierdzi, że R2=0. Czy wszystkie trzy zapisy mogą jednocześnie być poprawne przy regułach modelu? Wskaż konkretną sprzeczność, a nie domniemaną przyczynę.
5. W raporcie wyjaśnij, dlaczego niezgodność oznacza konieczność rozróżnienia wersji i źródeł, nie dowodzi jednak, które z nich są błędne.

## 🛠️ Pracownia 5. Recenzja zbiorczego komunikatu (20 minut)

Fikcyjny redaktor wystawy napisał: „W A+B przybyło pięć znaczników, ponieważ w środku przesunęliśmy pięć. A ma na końcu tyle samo, więc nie zaszedł żaden ruch. Każdy ruch to inny znacznik. Suma się zgadza, więc typy X i Y są na pewno poprawne. Skoro w V2 uzupełniono brakujące pole, to już w V1 znaliśmy jego wartość”.

Wskaż pięć błędów i skoryguj je, używając liczb i przypadków z wcześniejszych pracowni. Zaproponuj pięć pól krótkiego formularza, które pozwolą odróżnić granicę, okres, bilans netto, zdarzenia i nieznaną informację. Dodatkowo przedstaw własny miniaturowy kontrprzykład o trzech unikalnych znacznikach i co najmniej czterech ruchach, w którym stan końcowy A jest równy początkowemu. Własny model powinien być całkowicie tekstowy, z identyfikatorami, kierunkiem i kolejnością zdarzeń. Podaj możliwie precyzyjny opis, który nie wymaga domyślania się historii.

## Źródła i multimedia

- [OpenStax, Chemistry 2e, Phases and Classification of Matter](https://openstax.org/books/chemistry-2e/pages/1-2-phases-and-classification-of-matter), EN, publikacja podręcznikowa; ogólne pojęcie zachowania ilości materii. W tym rozdziale stosujemy wyłącznie dyskretny papierowy model.
- [LearnChemE, Material Balances: Screencasts](https://learncheme.com/quiz-yourself/interactive-self-study-modules/material-balances/material-balances-screencast/), University of Colorado Boulder, EN, materiał wyjaśniający granicę bilansu (kontekst inżynierski, nie kliniczny).
- [LearnChemE, General Balance for Material Balances](https://www.youtube.com/watch?v=10qbOTikL1k), USA/EN, 2011-11-14, wykład, ogólny bilans.
- [NPTEL-NOC IITM, Fundamentals of Material Balances](https://www.youtube.com/watch?v=XtfBYZuA7rI), Indie/EN, 2019-05-06, wykład o układzie i otoczeniu.
- [Pi-stacja Chemia, Prawo zachowania masy](https://www.youtube.com/watch?v=16GJAqYPEzY), Dobrawa Szlachcikowska, Fundacja Katalyst Education, PL, 2020-04-23, wideo. Autor wskazuje licencję CC BY-NC-SA 4.0 z ograniczeniami wykorzystania składników filmu; udostępniamy wyłącznie link.
- [Krótkie Lekcje, Chemia klasa 7: Prawo zachowania masy](https://www.youtube.com/watch?v=_-oGll4qd20), PL, 2025-05-05, wideo z kontekstem szkolnym; dodatkowe omówienie zachowania ilości, nie instrukcja do odtwarzania doświadczeń.

Sprawdzono publiczne metadane i opisy stron 26.12.2026; nie potwierdzano odtworzenia ani praw do kopiowania innych nagrań. Diagramy i zadania autorskie. [Samosprawdzenie](7_6_praktyka_granica_stan_ruch.gift) z osobnym kluczem, bez importu do Moodle.
