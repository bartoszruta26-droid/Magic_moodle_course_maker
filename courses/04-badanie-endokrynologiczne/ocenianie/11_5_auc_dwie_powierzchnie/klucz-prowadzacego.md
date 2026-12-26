# 11.5 – Klucz prowadzącego i rubryka: całka względem zera i poziomu bazowego

Ten dokument stanowi oddzielny klucz do zadania o danych papierowych. Nie wolno używać go do interpretowania rzeczywistej dokumentacji medycznej. Współrzędne, żetony i czas modelu nie stanowią protokołu, normy ani kryterium klinicznego. Nawet przy arytmetycznie poprawnym wyniku nie wyznaczamy progu odpowiedzi biologicznej, nie planujemy procedur, nie zmieniamy leczenia. Ocenie podlega umiejętność definiowania rachunku, pracy z niejednoznaczną etykietą i opisu zakresu modelu. Po zadaniu wyjaśnij różnicę między odcinkiem prostym użytym matematycznie a pomiarem rzeczywistym. Wszystkie osoby i przykłady pozostają fikcyjne.

## Klucz A – trzy przebiegi

| Karta | Pierwsze pole | Drugie pole | G | B | I | Koniec − początek |
|---|---:|---:|---:|---:|---:|---:|
| U | 8 | 16 | 24 | 12 | 12 | 0 |
| V | 14 | 28 | 42 | 30 | 12 | 0 |
| W | 8 | 16 | 24 | 36 | −12 | 0 |

Wszystkie wartości pól mają jednostkę żeton×krok Z, ostatnia kolumna ma jednostkę żeton. W U największa wysokość 6 występuje w środku sekwencji, a na obu krańcach jest 2. B jest prostokątem o wysokości 2 i szerokości 6. W V każda wysokość U zwiększona jest o trzy żetony. Pierwsze pole zmienia się z 8 na 14, drugie z 16 na 28, czyli G wzrasta o 18. B również wzrasta o 18. Ostatecznie I nie zmienia się. Jest to własność arytmetyczna przy stałym przesunięciu wszystkich wysokości i identycznym oknie, a nie twierdzenie o jednakowej odpowiedzi dwóch rzeczywistych osób.

W W wysokości krańcowe wynoszą 6, a środkowa 2. Pierwszy trapez ma średnią wysokość 4 i szerokość 2, zatem pole 8. Drugi ma średnią wysokość 4 i szerokość 4, zatem pole 16. G jest identyczne jak w U, lecz B jest większe od G o 12. I ma więc znak ujemny. To skutek położenia umownego przebiegu względem jego własnej pierwszej wysokości. Nie oznacza braku żetonów, ponieważ żadna źródłowa wysokość nie jest ujemna. Nie jest też wynikiem oznaczenia zaburzenia, choroby ani skali czynności.

Porównanie U i V: jednakowe I przy różnych G. Porównanie U i W: jednakowe G przy przeciwnych wartościach I. Wszystkie trzy różnice końcowych i początkowych wysokości są zerowe, ale nie są to trzy jednakowe przebiegi. W modelu te trzy rezultaty pozwalają zrozumieć, dlaczego jeden skrót nie zastępuje całej serii. G odpowiada na pytanie o pole względem zera. I odpowiada na pytanie o pole podpisane względem pierwszej wysokości. Różnica wysokości odpowiada na pytanie o dwa końce, nie o wnętrze okna.

Przykład poprawnego raportu: „U i V mają identyczne I w tym samym oknie i względem własnego poziomu pierwszego, chociaż ich G różni się o 18. U i W mają identyczne G równe 24, lecz I to odpowiednio 12 i −12. Wszystkie trzy kończą się na swoich poziomach początkowych; same skróty nie dokumentują całej krzywej.”

Jeżeli uczestnik napisał „V jest silniejsze”, poproś o dopisanie, co dokładnie porównał i w jakiej jednostce. Termin „silniejsze” jest bez definicji niejednoznaczny. W modelu dopuszczamy „większe G”, lecz nie kliniczną hierarchię. Jeżeli podał I w W jako 12, należy powrócić do definicji różnicy ze znakiem i sprawdzić, czy nie użył wartości bezwzględnej.

## Klucz B – rzeczywiste punkty modelu

