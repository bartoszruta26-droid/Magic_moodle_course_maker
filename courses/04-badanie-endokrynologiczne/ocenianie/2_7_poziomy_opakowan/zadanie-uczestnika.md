# 2.7 • Zadanie oceniane: poziom opakowania i jednoznaczność ilości w zapisie 📦

**Kurs badania endokrynologicznego, moduł wywiadu i dokumentacji.** Praktyka odczytywania i porządkowania informacji o ilościach podanych na różnych poziomach opakowania. Cały model dotyczy wymyślonych kart dydaktycznych, kolorowych żetonów tekturowych i papierowych pudełek. Nie ma w nim żadnych rzeczywistych produktów farmaceutycznych, nazw leków, dawek, schematów stosowania, decyzji terapeutycznych, danych osób ani instrukcji podawania substancji. Uczymy się zauważać niejednoznaczność dokumentu i zachowywać zakres informacji źródłowej. Nie jest to ćwiczenie z przeliczania dawkowania ani interpretacji rzeczywistego wywiadu klinicznego.

**Efekt uczenia:** uczestnik potrafi odróżnić liczbę opakowań od liczby elementów w każdym z nich i od liczby sztuk w całym zbiorze. Umie rozpoznać niepełne opakowanie, kilka odmian tej samej nazwy handlowej, zmianę wersji etykiety, opis nominalnej zawartości zamiast stanu rzeczywistego oraz brak danych potrzebnych do przeliczenia. Przygotowuje jednoznaczną, sprawdzalną notatkę bez zamiany przypuszczenia na fakt.

## 1. Instrukcja uczestnika

Przygotuj kartkę i ołówek. Wszystkie działania wykonuj na fikcyjnych danych podanych niżej, nie przynoś rzeczywistych produktów ani dokumentacji. W każdym zadaniu wybierz i zapisz jednostkę: pojedyncza karta K, wiązka W, karton Z lub inna jawnie zdefiniowana jednostka. Nie traktuj liczby bez jednostki jako pełnego zapisu. Oddziel dane źródłowe od wyliczeń; obliczoną liczbę oznacz jako pochodną wraz z warunkiem. Jeśli brakuje informacji, zachowaj jej brak i wyjaśnij, czego nie można wyznaczyć. Oceniana jest poprawność sześciu kart roboczych i uzasadnienia, nie tempo wykonania. Osobny klucz zawiera rozwiązania i rubrykę.

## 2. Teoria — trzy poziomy i dwa rodzaje ilości

W opisie złożonych opakowań liczba może odnosić się do pojedynczego elementu, grupy elementów albo nadrzędnego pudełka. Oznaczenie grupy nie jest tym samym co oznaczenie elementu. Standardy GS1 dotyczące hierarchii opakowań pokazują, że poszczególne poziomy mogą mieć własną identyfikację i odrębne właściwości. W papierowym modelu używamy wyłącznie fikcyjnych identyfikatorów literowych. Nie projektujemy kodów kreskowych, nie przypisujemy prawdziwych identyfikatorów żadnym produktom, nie opisujemy procesów regulacyjnych. Używamy matematycznej idei zależności między poziomami.

Zawartość deklarowana na etykiecie oznacza to, co opisano jako standardowy skład pełnego opakowania. Stan ustalony na konkretnym papierowym formularzu opisuje, ile elementów rzeczywiście stwierdzono w określonym modelu. Pełne opakowanie o deklarowanych dziesięciu kartach może zostać później częściowo opróżnione, a sama etykieta nie aktualizuje bieżącej zawartości. Różne wersje opakowań o tej samej potocznej nazwie mogą mieć odmienną zawartość. Dopóki nie ustalimy właściwego poziomu, wersji i warunku pełności, nie powinniśmy używać jednego współczynnika do wszystkich zapisów.

| Zapis | O jaką jednostkę chodzi | Granica wniosku |
|---|---|---|
| 4 K | pojedyncze karty | liczba sztuk wprost |
| 3 W | trzy wiązki | liczba kart nieznana bez składu każdej wiązki |
| 2 Z | dwa kartony | nie oznacza dwóch wiązek lub dwóch kart |
| W zawiera 6 K | deklaracja składu pełnego W | nie potwierdza pełności konkretnej wiązki |
| W1 ma obecnie 5 K | zapis rzeczywistego stanu w modelu | dotyczy jednego egzemplarza W1 |

![Karta, wiązka, karton i warunek pełności](../../materialy/2_7_ocena_poziomy_opakowan.svg)

```mermaid
flowchart TD
 A["📦 Karton Z"] --> B["2 wiązki W"]
 B --> C["Każda pełna W: 6 kart K"]
 C --> D{"Czy wszystkie wiązki pełne?"}
 D -->|Tak| E["12 kart K w pełnym Z"]
 D -->|Nieustalone| F["Deklaracja 12, stan nieustalony"]
 D -->|Nie| G["Użyj jawnego zapisu stanu"]
```

