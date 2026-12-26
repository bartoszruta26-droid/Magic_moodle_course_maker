# 50.1. ♿ Praktyka formująca: dostępny komunikat i równoważne ścieżki

**Kurs czteroletni, semestr IV.** Samodzielny materiał uzupełniający do zagadnienia technologii wspomagających. Nie stanowi zaliczenia ani instrukcji dobierania, regulacji, obsługi wyrobów medycznych czy oceny osób. W całym materiale posługujemy się wyłącznie papierowymi makietami fikcyjnego katalogu bibliotecznego, nie rzeczywistymi użytkownikami ani ich danymi. Nie odgrywamy niepełnosprawności i nie próbujemy diagnozować trudności innych osób. 

## 🎯 Efekt kształcenia

Technologia wspomagająca może ułatwiać udział w edukacji, komunikację i codzienne funkcjonowanie. Raport WHO i UNICEF podkreśla jednak także znaczenie środowiska, organizacji oraz dostępności informacji, a nie tylko obecności przedmiotu lub aplikacji. Sam fakt posiadania narzędzia nie dowodzi, że dowolny dokument jest czytelny z jego pomocą. Dziś badamy inną, ściśle ograniczoną kompetencję: projektowanie **równoważnej informacji i ścieżki wyboru** w papierowej makiecie neutralnego katalogu materiałów szkolnych. Potrafisz odróżnić treść od kanału, etykietę od symbolu, szybką ścieżkę od dostępnej alternatywy, wykonanie jednej czynności od ukończenia całego zadania. Uczysz się dokumentować granicę potwierdzenia, nie przesądzać o potrzebach osoby ani przypisywać jej ograniczeń.

Zachowanie autonomii oznacza, że alternatywa nie powinna bez konieczności przenosić decyzji na inną osobę. W prostym modelu informacyjnym można to ćwiczyć przez sprawdzenie, czy wszystkie drogi przedstawiają ten sam komplet opcji i czy wybór można poprawić. Nie chodzi o to, by jeden kanał narzucić wszystkim. 

## 1. Cztery warstwy papierowej makiety

| Warstwa | Pytanie do makiety | Przykład neutralny |
|---|---|---|
| Znaczenie | Czy wiadomo, którą opcję reprezentuje znak? | Symbol obok słowa „Atlas” |
| Dostęp do opcji | Czy wszystkie możliwości są obecne w równoważnej drodze? | Lista A, B i C zamiast samej ikony |
| Decyzja | Czy wybraną opcję można odróżnić od potwierdzenia? | Karta „wybrano B”, jeszcze nie wysłano |
| Powrót | Czy błędny wybór da się poprawić bez utraty treści? | Cofnij, zachowując wcześniejsze wpisy |

W3C WAI wyjaśnia znaczenie etykiet, obsługi klawiaturą i unikania kodowania tylko za pomocą koloru. W naszym szkolnym papierowym odpowiedniku nie weryfikujemy programu ani zgodności ze standardem. Analizujemy zawartość kart i logiczną drogę pomiędzy nimi. Każda strona i każdy symbol mają jawny identyfikator. Zwykła drobna zmiana etykiety, np. „Dalej” zamiast „Potwierdź zapis”, może wpływać na to, czy odbiorca rozumie konsekwencję decyzji. Przy makiecie nie wnioskujemy o tym, czego konkretna osoba potrafi używać — sprawdzamy cechy przedstawienia.

![Cztery warstwy: znak i nazwa, opcje, decyzja i powrót](50_1_praktyka_rownowazne_sciezki.svg)

```mermaid
flowchart TD
 Z[Znak i nazwa opcji] --> O[Pełny zestaw opcji]
 O --> W[Wybór i podsumowanie]
 W --> P{Potwierdzić?}
 P -->|Tak| S[Zapis informacji]
 P -->|Nie| K[Powrót do wyboru]
 K --> O
```

