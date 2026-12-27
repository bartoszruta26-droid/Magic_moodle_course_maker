# 12.7 · Praktyka formująca: pełny obraz, komunikat o zmianie i utracony kontekst

> Materiał samodzielny, nieoceniany, powiązany z efektem kształcenia dotyczącym rozumienia informacji przekazywanej na odległość. Wszystkie przykłady to fikcyjne papierowe tablice ekspozycji bibliotecznej, bez rzeczywistych obserwacji osób, pomiarów, urządzeń medycznych, diagnoz, procedur, terapii, progów albo postępowania klinicznego. Nie jest to instrukcja obsługi systemu ani programowania. Nie należy przenosić tej zabawy na rzeczywistą opiekę zdrowotną. Przed wykorzystaniem w nauczaniu wymagana recenzja dydaktyczna.

## 🎯 Co właściwie wiadomo z komunikatu?

Dwie osoby znajdują się w różnych salach biblioteki. Jedna układa na tablicy trzy papierowe karty z oznaczeniami A, B i C. Druga otrzymuje papierowe wiadomości o tym, co na tablicy się znajduje. Nie ma możliwości osobistego spojrzenia na pierwszą tablicę. Jej wiedza wynika z treści i zakresu przekazanych opisów, nie z samego faktu, że informacje zostały wysłane. Zadaniem kursanta jest odróżnienie opisu całego stanu od opisu zmiany wybranego elementu i określenie, kiedy poprzednie dane pozostają uzasadnionym oparciem. Jest to kompetencja czytania informacji, a nie wykonywania badania.

Przyjmijmy litery X, Y, Z jako trzy dowolne figury. Nie oznaczają one kategorii zdrowia ani realnych parametrów. Posługujemy się trzema typami kartek:

| Typ | Przykład | Znaczenie |
|---|---|---|
| P, pełny obraz | P3: A X, B Y, C Z | wszystkie pola opisane dla rundy 3 |
| Z, zmiana | Z4: B Y → X | tylko pole B przechodzi z Y do X, między rundą 3 i 4 |
| N, niezmienność | N5: wszystkie pola jak w rundzie 4 | pełna deklaracja niezmienności, obejmuje zakres wskazany na kartce |
| ? | brak kartki dla rundy | nie ma podstawy do stwierdzenia, co się stało |

Nie każda informacja pochodząca z odległego miejsca jest pełnym obrazem. Zmiana jednego pola nie oznacza z konieczności, że wszystkie pozostałe pola opisano. W tym ćwiczeniu definiujemy kartkę Z jako pełną listę zmian w danej rundzie i tylko w tej rundzie. Jeśli karta Z4 wskazuje zmianę B, wiadomo z tej definicji, że A i C pozostają takie jak w rundzie 3. Jeżeli nie znamy stanu w rundzie 3, nie odtworzymy ich wartości z samego Z4. Oznaczenie przed zmianą jest kontrolnym szczegółem dotyczącym wyłącznie B; nie odtwarza całej tablicy.

Kartka N również ma znaczenie zależne od odniesienia. Jeśli mówi, że wszystkie trzy pola w rundzie 5 pozostają jak w rundzie 4, musimy wiedzieć, jakie były ich wartości w rundzie 4, aby opisać konkretne figury. Można więc wiedzieć, że nic się nie zmieniło między dwiema rundami, i nadal nie znać całego stanu. Jeżeli N obejmuje tylko pole A, informacja o pozostałych polach nie jest zawarta w tym komunikacie. W zadaniach oznaczymy zakres jawnie. Brak kartki nie jest rodzajem kartki N. Nie wolno dopisywać niezmienności w miejsce pustej informacji.

Pełny obraz P może przywrócić wiedzę o całej tablicy w jednej wskazanej rundzie po luce w wiadomościach. Nie dowodzi jednak, jakie figury znajdowały się pomiędzy dwoma pełnymi obrazami. Jeśli zdjęcia przed i po przerwie pokazują X, nie oznacza to, że X było tam stale przez cały czas. Mogło wystąpić przejście X → Y → X. W modelu istnieje wiele możliwych historii prowadzących do tego samego wyniku. Dlatego stan późniejszy i przebieg wcześniejszy to różne przedmioty opisu.