P ma przedziały 2 i 4. Pola: pierwsze 4×2 = 8, drugie 5×4 = 20, czyli G=28. B=2×6=12, I=16. Q ma dwa przedziały po 3; pierwsze pole 4×3=12, drugie 5×3=15, czyli G=27. B=12, I=15. Różnica P−Q to 1 żeton×krok Z; obliczenie za pomocą Q zaniża modelową wartość P o jeden w obu rodzajach pola. Długość całkowita 6 jest identyczna, ale masa geometryczna przypadająca na przedział o średniej wysokości 5 jest inna. Nie trzeba zmieniać wysokości ani długości całkowitej, aby zmienić parametr wynikowy; wystarczy zmienić rozłożenie punktów wewnątrz okna.

Poprawny komunikat: „W eksporcie stracono potwierdzone położenie pośrednie. Założenie równych odstępów opisuje Q, nie P. Skrót G 27 i I 15 obliczony dla Q nie może być przypisany P bez zaznaczenia zmiany definicji współrzędnych.” W wierszu drugiego wariantu, gdy nie ma już czasu, można nadal podać trzy wysokości, ich kolejność, zakres od 2 do 6, zmiany wysokości o +4 i −2, a także różnicę końca i początku +2. Nie można obliczyć rzeczywistego czasu przedziałów lub pola G/I w jednostce żeton×krok Z. Nie należy podstawiać umownych równych odstępów bez utworzenia i wyraźnego opisania osobnego modelu. W zadaniu nie tworzymy zastępczych współrzędnych; brak pozostaje brakiem.

Jeżeli uczestnik pomnożył średnią arytmetyczną wysokości przez całkowite okno, pokaż kontrprzykład P/Q: ich zwykłe średnie i długości okna są identyczne, ale pola różne. Trzy liczby zapisane w porządku nie wyznaczają szerokości trapezów. W modelu do poprawnego zakończenia rachunku potrzeba danych i definicji, a nie wyłącznie spójnego układu tabeli. Nie używamy tej demonstracji do ustalania czasów pomiaru u rzeczywistych osób.

## Klucz C – zachowanie znaku

G w C: w pierwszym przedziale średnia wysokość 6 razy 2 daje 12; w drugim średnia 5 razy 4 daje 20. G=32. B=4×6=24. I=8. Przy poziomie bazowym 4 wartości względne to 0, +4, −2. Pierwszy przedział daje dodatnie pole 4. Drugi daje pole netto 4. W wariancie geometrycznym przejście przez linię bazową ma miejsce wewnątrz drugiego odcinka. Różnica wysokości względnych zmienia się liniowo z +4 do −2 na długości 4; do zera potrzeba 4/6 długości, czyli 8/3 kroku. Pozostałe 4/3 kroku przypada na część ujemną. Dodatnie pole drugiego fragmentu jest 4×(8/3)/2=16/3, a ujemne ze znakiem −2×(4/3)/2=−4/3. Ich suma to 4. Razem z pierwszym polem otrzymujemy 8.

Łączne pole dodatnie to 4+16/3=28/3; wielkość pola poniżej linii bazowej to 4/3. Suma bezwzględnych pól wynosi 32/3, nie 8. Obie liczby są geometrycznie sensowne tylko przy jawnej definicji i tych samych współrzędnych. Pierwsza opisuje sumę wielkości obu stron, druga opisuje bilans ze znakami. Nie stosujemy ich zamiennie. Rachunek nie potwierdza, że jakiekolwiek wielkości biologiczne zostały wydzielone lub usunięte z organizmu. W C2 dla wysokości 4/4/4 na tym samym oknie G=24 i B=24, I=0. Brak zmiany względem pierwszego poziomu nie zeruje pola względem zera.

Ocena rozwiązania części trójkątów: można przyjąć opis jakościowy i prawidłowe I, jeśli uczestnik poprawnie wyjaśni zasadę obu znaków. Pełne punkty za zakres i rachunki wymagają jawnego rozróżnienia dodatniej i ujemnej części przy założeniu odcinków prostych. Części te są jedynie obszarami geometrycznymi. Nie wolno zastępować zapisanych punktów wyliczonym przecięciem ani przedstawiać go jako dodatkowego pomiaru.

## Klucz D – audit i bezpieczny opis

