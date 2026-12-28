# 13.2. Podstawowe pojęcia EBM — losowy dobór i losowy przydział to różne pytania

📚 **Moduł 13. Medycyna oparta na dowodach | papierowa pracownia pojęć**

Zajęcia dotyczą terminologii statystycznej potrzebnej do czytania literatury. Nie opisują prawdziwych badań, ludzi, danych zdrowotnych, leków, procedur, terapii ani decyzji klinicznych. Nie projektujemy ani nie prowadzimy badania na osobach lub rzeczywistych materiałach. Wszystkie zestawy i oznaczenia są fikcyjnymi zapisami katalogu papierowych kart. Nie wykonujemy żadnego faktycznego losowania; w kartach wyraźnie zapisano przyjęte hipotetyczne reguły i gotowe wyniki. Przed wykorzystaniem w rzeczywistym nauczaniu wymagana jest recenzja specjalisty.

## 1. Cel i organizacja

W literaturze EBM spotykamy zarówno pojęcie próby, jak i pojęcie losowego przydziału. Samo słowo „losowy” nie wystarcza do ustalenia, o której z tych czynności mowa. Czytelnik powinien umieć oddzielić pytanie o pochodzenie zestawu od pytania o sposób podziału już istniejącego zestawu na grupy.

Po zajęciach uczestnik rozróżni dwa hipotetyczne etapy: wybór podzbioru z katalogu oraz oznaczenie elementów wybranego zbioru. Odczyta, czy obie reguły opisano jako losowe, czy tylko jedną, lub czy informacji o którejś brakuje. Wskaże, czego nie można wywnioskować z samego faktu losowości. Rozpozna, że równa liczebność grup nie dowodzi losowego przydziału, a losowy przydział nie uzupełnia kart nigdy niewybranych do zestawu. Uzasadni swoje odpowiedzi w poprawnych jednostkach: element katalogu i oznaczenie grupy.

Do pracy wystarczą wydrukowane tabele i ołówek. Nie trzeba generować losowych liczb, wykorzystywać aplikacji, włączać jakiegokolwiek urządzenia ani przeprowadzać doświadczenia. Własne odpowiedzi można zapisać w formie tekstowej. Słowo „próba” oznacza tu abstrakcyjny podzbiór identyfikatorów, nie próbkę biologiczną. Słowo „przydział” oznacza przypisanie znaku X lub Y na już wydrukowanej karcie, nie rozdzielanie osób lub świadczeń.

## 2. Teoria w czterech polach