Alternatywa: najpierw identyfikacja opcji, potem dostęp do całego zestawu, następnie wybór i podsumowanie. Potwierdzenie kończy zapis. Brak potwierdzenia pozwala powrócić do pełnej listy. Diagram nie przedstawia procesu klinicznego.

## 2. Przykład rozwiązany: katalog czterech broszur

Biblioteka fikcyjna F przygotowała dwie karty wyboru broszur. Karta wizualna A zawiera cztery prostokąty: 1 Atlas, 2 Słownik, 3 Zeszyt, 4 Mapa. Karta tekstowa B zawiera nazwy Atlas, Słownik, Zeszyt. W A po wybraniu numeru pojawia się podsumowanie i dwa pola: „potwierdź” oraz „zmień wybór”. W B nazwa wybrana z listy natychmiast staje się ostatecznym zapisem. Redaktor ogłosił, że obie drogi są równoważne, bo przedstawiają katalog. Ustalamy dokładnie, w czym mają tę samą funkcję, a gdzie już nie.

Pierwsza różnica dotyczy zestawu opcji: B nie reprezentuje pozycji 4. Druga dotyczy decyzji: A odróżnia wybór od potwierdzenia, B ich nie rozdziela. Trzecia dotyczy powrotu: A pozwala wrócić i zmienić zaznaczenie, B tej możliwości nie opisuje. Nie jest wystarczające dodanie napisu „wersja dostępna” do B. Dwie ścieżki powinny oferować ten sam zakres treści i konsekwencji, jeśli mają pełnić tę samą funkcję. 

Poprawiona papierowa karta B zawiera wszystkie cztery broszury, podsumowanie wybranej nazwy oraz odrębne pola „potwierdź” i „zmień wybór”. Nie musi wyglądać tak samo jak A. Może zawierać ładniejsze, większe litery, inny układ lub więcej szczegółów, pod warunkiem że znaczenie wymaganych działań i dostępne opcje odpowiadają sobie. Ograniczony wniosek: makiety A i B po korekcie mają równoważną logikę przedstawienia dla czterech opisanych broszur; nie jest to dowód dostępności wdrożonej usługi ani ocena czyjejkolwiek funkcji. 

## 3. 📝 Sześć zadań do samodzielnego wykonania

Nie otwieraj klucza przed zapisaniem pierwszych odpowiedzi. Każda stacja ma własny produkt i kryterium: tabela etykiet, porównanie zbiorów, mapa kolejności, projekt informacji zwrotnej, alternatywa dla animacji i scenariusz korekty. Jeśli chcesz pracować wyłącznie tekstowo, przepisz identyfikatory oraz zależności słownie.

### A. Etykieta i znaczenie

W katalogu ćwiczeniowym R trzy pozycje są przedstawione przez zielone, czerwone i niebieskie koło. Autor legendy zna nazwy pozycji: zielone to Atlas, czerwone to Mapa, niebieskie to Słownik. W kopii K zielone oraz czerwone koła zamieniono miejscami, ponieważ redaktor chciał zmienić kolejność, ale nie przeniesiono razem z nimi tekstowej listy. Katalog R posiada pełną legendę tylko w osobnym załączniku. Przygotuj tabelę z trzema niezależnymi identyfikatorami, nazwami, dawnym położeniem i położeniem po zmianie. Zaproponuj sposób zachowania znaczenia przy kolejnej zmianie kolejności, który nie wymaga rozpoznawania barw i nie opiera się wyłącznie na pozycji. Wyjaśnij różnicę między poprawieniem legendy a zmianą rzeczywistej opcji. Ustal, czy kolejność listy powinna być zachowana jako zależność merytoryczna, czy też jest wyłącznie układem graficznym. Uzasadnij to na podstawie zadanej funkcji katalogu.

### B. Równoważność dwóch list