Alternatywa: pełny karton ma dwie wiązki, każda pełna wiązka ma sześć kart. Zatem deklarowana zawartość pełnego kartonu to dwanaście kart, ale przy nieznanej pełności stan pozostaje nieustalony. Jeżeli wiązki nie są pełne, potrzebny jest podany faktyczny stan, nie automatyczne mnożenie.

## 3. Rozwiązany przykład

Kartka katalogu podaje „dwa pełne kartony Z, jeden karton zawiera trzy pełne wiązki W, jedna wiązka zawiera cztery karty K”. Liczymy dwa kartony, sześć wiązek i 24 karty, bo 2×3×4=24. To jedna hierarchia, a nie trzy rozłączne zbiory: nie dodajemy do 24 ani 6 wiązek, ani 2 kartonów jako kolejnych kart. Teraz zmodyfikujmy opis: drugi karton jest otwarty i podano, że zawiera tylko dwie pełne wiązki. Pierwszy nadal ma trzy pełne. Stan to pięć pełnych wiązek, 20 kart, dwa kartony jako nośniki, ale tylko jeden pełny karton. W zapisie warto zachować oba pola: liczbę pojemników i ustaloną liczbę zawartych kart. Jeżeli nie podano stanu otwartego kartonu, jedyne poprawne obliczenie dotyczy pierwszego pełnego kartonu (12 kart) oraz deklarowanej pojemności dwóch pełnych kartonów (24). Nie rozstrzygamy stanu całkowitego. W takim wariancie 24 nie powinno być zapisane jako wynik obserwacji.

## 4. Sześć stacji ocenianych 🧩

### A. Hierarchia i licznik

Fikcyjny magazyn kart ma dwa pełne kartony Z1 i Z2. Każdy zawiera cztery pełne wiązki, każda wiązka po pięć kart K. Obok kartonów leżą dwie pełne wiązki tego samego typu oraz trzy luźne karty. Narysuj tabelę z trzema poziomami, odnotuj, które elementy znajdują się wewnątrz kartonów, a które poza nimi. Policz liczbę wszystkich kart, liczbę wiązek (łącznie z zawartymi w kartonach), liczbę kartonów i liczbę kart luźnych. Następnie zapisz wynik w jednym zdaniu z podaniem, która liczba reprezentuje stan w sztukach. Porównaj swoje działanie z błędnym obliczeniem 2+10+53. Wyjaśnij, dlaczego nie wolno dodawać liczby opakowań do ich zawartości w tych samych jednostkach. Ułóż krótki słowniczek własnych oznaczeń, aby czytelnik nie pomylił luźnej karty z kartą zawartą w wiązce. Na koniec wprowadź wariant: dwie luźne wiązki są już wliczone w kartony, a nie leżą obok. Policz ponownie i podkreśl informację zmieniającą wynik.

### B. Ta sama nazwa, różna zawartość

Katalog ma dwie wersje papierowej wiązki o skróconej nazwie „Zestaw A”: W-v1 zawiera w pełnej wiązce osiem kart; W-v2 zawiera sześć kart. Na kartce widnieje zapis „trzy pełne zestawy A”, bez określenia wersji. Wyznacz wszystkie możliwe liczebności kart przy założeniu, że każda wiązka jest jedną z dwóch wersji. Nie zakładaj automatycznie, że wszystkie trzy muszą mieć tę samą wersję. W tabeli podaj liczbę wiązek v1, liczbę v2 i sumę sztuk. Następnie omów dwa dodatkowe zapisy: „wszystkie trzy są v1” oraz „dwie są v2 i jedna v1”. Oblicz liczbę kart w każdym wariancie. Wyjaśnij, jak zmienia się zakres wniosku po podaniu wersji, i napisz neutralną prośbę o doprecyzowanie tożsamości wiązek. Nie traktuj nazwy skróconej jako jednoznacznego identyfikatora oraz nie przypisuj hipotetycznego składu do rzeczywistego przedmiotu.

### C. Pojemność kontra ustalony stan

Trzy wiązki B1, B2, B3 mają jednakową etykietę „pełna wiązka: 10 kart”. W pobranym papierowym protokole B1 opisano jako pełną, B2 jako zawierającą siedem kart, B3 jako otwartą o nieustalonej zawartości. Oblicz deklarowaną pojemność trzech pełnych wiązek i potwierdzoną liczbę kart B1+B2. Ustal, czy można podać dokładną liczbę wszystkich kart. Jeżeli na potrzeby dodatkowego wariantu zadania założono, że B3 zawiera nie więcej niż dziesięć i nie mniej niż zero kart, oblicz zakres możliwego stanu całego zbioru. Oddziel ten warunkowy zakres od wniosku z dokumentu, który takiego założenia nie podaje. W tabeli wpisz „deklaracja”, „stan ustalony”, „status braku”. Wyjaśnij, dlaczego otwarte opakowanie nie jest automatycznie puste ani pełne. Zaproponuj neutralne zdanie dokumentacyjne, które wymienia brakującą informację, nie sugerując określonej liczby.

### D. Zestaw mieszany i skład według rodzaju