W informatyce podobne pojęcia występują w rozróżnieniu zapisów zmian i obrazu stanu, opisywanym przez źródła dotyczące event sourcing. Nie uczymy tutaj architektury aplikacji, przesyłania danych ani instalacji. Zapożyczamy wyłącznie ideę, że opis stanu i opis kolejnych zmian to różne formy reprezentacji. W rzeczywistej dziedzinie występują dodatkowe znaczenia, ograniczenia i wymagania, których kartonowa tablica nie odwzorowuje.

## 🧩 Rozwiązany przykład

Tablica początkowa P0: A X, B Y, C Z. Kolejne znane kartki to Z1: B Y → X; nie ma żadnej kartki dla rundy 2; Z3: C Z → Y; P4: A Y, B X, C Y; N5: wszystkie pola jak w rundzie 4.

| Runda | Kartka | A | B | C | Uzasadnienie |
|---|---|---|---|---|---|
| 0 | P0 | X | Y | Z | kompletna obserwacja |
| 1 | Z1 | X | X | Z | jedna opisana zmiana |
| 2 | brak | ? | ? | ? | brak pełnej wiadomości |
| 3 | Z3 | ? | ? | Y | pole C jawnie kończy w Y |
| 4 | P4 | Y | X | Y | nowa pełna obserwacja |
| 5 | N5 | Y | X | Y | odniesienie do znanej rundy |

W rundzie 3 znak Z przed zmianą podany przy polu C pozwala stwierdzić, że tuż przed przejściem C było Z, zatem w tym ściśle zadanym modelu C2 = Z. Doprecyzowujemy tabelę: początkowy opis rundy 2 zawierał same niewiadome, ale informacja Z3 daje później częściowy dowód o C2. Nie mówi nic o A2 i B2. Zachowujemy w dokumentacji różnicę między tym, co dostępne było początkowo, a tym, co dopiero później można odtworzyć z jawnego odniesienia. Nie wstawiamy wartości Y z P4 do pustych komórek wcześniejszych rund. Możemy mieć pewność co do P4, N5 i pola C3, ale nie odtworzymy całej historii A oraz B.

```mermaid
flowchart LR
   P["📋 P: wszystkie pola"] --> Z["Z: jawna zmiana"]
   Z --> U["? brak rundy"]
   U --> C["Z: wiemy tylko wskazane pole"]
   C --> R["P: nowy pełny obraz"]
   R --> N["N: znana niezmienność"]
```

Alternatywa: najpierw pełny obraz, potem zmiana, luka, jawne częściowe odtworzenie i nowy pełny obraz; ostatnia niezmienność odnosi się do znanego obrazu. Historia w luce pozostaje niepełna. [Autorski SVG](12_7_praktyka_pelny_obraz_i_zmiana.svg) i [autorski GIF](12_7_praktyka_pelny_obraz_i_zmiana.gif), oba przeznaczone do papierowego modelu, GIF jeden przebieg czterech faz bez migotania, napisy i tekst poniżej. 

## 🧪 Stacje samodzielne

### A. Jeden stan i jedna zmiana

P0: A X, B Y, C Z. Z1: A X → Y. N2: wszystkie pola jak w rundzie 1. Z3: B Y → Z. Na osobnej kartce napisano „runda 2: nic nowego”, ale nie jest jasne, czy odnosi się do wszystkich pól. Korzystaj z jednoznacznego N2, a nie z odręcznej notatki. Zapisz tabelę A, B, C dla rund 0–3. Każdy wiersz opisz jako pełną obserwację, stan odtworzony z łańcucha, albo inny wynik. Wskaż, czy karta Z3 sama wystarczyłaby komuś, kto nie posiada kart P0, Z1 i N2, do poznania całej tablicy. Jak wiele pól byłoby dla niego ustalonych? Wyjaśnij różnicę między kompletnością treści kartki a kompletnością wiedzy o tablicy. Nie uznawaj odtworzonego wiersza za nowe, niezależne spojrzenie na tablicę.

### B. Ta sama wartość po przerwie