Wersja S przedstawia sześć broszur oznaczonych kodami A–F. Wersja T zawiera nazwy odpowiadające A, B, D, E oraz dwukrotnie F, ponieważ tytuł F wydrukowano na dwóch kartach. Kody i tytuły ujęto w osobnym spisie. Dla każdej pozycji ustal, czy jest obecna w S oraz T. Oblicz liczbę kart, unikalnych opcji oraz opcji nieobecnych w T. Następnie zaproponuj minimalną zmianę zestawu T, zachowując istniejący tekst, kiedy jest prawidłowy. Uzasadnij, czy sama jednakowa liczba kart wystarcza do stwierdzenia równoważności. Rozważ drugi przypadek: jeżeli F drukowano dwukrotnie w dwóch różnych rozmiarach liter, czy oba warianty mogą pozostać bez zmniejszenia dostępności innej pozycji? Zaproponuj legendę, dzięki której dwie formy tej samej broszury nie wyglądają jak dwie niezależne opcje.

### C. Ścieżka skrócona i pełna

W papierowej makiecie U każda karta prowadzi do następnej przez opisane pole. Droga wizualna: Start → wybór broszury → wybór języka → podsumowanie → potwierdzenie albo powrót. Droga tekstowa: Start → wybór broszury → potwierdzenie. Projektant uważa ją za bardziej wygodną, bo ma mniej kart. Ustal, które wybory stracił odbiorca drugiej drogi; oddziel skrócenie drogi od ograniczenia jej zawartości. Opracuj równoważną drogę tekstową w postaci kolejności pól, przyjmując, że uczestnik może wybrać PL albo EN, i może zmienić oba wybory. Twój model może łączyć pola na jednej karcie, jeśli pozostaje czytelny. Nie projektuj programu ani rzeczywistego formularza. Wyjaśnij, dlaczego mniejsza liczba ekranów nie musi być wadą, a jednak utrata wyboru języka jest zmianą funkcji.

### D. Informacja zwrotna i utrzymanie kontroli

W makiecie V uczestnik może wybrać kod A lub B. Przed potwierdzeniem wybiera B. Karta podsumowania wyświetla „Dziękujemy” bez nazwy wyboru, po czym jedynym polem jest „OK”. Druga wersja wyświetla „Wybrano B; jeszcze nie zapisano” i zawiera dwa pola „Zapisz B” oraz „Wróć do wyboru”. Ustal, czego odbiorca pierwszej wersji nie może wiedzieć. Zaproponuj dwie krótkie wiadomości: po wyborze B, ale przed potwierdzeniem; i po anulowaniu wyboru. Dodatkowo zaprojektuj informację o powrocie do wcześniejszego wyboru A bez sugerowania, że już wysłano zgłoszenie. Rozważ, czy w drugiej wersji napis „Zapisz B” jest wystarczający, gdy kod B nie ma jawnej nazwy. Uzasadnij, jak połączyć nazwę i konsekwencję w jednym polu.

### E. Alternatywa dla czterech odsłon

Makieta W pokazuje cztery następujące po sobie plansze: 1 przyjęto wybór A; 2 pokazano nazwę broszury; 3 przedstawiono możliwość zmiany języka; 4 potwierdzono wybór. Wersja animowana eksponuje etap 3, ale końcowa plansza nie zawiera informacji o możliwości zmiany języka. Zredaguj alternatywę tekstową, która zachowuje kolejność i znaczenie wszystkich czterech etapów, w szczególności rozróżnia stan przed potwierdzeniem i po nim. Zaproponuj jedną statyczną infografikę z numerami i podpisami, niewymagającą obserwowania ruchu. Opisz, jak można wyjaśnić znaczenie etapu 3 osobie korzystającej wyłącznie z opisu tekstowego, bez dodatkowego domysłu o jej możliwościach. Sprawdź, czy plansza końcowa może być mylnie interpretowana jako jedyny możliwy stan. Podaj jedno zdanie zapobiegające takiej interpretacji.

### F. Wspólna poprawka i granice deklaracji