| Karta | Wynik audytu | Właściwy zapis |
|---|---|---|
| D1 | G 24 minus B 12 daje I 12; okno i współrzędne są zgodne | Zachować definicje, jednostki i wersję |
| D2 | Nie wiadomo, czy 24 jest G, I, innym skrótem; brak jednostki i okna | „Wartość źródłowa 24; definicja i okno niepotwierdzone; nieporównywalna bez wyjaśnienia” |
| D3 | Poprawny rachunek ma błędną nazwę I | Oznaczyć G=42, B=30, I=12; zachować ślad korekty nazwy |
| D4 | Brak pierwszej wysokości unieważnia wyliczenie pełnego B i pełnego pola z niekompletnego okna | Osobno opisać pole potwierdzonego fragmentu, nie przypisywać mu pełnego zakresu |

W D4 nowa baza dla skróconego fragmentu zmienia zarówno czas, jak i przedmiot wskaźnika. Wtedy nie mamy po prostu „naprawionego” I dla pełnego modelu, tylko nowo zdefiniowany I na krótszym oknie względem pierwszego punktu tego okna. Jeśli dokument źródłowy nie zawiera potrzebnych wartości, zachowanie stanu braku ma pierwszeństwo przed pozornym uzupełnieniem zapisów. W zadaniu nie imputujemy, nie konstruujemy brakujących danych i nie manipulujemy rzeczywistą kartą. D2 natomiast nie jest podstawą do stwierdzenia, że wartość 24 jest błędna. Jej definicja pozostaje nieznana. Uczestnik powinien zachować tę różnicę w raporcie.

## Rubryka i weryfikacja oceniania

| Kryterium | Punkty maks. | Pełna odpowiedź |
|---|---:|---|
| A: trzy tabele, definicje i jednostki | 6 | Poprawne G, B, I i zmiana końcowa dla U/V/W; rozpoznanie obu kontrprzykładów |
| B: czas i zakres | 5 | Poprawne liczby P/Q, identyfikacja utraty zegara, opis bez imputacji |
| C: znak | 6 | G, B, I, pola dwóch znaków i różnica netto/bezwzględna |
| D: audit | 5 | Cztery właściwe statusy, nowy zakres skrócony, niezgadywanie definicji |
| Opis granic | 2 | Wyłącznie geometria papierowa, nie wnioski kliniczne |
| Razem | 24 | Praca merytorycznie kompletna |

Punktację nadaj według spełnionych elementów; drobna pomyłka rachunkowa nie powinna automatycznie zerować całego zadania, jeśli rozumowanie, zakres i jednostka pozostają poprawne. Każdy przypadek przypisania modelowym liczbom rozpoznania lub zaleceń rzeczywistej procedury wymaga korekty tekstu i ponownego omówienia granic niezależnie od punktacji. Ten warunek jest wewnętrzną zasadą dydaktyczną, nie egzaminem państwowym ani kryterium kwalifikacji klinicznej. Bank 12 pytań GIFT sprawdza te same dziedziny; po jednym punkcie za pytanie. Nie zmieniaj konfiguracji rzeczywistego Moodle; odrębne zastosowanie wymaga zatwierdzenia i testu importu. Statycznie zweryfikowano unikalne nazwy, jeden prawidłowy wariant i dwa dystraktory z informacją zwrotną w każdym pytaniu.

Informacja zwrotna powinna nazywać błąd w konkretnym miejscu, np. „W C prawidłowo obliczyłeś G, ale usunąłeś znak przy polu poniżej poziomu bazowego. Wróć do diagramu, rozpisz obie części i zaznacz, czy podajesz bilans, czy sumę wielkości.” Przy utracie czasu: „Nie znamy szerokości przedziału w utraconej karcie; wyjaśnij, które wnioski zachowują ważność bez czasu.” Ocena uczestnika nie wymaga danych osobowych, własnych doświadczeń zdrowotnych, nagrań lub pracy z aparaturą.

**Źródła do recenzji:** Pruessner i wsp. [PMID 12892658](https://pubmed.ncbi.nlm.nih.gov/12892658/), oryginalny opis dwóch formuł; [PMC4721456](https://pmc.ncbi.nlm.nih.gov/articles/PMC4721456/), porównanie wskaźników w badaniu metodologicznym; [PMC9420386](https://pmc.ncbi.nlm.nih.gov/articles/PMC9420386/), badanie wpływu zagęszczenia punktów. Przykłady z tych publikacji nie zostały odtworzone. Wzór geometryczny i karty napisano samodzielnie. Dokumenty wymagają recenzji pedagogicznej i merytorycznej przed użyciem kursowym.