W statystyce losowy dobór próby i losowy przydział są odrębnymi pojęciami. [OpenStax, Introductory Statistics 2e, pojęcia rozdziału 1](https://openstax.org/books/introductory-statistics-2e/pages/1-key-terms) definiuje przydział losowy w związku z organizowaniem jednostek w grupy, a pojęcia losowego pobierania próby dotyczą wyboru elementów z szerszego zbioru. Rozróżnienie jest istotne przy ocenie opisu metodologicznego, lecz nie gwarantuje prawdziwości dowolnego wniosku. Zasady rzeczywistych badań są bardziej złożone od naszej łamigłówki.

**U — uniwersum.** Zbiór, z którego hipotetycznie pochodzą karty. Nie zakładamy, że obejmuje wszystkie istniejące obiekty na świecie. W zadaniach jest to dokładnie podana lista, np. A–H. To zakres odniesienia do pytania o dobór.

**D — dobór.** Ustalenie, które karty z uniwersum znalazły się w opisanym zestawie. Gdy w zadaniu wprost założono prosty losowy dobór o określonej liczności, każdy podzbiór tej liczności jest równie prawdopodobny. Jest to założenie o regule, a nie cecha pojedynczego wyniku. Gotowa lista sama nie potwierdza sposobu, w jaki powstała.

**P — przydział.** Przypisanie znaków X i Y elementom, które już należą do zbioru. Nie wybiera z uniwersum dodatkowych elementów i nie usuwa kart z przyjętej listy. Losowy przydział opisuje mechanizm przypisania etykiety, nie reprezentatywność całej listy.

**G — granica.** Wniosek powinien wskazywać, jakiego etapu dotyczy informacja. Losowy dobór może stanowić ważną podstawę wnioskowania o określonym uniwersum przy odpowiednich założeniach. Losowy przydział może wspierać rozróżnianie wpływu przypisania od wcześniejszych różnic przy odpowiednich dodatkowych założeniach. Żaden z tych opisów nie wystarcza samodzielnie do dowodu przyczynowości, nie zapewnia idealnej zgodności grup w konkretnej realizacji, a w naszej pracowni nie ma nawet wyników działania jakiegokolwiek czynnika. Uczymy się wyłącznie czytać zakres pojęcia.

W czterech kartach modelowych można jawnie stwierdzić, że oba etapy są losowe, jedynie dobór jest losowy, jedynie przydział jest losowy lub żaden nie jest opisany jako losowy. Osobną sytuacją jest brak informacji: jeżeli opis nie mówi, skąd pochodzi zestaw, nie wolno uznać ani losowości, ani jej braku za potwierdzone. Nie przypisujemy etapu na podstawie atrakcyjności diagramu, równych liczebności ani oznaczenia „badanie”.

| Opis D | Opis P | Czego dotyczy potwierdzone założenie? |
|---|---|---|
| losowy | losowy | pochodzenia listy i przypisania etykiet |
| losowy | określony bez losowości | tylko wyboru listy |
| określony bez losowości | losowy | tylko etykiet już wybranych kart |
| określony bez losowości | określony bez losowości | nie założono żadnego etapu losowego |
| nieznany | losowy | przydział opisano; o pochodzeniu listy brak danych |

![Autorska mapa wyboru kart i przypisania etykiet](mapa_doboru.svg)

**Rysunek 1.** Zbiór U zawiera karty A–H. Zestaw D zawiera A,C,F,H. Następnie przydział P oznacza te same cztery karty znakami X/Y, bez zmiany ich członkostwa. Granica G: nie potwierdza to cechy kart ani żadnego działania znaku. Symbole i tekst są głównymi nośnikami znaczenia.

```mermaid
flowchart TD
 U["📦 U: katalog A–H"] --> D["📋 D: wybrano A,C,F,H"]
 D --> P["🏷️ P: X dla A,F; Y dla C,H"]
 P --> G["🛑 G: czy opisano obie reguły?"]
```

Alternatywa: najpierw ustal zbiór odniesienia, odczytaj wybrany podzbiór, następnie zapisz etykiety tych samych kart i zaznacz, jak opisano każdy z etapów. W modelu nie przypisujemy etykiet rzeczywistym osobom ani nie oceniamy działania.

## 3. Rozwiązany przykład

Katalog U zawiera A, B, C, D, E, F, G, H. Karta R mówi wprost, że D zawiera losowo wybrane A,C,F,H. Przyjęto hipotetyczny prosty losowy dobór czterech kart. Karta P mówi, że w tym zestawie umownie przypisano X kartom A,F, Y kartom C,H. W opisie P nie ma informacji o losowości.

Czytelnik nie może uznać, że obydwa etapy były losowe. R podaje informację o wyborze podzbioru, ale P tylko wynik przypisania. Wydrukowana lista ma cztery obiekty; przypisanie dwóch etykiet X i dwóch Y nie zmienia listy. Z tego faktu nie wynika, że P powstał w wyniku losowego przydziału. W szczególności nie wystarcza stwierdzenie „grupy są równe liczebnie”.

Drugi model S mówi, że D={A,C,F,H} wybrano według ustalonego z góry porządku, bez losowości. Natomiast P jest według założenia losowy i w przytoczonym wyniku również przypisuje X do A,F oraz Y do C,H. Oba modele kończą z identycznym zapisem, ale mają inne jawnie podane reguły. Obserwacja samej końcowej tabeli nie pozwala ustalić, który opis jest właściwy.

| Karta | U | D | P | Granica |
|---|---|---|---|---|
| R | A–H | A,C,F,H, losowy | X:A,F; Y:C,H, reguła nieznana | nie potwierdzono losowości P |
| S | A–H | A,C,F,H, nielosowy | X:A,F; Y:C,H, losowy | nie potwierdzono losowości D |

Jeżeli chcemy porównać obie karty, musimy sprawdzić, czego dotyczy słowo „losowy”. Nie wystarczą liczby. Nie ma informacji o żadnej reakcji na etykiety X/Y, dlatego nie można orzec, że dany znak miał wpływ na jakąkolwiek cechę. W modelu R i S nawet wspólne członkostwo D nie potwierdza wspólnej metody doboru. Właściwe zdanie: „Przy jednakowym wyniku końcowym jawnie opisane reguły są różne, dlatego zakres wniosku również się różni”.

## 4. Pracownia

[Zadania — sześć stacji](praktyka.md) i [oddzielny klucz](prowadzacy.md). Wykonaj pierwszą próbę bez klucza.

## 5. Materiał interaktywny

[Mapa H5P](mapa_doboru.h5p) pozwala otworzyć cztery pola U/D/P/G, przeglądać cztery slajdy, zobaczyć jednorazową animację odkrywania kart oraz odpowiedzieć na pytania z feedbackiem. Pełna alternatywa w tabelach i przykładzie. Grafiki i animacja własne, bez cudzych zdjęć i muzyki. Weryfikacja statyczna pakietu, bez importu i testu renderowania Moodle.

## 6. Słownik

**Uniwersum:** jawnie określony zbiór odniesienia. **Próba:** wybrany podzbiór. **Losowy dobór:** pojęcie określające regułę wyboru elementów; w pracowni opisane wprost, nie wykonywane. **Losowy przydział:** reguła przypisania etykiet w istniejącym zbiorze. **Realizacja:** pojedynczy wynik hipotetycznej reguły, nie dowód jej własności. **Zakres wniosku:** informacja o tym, czego dotyczą dane i założenia.

## 7. Źródła

[Sprawdzone źródła i multimedia](media.md).