Jeden pełny karton C zawiera trzy wiązki P po sześć kart czerwonych oraz dwie wiązki Q po cztery karty niebieskie. Ustal liczbę wiązek i liczbę kart każdego rodzaju, a potem sumę wszystkich kart. Teraz przyjmij, że masz dwa identyczne pełne kartony C i jedną dodatkową wiązkę Q poza kartonami. Policz czerwone i niebieskie karty oraz sumę. Wyjaśnij, dlaczego średnia liczba kart na wiązkę nie wystarczy do odtworzenia liczby kart każdego rodzaju. Zbuduj kontrprzykład: zestaw o takiej samej łącznej liczebności kart jak pojedynczy C, ale innym składzie kolorów. Nie musi on mieć tych samych wiązek. Określ, co potwierdza suma, a czego nie potwierdza. Przygotuj raport, który zachowa skład, a nie tylko pojedynczy wynik sumaryczny.

### E. Dwie wartości, pozorna sprzeczność

Fikcyjna karta źródłowa z wersji v1 mówi „2 kartony D, każdy z 3 wiązkami”, a inny dokument v2 mówi „6 wiązek D”. Trzeci zapis mówi „każda wiązka D ma 7 kart”. Załóż na początku, że wszystkie dokumenty dotyczą tego samego pełnego zbioru w tym samym stanie i tej samej wersji składu. Ustal, czy pierwsze dwa zapisy są zgodne, oraz oblicz liczbę kart. Następnie usuń założenie o tożsamości stanu i wersji. Czy sama zgodność liczb wystarczy do ustalenia, że dokumenty dotyczą dokładnie tych samych pojemników? Napisz dwa możliwe opisane stany zgodne z poszczególnymi zapisami, ale różniące się tożsamością egzemplarzy. W osobnej kolumnie przedstaw źródła, jednostki i jawnie przyjęte warunki. Wskaż, której wartości nie można sumować z inną jako dodatkowej dostawy, dopóki nie wyjaśniono relacji dokumentów. Zaproponuj formę doprecyzowania bez niszczenia pierwotnych notatek.

### F. Notatka końcowa i warianty

Papierowa lista dostawy ma wpis „5 opakowań M”. Etykieta katalogu M w wersji A określa 12 kart w pełnym kartonie; wersja B określa 9 kart w pełnej wiązce. W osobnej notatce wskazano „dwa kartony A pełne, jedna wiązka B pełna; status pozostałych dwóch opakowań nieustalony”. Przygotuj tabelę: identyfikator znanego zakresu, poziom opakowania, wersja, status pełności, liczba kart ustalonych warunkowo. Policz wyłącznie znaną część. Wskaż, co pozostaje nieustalone w całej dostawie. Dlaczego obliczenia 5×12 i 5×9 nie opisują ustalonego stanu? Zaproponuj neutralne pytania o poziom, wersję i pełność dwóch pozostałych opakowań. Zapisz osobno możliwy zakres w dodatkowym modelu, w którym oba nieznane są pełnymi opakowaniami A lub B, i wyraźnie oznacz to jako nowo przyjęty warunek. Przygotuj końcowy raport z czterech części: materiał źródłowy, znana część, brakujące informacje, ewentualny warunkowy przykład. Nie dodawaj klinicznej interpretacji ani dawki.

## 5. Materiały źródłowe

- GS1, [Global Data Model Attribute Implementation Guide, hierarchia opakowań](https://ref.gs1.org/guidelines/gdm-implementation/1.3.0/), 2021, międzynarodowy, EN. Materiał opisuje poziomy identyfikacji i skład opakowań.
- GS1 Ireland, [Which GTIN is this? Packaging Hierarchies](https://www.youtube.com/watch?v=lg4Dz9yezjw), 23.04.2020, Irlandia/EN. Wyłącznie koncepcja odróżniania poziomów.
- GS1 UK, [6. Assigning the correct GTIN](https://www.youtube.com/watch?v=yVM8qSSuLK0), 11.06.2025, UK/EN. Materiał kontekstowy dotyczący identyfikacji opakowań, nie tworzymy kodów.
- Europe IT Consulting GmbH, [Packaging Hierarchy (English)](https://www.youtube.com/watch?v=5DRA0JEqAg8), 23.05.2025, EN, Niemcy według nazwy kanału (region niepotwierdzony). Wyłącznie odróżnienie poziomów, nie stosowanie procedur raportowania.

Metadane sprawdzono 26.12.2026, bez potwierdzenia pełnego odtworzenia i licencji na ponowne używanie nagrań. Nie kopiowano materiałów audiowizualnych. Wszystkie przykłady i grafiki w tym zadaniu są autorskie.

🎞️ [Interaktywny H5P](../../h5p/2_7_ocena_poziomy_opakowan.h5p): cztery hotspoty, cztery fazy, własna animacja i trzy pytania z feedbackiem. Dostępny odpowiednik tekstowy w przykładzie, tabeli, diagramie i kluczu. Pakiet sprawdzono statycznie, bez importu do Moodle i bez potwierdzenia runtime.