P0: A X, B Y, C Z. Dla rund 1 i 2 brak wszelkich wiadomości. P3: A X, B Y, C Z. Naszkicuj dwie historie zgodne z tymi danymi. W pierwszej żadna wartość się nie zmienia, w drugiej zmienia się wyłącznie A z X na Y między 0 i 1, następnie z Y na X między 2 i 3. Możesz również wymyślić trzecią historię z odmienną wartością B. Zapisz, które stwierdzenie jest wspólne wszystkim historiom: stan początkowy, stan końcowy, brak zmian, czy przebieg? Następnie przyjmij, że dopisano N2, obejmującą wszystkie pola i odnoszącą się do rundy 1. Nadal nie ma opisu rundy 1. Czy teraz wiadomo, co znajdowało się na tablicy w rundzie 2? Które spośród zaproponowanych historii są zgodne również z N2? Przygotuj zdanie, które nie myli braku obserwowanej zmiany z obserwowaną niezmiennością.

### C. Zmiana z jawnie podaną wartością początkową

P0: A X, B Y, C Z. Z1: B Y → Z. Brak kart dla rundy 2. Z3: A Y → Z. N4: wszystkie pola jak w rundzie 3. Ułóż stan dla rundy 0, 1, 2, 3 i 4, dopisując „?” przy każdej nieustalonej wartości. Po Z3 masz informację wsteczną o polu A w rundzie 2 oraz bieżącą dla A w rundzie 3. Ustal, czy N4 pozwala opisać pozostałe pola. Zastanów się, jak różniłby się wniosek, gdyby Z3 zamiast wartości początkowej i końcowej oznaczała tylko „A zmieniono na Z”. Zapisz, które wartości można przypisać tylko w pierwszym wariancie. Wyjaśnij, dlaczego na podstawie podanej pary nie rekonstruujemy, kiedy A zmieniło się z X na Y, poza tym, co wynika z numerów rund. Nie twórz dodatkowych zdarzeń jako faktów.

### D. Niezmienność o ograniczonym zakresie

P0: A X, B Y, C Z. Nie ma kartki dla rundy 1. N2 dotyczy tylko pola A i mówi, że A2 jest takie jak A1, bez podania figury. Z3 mówi wyłącznie o przejściu B Y → X, ale w tej stacji jawnie oznaczono, że jest to komunikat częściowy i nie rozstrzyga pozostałych pól. Następnie P4: A Z, B X, C Y. Wypisz pięć zdań możliwych do uzasadnienia, w tym przynajmniej jedno zdanie o relacji między wartościami bez znajomości samych wartości. Wyjaśnij, czy N2 uzasadnia wniosek A2 = X; czy Z3 pozwala ustalić B2 oraz B3; czy można przenieść N2 na C. Wskaż wyraźnie, jakie informacje D różnią się od definicji pełnej listy zmian w poprzednich stacjach. Zmiana zakresu jest częścią zadania, nie wyjątkiem dopowiadanym przez kursanta.

### E. Kolejność rund a kolejność odbierania

P0: A X, B Y, C Z. Otrzymano kartki w kolejności Z3: A Y → Z, potem Z1: A X → Y, następnie N2: wszystkie pola jak w rundzie 1. Każda oznacza swoją pierwotną rundę i jest wiarygodna w fikcyjnym modelu. Po pierwszej kartce Z3 można ustalić jedynie wybrane fakty o A2 i A3, nie pełen stan między 0 i 3. Po otrzymaniu Z1 nadal nie ma kartki 2. Dopiero po N2 dostępna jest cała historia w zadanym modelu.

Przygotuj trzy zapisy wiedzy: po pierwszym odbiorze, po drugim i po trzecim. Rozróżnij numer rundy od kolejności otrzymania kart. Który z zapisów uzasadnia wszystkie pola A, B, C w rundzie 3? Czy wcześniejsza niepewność była błędem odbiorcy? Napisz krótkie wyjaśnienie, dlaczego przybycie późniejszej informacji może uzupełnić wcześniejszy brak, lecz nie należy retroaktywnie udawać, że odbiorca wiedział wszystko od początku. Bez wskazania rzeczywistych urządzeń, systemów czy metod transmisji.

### F. Dwa kompletne raporty o tej samej rundzie