Zespół fikcyjnej biblioteki Y opracował kartę numer 7 z trzema wyborami, opisami i podsumowaniem. Wersja 7a ma niejasny napis „Dalej”, który faktycznie oznacza potwierdzenie. Wersja 7b zmienia napis na „Potwierdź wybór”, dodaje powrót, lecz usunęła nazwę trzeciej broszury z listy alternatywnej. Wersja 7c zachowuje odrębne potwierdzenie, powrót oraz wszystkie trzy nazwy w obu makietach. Sporządź krótkie porównanie zmian. Wybierz wersję do dalszej recenzji papierowej i napisz informację o tym, co już sprawdzono, czego nie sprawdzono, i jakiego rodzaju testy pozostałyby do rzeczywistego wdrożenia (bez przeprowadzania ich). Rozróżnij poprawność informacji w makiecie i rzeczywistą dostępność dla różnych użytkowników. Zaproponuj komunikat, który nie obiecuje pełnej zgodności urządzenia ze standardem, lecz uczciwie określa zakres wykonanej pracy.

## 4. Mapa interaktywna i alternatywa

[H5P: cztery warstwy równoważności](../h5p/50_1_praktyka_rownowazne_sciezki.h5p) — cztery punkty odkrywania, cztery fazy, autorska animacja bez dźwięku, trzy pytania i feedback. Wykonaj etapy w dogodnym tempie: nazwa; pełne opcje; potwierdzenie; powrót. Tekstowy odpowiednik: w pierwszej karcie symbol ma jednoznaczną nazwę, w drugiej porównujemy cały zbiór, w trzeciej pokazujemy podsumowanie i odrębne potwierdzenie, w czwartej cofamy się do możliwości zmiany. Przy pytaniach z wyboru najpierw uzasadnij własną odpowiedź, dopiero potem przeczytaj feedback. Pakiet repozytoryjny zweryfikowany statycznie, nie zaimportowano go ani nie sprawdzono renderu w Moodle. 

[Karta rozwiązań i samooceny](50_1_praktyka_rownowazne_sciezki_klucz.md) • [12 pytań samosprawdzenia](50_1_praktyka_rownowazne_sciezki_samosprawdzenie.md)

## 5. Źródła i materiały audiowizualne

- [WHO/UNICEF, Global Report on Assistive Technology, 2022](https://www.who.int/publications/i/item/9789240049451) — międzynarodowy raport o dostępie, środowisku i uczestnictwie, angielski.
- [W3C WAI, Accessibility Principles](https://www.w3.org/WAI/fundamentals/accessibility-principles/) oraz [Designing for Web Accessibility](https://www.w3.org/WAI/tips/designing/) — źródło zasad etykiet, alternatyw, pełnych funkcji i orientacji, angielski. Odnosimy je tylko do treści papierowego modelu.
- [WHO/UNICEF, Assistive technology changes lives](https://www.youtube.com/watch?v=G8R92IQH0h8), 2022, angielski, materiał międzynarodowy; kontekst udziału w życiu, nie instrukcja doboru wyrobu.
- [WHO, Assistive technology: improving access through four steps](https://www.youtube.com/watch?v=e1TqInVnFFQ), 2019, angielski, międzynarodowy; zapoznaj się wyłącznie z kontekstem organizacyjnym i rolą przeszkolonych specjalistów, nie odtwarzaj czynności.
- [W3C WAI, Web Accessibility Perspectives: Keyboard Compatibility](https://www.youtube.com/watch?v=93UgG72os8M), 17.05.2016, angielski, międzynarodowy; [wersja z audiodeskrypcją](https://www.youtube.com/watch?v=1rBwxGMT9ZM). 

Metadane i opisy zweryfikowane 26.12.2026, daty dwóch filmów WHO według roku wynikającego z metadanych. Nie weryfikowano pełnej ścieżki dźwiękowej ani licencji na reprodukcję; linki publiczne mogą zmienić dostępność. Nie kopiujemy filmów ani muzyki, wszystkie grafiki są własnymi abstrakcyjnymi makietami. Źródła międzynarodowe uzupełniają lekcję, nie zastępują specjalistycznego przeglądu.