P0: A X, B Y, C Z. P1α: A Y, B Y, C Z. P1β: A Z, B Y, C Z. Obie kartki deklarują rundę 1 i pełny zakres pól; nie ustalono, która została sporządzona poprawnie. Z2: A Y → X, pełna lista zmian. P3: A X, B Y, C Y. Wszystkie kartki mówią o tej samej tablicy, ale fakt autentyczności nie jest ustalony. Sporządź zapis konfliktu dla A1, wspólne informacje dla B1 i C1, a następnie oddziel twierdzenie zakodowane w Z2 od wniosku, że cała historia była zgodna. Jeżeli założysz poprawność Z2, która wersja P1 pasuje do modelowej wartości poprzedzającej zmianę? Czy to przesądza, dlaczego druga kartka różni się? Jakie stwierdzenie o P3 można zapisać jako obserwację, a czego nie rozstrzyga w sprawie P1? Przygotuj końcowy neutralny komunikat zaznaczający konflikt, warunkową zgodność jednej wersji i niezależną informację o rundzie 3. Nie przypisuj winy.

## 🖼️ Projekt H5P — NIEOPERACYJNA SPECYFIKACJA

W kursie nie stwierdzono zgodnego lokalnego bogatego pakietu, więc nie powstał plik H5P. SVG i GIF są rzeczywistymi, oryginalnymi zasobami, natomiast prezentacja poniżej to projekt dla przyszłej recenzji, nie działająca animacja H5P. Na ekranie 1 uczeń otwiera punkt „pełny obraz” i zapisuje wszystkie pola. Feedback: P0 posiada wszystkie trzy wartości. Ekran 2 odsłania Z1, uczeń wybiera jedyną zmienioną kartę, feedback: A i C wynikają z poprzedniego znanego stanu. Ekran 3 pokazuje pustą rundę i Z3; uczeń odróżnia „?” od N, feedback: C3 jawne, C2 częściowo odtworzone, A i B nieustalone. Ekran 4 otwiera P4, uczeń wybiera wynik o wcześniejszej historii, feedback: P4 przywraca stan tylko w swojej rundzie. Ekran 5 prosi o opis N5 i końcowy komunikat; feedback: znane odniesienie pozwala odtworzyć stan 5, ale nie rozstrzyga historii 2. Nawigacja klawiaturą przy przyszłej implementacji, czytelne etykiety, brak licznika czasu, brak wymaganego odtwarzania i bez migotania. Nieruchomy SVG, powyższa tabela i tekst są pełną alternatywą, nie ma oceny Moodle.

## Źródła i materiały uzupełniające

[Microsoft Learn, Event Sourcing pattern](https://learn.microsoft.com/azure/architecture/patterns/event-sourcing) oraz [CQRS pattern](https://learn.microsoft.com/azure/architecture/patterns/cqrs), EN: wyłącznie pojęcie stanu, sekwencji zmian i obrazu w określonym momencie. Nie stosujemy opisanego tam oprogramowania i nie przenosimy tej analogii jako rekomendacji medycznej.

- [Event Sourcing, Martin Fowler, YOW! 2016](https://www.youtube.com/watch?v=ck7t592bvBg), GOTO Conferences, opublikowany 14.11.2022, EN, międzynarodowy wykład.
- [Event Sourcing architecture with Azure Cosmos DB & Azure Functions](https://www.youtube.com/watch?v=6yiFgUN7ask), Microsoft Developer, 29.09.2021, EN.
- [How Azure Cosmos DB enables Event Sourcing architecture and powers e-commerce](https://www.youtube.com/watch?v=WMfUEXtPkeY), Microsoft Developer, 4.05.2022, EN.

Zweryfikowano publiczne opisy i daty, nie oglądano nagrań. Licencje do kopiowania niepotwierdzone; tylko odsyłacze, nie pobierano materiałów ani nagrań. Materiały nie są wymagane, nie należy wykonywać technicznych demonstracji w ramach tego ćwiczenia. Nie udało się potwierdzić równoważnych źródeł PL/CZ/SK/RU/ZH w tym przebiegu, nie wymyślano linków.

[Osobny klucz](12_7_praktyka_pelny_obraz_i_zmiana_klucz.md) · [12 pytań samosprawdzenia](12_7_praktyka_pelny_obraz_i_zmiana_samosprawdzenie.gift), nieocenianych, bez importu do Moodle.
