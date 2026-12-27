# 36.1. Skrajny pierwszy zapis i regresja ku średniej — samodzielna praktyka formująca

**Semestr III, moduł 36.** Powiązanie programowe: ocena wiarygodności pomiaru, zakres interpretacji informacji. Materiał niezależny od istniejącego rozdziału. Ćwiczenie nieoceniane, bez progu zaliczenia, do samodzielnej nauki. Wszystkie liczby poniżej to z góry wymyślone punkty przy nazwach papierowych wzorów graficznych. Nie są to dane medyczne, wyniki eksperymentu, wartości referencyjne ani instrukcja badania lub działania wobec człowieka.

## 🎯 Cel i plan pracy

Po zakończeniu potrafisz odczytać warunek wyboru kart, oddzielić stabilny element konstrukcji liczby od przejściowego składnika zapisu, obliczyć średnie dwóch kolumn w tej samej grupie oraz opisać regresję ku średniej bez utożsamiania jej z koniecznym ruchem każdej obserwacji. Rozpoznasz też różnicę między faktem arytmetycznym a wyjaśnieniem, dlaczego rezultat nastąpił. Potrzeba papieru, ołówka oraz wydrukowanych tabel. Nie potrzeba żadnego sprzętu, aplikacji, osób do obserwacji ani dodatkowego zbierania danych.

Plan 155 minut: 20 minut pojęcia, 15 minut przykład, pięć stacji odpowiednio 20, 20, 20, 25 i 25 minut, 10 minut samosprawdzenie. Pracuj w dowolnym tempie. Zachowuj własne obliczenia także wtedy, gdy później je poprawiasz. Klucz w osobnym pliku podaje uzasadnienia, nie tylko liczby. Możesz wykonać wszystkie zadania bez grafiki lub materiałów filmowych.

## 📚 Pojęcia i granice modelu

Zapis w fikcyjnym katalogu składa się z liczby bazowej B i dodatkowej liczby E. Na pierwszej kartce widzimy X, czyli B powiększone o E1. Na drugiej widzimy Y, czyli to samo B powiększone o E2. Wszystkie składniki podaje autor modelu, nie trzeba ich odkrywać empirycznie. B jest niezmiennikiem wyłącznie w tej instrukcji. E1 i E2 mogą mieć różne znaki, lecz samo ich istnienie nie daje jeszcze prawa do stwierdzenia, że po skrajnym X wynik Y zawsze będzie bliższy średniej.

Warunek wyboru mógł powstać na podstawie X. Jeżeli wybieramy tylko karty o dużym X, wśród nich mogą znajdować się takie, których pierwszy dodatkowy składnik był dodatni. Przy kolejnych zapisach ten dodatni składnik nie musi się utrzymywać. Zjawisko regresji ku średniej dotyczy oczekiwanego, przeciętnego zachowania w określonym modelu dwóch współzmiennych wielkości. Nie jest nakazem zmniejszenia każdej liczby i nie wynika wyłącznie z tego, że liczba jest duża. W modelach, w których oba marginesy mają tę samą średnią i skalę, a zależność warunkowa jest liniowa o dodatnim nachyleniu mniejszym od jedności, przewidywana wartość drugiego zapisu dla skrajnego pierwszego jest bliższa wspólnej średniej. W naszych małych tabelach sprawdzamy jedynie przedstawione pary, nie oszacowujemy ogólnego prawa.

Warto odróżnić cztery informacje. Pierwszą jest zbiór wszystkich kart, do którego odnosi się średnia odniesienia M. Drugą jest grupa G, określona na podstawie jawnej kolumny. Trzecią jest para średnich XG i YG, liczonych dla dokładnie tych samych identyfikatorów. Czwartą jest odległość tych średnich od M, a także opis poszczególnych wyjątków. Zmiana zbioru, zmiana liczby odniesienia, nieporównywalność kolumn albo selekcja dokonana dopiero po zobaczeniu drugiego zapisu mogą zmienić odpowiedź. To inne zagadnienie niż błąd średniej, odchylenie standardowe, powtarzalność czy zgodność dwóch metod. Tutaj pytamy o warunek wyboru i przeciętną drugą wartość dla wybranych kart.

Nie należy utożsamiać średniego zbliżenia do M z polepszeniem dowolnej cechy. W modelu punkty to abstrakcyjne liczby, a wysoka ani niska wartość nie uzyskuje interpretacji jakościowej. Nie oceniamy też żadnej interwencji. Nie twierdzimy, że zapis E jest błędem urządzenia. Jest elementem definicji zadania, pozwalającym prześledzić osobno dwa składniki. Autorzy Bland i Altman zwracają uwagę na rolę selektowania grup skrajnych na podstawie pierwszej zmiennej. Ich opracowanie statystyczne stanowi inspirację dla pojęcia, nie dla przykładów, które tutaj są autorskie i niekliniczne.

## 🧩 Mapa rozumowania

![Schemat czterech kroków: baza, wybór na podstawie X, para X/Y i opis ograniczenia](../assets/36_1_praktyka_regresja_wybor_pary.svg)

*Rysunek 1. Autorska pomoc dydaktyczna. Nie pokazuje zjawiska empirycznego.*

```mermaid
flowchart LR
 A["B + E1: pierwszy zapis"] --> G["G: wybór kart według X"]
 G --> P["Te same identyfikatory: X oraz Y"]
 P --> M["Porównanie średnich z M"]
 M --> W["Opis różnicy i kontrprzykładu"]
```

Alternatywa tekstowa: najpierw ustal bazę i pierwszy składnik, wybierz rekordy wyłącznie zgodnie z regułą, dołącz drugą liczbę tylko dla tych identyfikatorów, policz obie średnie względem wspólnego odniesienia, następnie zapisz zarówno wynik grupowy, jak i wyjątek. Animacja nie jest potrzebna do wykonania zadania.

## 🔎 Rozwiązany przykład

W katalogu A są cztery karty. Ich ustalona baza wynosi po 10 punktów, pierwsze dodatki to kolejno 4, 2, −2 i −4. Drugie dodatki wynoszą −1, 1, −1 i 1. X wynosi zatem 14, 12, 8, 6, Y wynosi 9, 11, 9, 11. M jest umownie równe 10 i zgadza się z pełną średnią obu kolumn. Wybrano dwie karty o największych wartościach X, czyli A1 i A2. Suma X wynosi w tej grupie 26, średnia 13. Suma Y wynosi 20, średnia 10. Ich średnia odległość kierunkowa od M zmniejszyła się z 3 do 0. Nie oznacza to, że każda druga wartość wynosi 10: A1 ma 9, a A2 ma 11. Pierwsza karta znalazła się po drugiej stronie odniesienia. B pozostało takie samo, nie przewidziano żadnego działania zmieniającego karty.

Wybór dokonany według Y nie jest tą samą operacją. Największe Y mają A2 i A4, których X wynoszą 12 i 6. Średnia Y wynosi 11, średnia X wynosi 9. Gdy ktoś nazwałby drugi zbiór ponownie grupą wysokiego X, myliłby definicję. Dlatego w raporcie zamieszczamy identyfikatory oraz kolumnę wyboru. Użycie tej samej nazwy w dwóch zestawieniach nie gwarantuje zachowania tych samych elementów.

## ✍️ Stacja 1. Dwie wartości, jedna baza

Katalog B jest zamknięty. Ustalona liczba M wynosi 20. Nie ma w nim żadnej dodatkowej informacji. Wszystkie B są takie same, lecz E może zmieniać się między kolumnami.

| ID | B | E1 | E2 |
|---|---:|---:|---:|
| B1 | 20 | 6 | 7 |
| B2 | 20 | 4 | 0 |
| B3 | 20 | 2 | −1 |
| B4 | 20 | −2 | 1 |
| B5 | 20 | −4 | −3 |
| B6 | 20 | −6 | −4 |

1. Przepisz tabelę, dopisz X i Y. Pod każdym wierszem zapisz kontrolę: czy różnica Y − X jest równa E2 − E1?
2. Zaznacz trzy największe X, oblicz średnią X i Y tej grupy oraz odległość każdej średniej od 20. Następnie osobno znajdź trzy najmniejsze X, wykonaj analogiczne obliczenia.
3. Znajdź w grupie wysokiej jedną kartę, której Y jest bardziej oddalone od 20 niż X. Wytłumacz, dlaczego ta karta nie obala obliczonego zbliżenia całej grupy, ale obala zdanie o koniecznym ruchu każdej karty.
4. Redaguj komunikat na dwie linie. Pierwsza podaje zbiór, liczby i kierunek różnicy. Druga podaje kontrprzykład oraz fakt, że żadna baza nie została zmieniona.

Przydatna kontrola: nie porównuj średniej odległości poszczególnych wartości z odległością średniej. Pierwsza wielkość wymaga policzenia odległości każdej wartości przed uśrednieniem. Druga wymaga uśrednienia podpisanych wartości przed policzeniem odległości. W grupie znajdującej się po obu stronach M mogą znacznie się różnić.

## ✍️ Stacja 2. Ta sama tabela, odwrócona reguła wyboru

W katalogu C punktem odniesienia jest 10. Dwa kolumnowe zapisy przedstawiają abstrakcyjne liczby, bez informacji o ich rozkładzie w innych katalogach.

| ID | X | Y |
|---|---:|---:|
| C1 | 16 | 9 |
| C2 | 14 | 12 |
| C3 | 11 | 16 |
| C4 | 9 | 4 |
| C5 | 6 | 8 |
| C6 | 4 | 11 |

Utwórz dwa arkusze. W arkuszu X wybierz dwa największe X i dołącz odpowiadające Y. W arkuszu Y wybierz dwa największe Y i dołącz wcześniejsze X. Dla każdej grupy zapisz oba identyfikatory oraz obie średnie. Porównaj je z M. Nie sortuj osobno kolumn podczas przepisywania par; to zniszczyłoby związek między identyfikatorami. Na marginesie zaproponuj zdanie poprawiające napis: „wynik wcześniejszy zawsze przewiduje późniejszy w tym samym porządku”. Wskaż C3, który zmienia miejsce w uszeregowaniu. Zaznacz także przecięcie dwóch grup. Ustal, czy odwrotny kierunek wyboru może doprowadzić do prawdziwego opisu innej grupy, mimo że wszystkie dane są identyczne.

Karta odbioru stacji ma mieć cztery pola: kolumna wyboru, wybrane ID, średnie, granica wnioskowania. Jeżeli odbiorca dysponuje tylko średnimi bez ID, wyjaśnij, jakiego związku nie może odtworzyć. To nie jest zadanie rekonstrukcji brakujących liczb: wszystkie liczby są dostępne, trudnością jest określenie właściwego warunku.

## ✍️ Stacja 3. Zależność trwała i zmienna

Dwa fikcyjne katalogi D oraz E mają identyczne pierwsze wartości, lecz inne zasady drugiej kolumny. Oba mają M równe 10.

| ID | X | Y w D | Y w E |
|---|---:|---:|---:|
| D/E1 | 16 | 14 | 16 |
| D/E2 | 14 | 12 | 14 |
| D/E3 | 12 | 10 | 12 |
| D/E4 | 8 | 10 | 8 |
| D/E5 | 6 | 8 | 6 |
| D/E6 | 4 | 6 | 4 |

W każdym katalogu wybierz trzy największe X. Policz odległość średniego X od M, następnie średniego Y w D oraz E. Sporządź osobną odpowiedź dla trzech najmniejszych X. Co zmienia się między katalogami, a co pozostało niezmienne? W E obie kolumny są idealnie identyczne. Zapisz kontrprzykład do zdania „każda grupa wybrana ze skraju musi w następnym zapisie przesunąć się do środka”.

Następnie wyobraź sobie katalog F, w którym wszystkie drugie wartości mają postać Y = X + 2. Nie trzeba rysować dodatkowych elementów: dopisz sześć liczb. Oblicz odległości grupy wysokiej i niskiej od M. Czy sam fakt, że jedna grupa zbliżyła się do M, uzasadnia wniosek o regresji jako jedynym mechanizmie? Zwróć uwagę, że inna grupa oddaliła się, a pełna średnia Y nie wynosi już 10. W opisie odróżnij przesunięcie całego zbioru od zachowania grupy warunkowej.

## ✍️ Stacja 4. Enumeracja zamkniętego modelu

Nie losujemy kart w rzeczywistości. Autor przygotował wszystkie możliwości połączenia dwóch dodatków. B wynosi 10, E1 i E2 mogą przyjmować −2 albo 2. Każda z czterech par ma w instrukcji tę samą wagę. Zapisujemy pełny katalog, bez próby na osobach i bez wnioskowania o świecie.

| Para | E1 | E2 |
|---|---:|---:|
| P1 | 2 | 2 |
| P2 | 2 | −2 |
| P3 | −2 | 2 |
| P4 | −2 | −2 |

Oblicz cztery X i Y oraz M dla całej tabeli. Dla warunku X = 12 znajdź dwie pary i średnią Y. Dla warunku X = 8 zrób to samo. Ustal, która para w grupie wysokiej pozostaje przy 12, a która przekracza środek. Następnie zmień tylko instrukcję wag: P1 i P4 mają teraz po trzy żetony, P2 i P3 po jednym. Oblicz ważone średnie Y po wyborze wysokiego i niskiego X. Czy cały zbiór nadal zachowuje M? Oblicz zmianę stopnia zbliżenia średnich warunkowych. W tym kroku zmienia się formalna struktura katalogu: druga liczba częściej podtrzymuje znak pierwszej. Nie oznacza to pomiaru zależności w rzeczywistych danych.

Ostatnie pole w arkuszu zawiera słowa „założenie równej wagi” albo „założenie wagi trzech i jednego”. Wskaż, dlaczego obie odpowiedzi są prawdziwe w różnych przygotowanych modelach. To przeciętna warunkowa, nie przepowiednia dla pojedynczej pary.

## ✍️ Stacja 5. Raport bez nadinterpretacji

Wystawa fikcyjnych wzorów prezentuje tabelę G. W żadnym wierszu nie zapisano operacji na wzorze. Wysokie wartości X są wybrane m.in. dla projektu zielonego nagłówka; kolor nagłówka jest wyłącznie etykietą opisu.

| ID | X | Y | nagłówek |
|---|---:|---:|---|
| G1 | 18 | 12 | zielony |
| G2 | 16 | 14 | zielony |
| G3 | 12 | 13 | biały |
| G4 | 8 | 7 | biały |
| G5 | 4 | 6 | biały |
| G6 | 2 | 8 | biały |

M = 10. Ustal pełne średnie, średnie grupy zielonej, średnie dwóch najmniejszych X. Autor wystawki napisał: „zielony nagłówek przywrócił równowagę”. Popraw to zdanie, podając liczbę kart, regułę, średnie oraz brak podstaw do przyczynowego przypisania różnicy kolorowi. Zaznacz, że niskie X mają tu wyłącznie biały nagłówek i także przesuwają się ku środkowi. Nie proponuj doświadczenia z rzeczywistymi obiektami. Dla kontrprzykładu narysuj zamknięty katalog H z tymi samymi X, Y i zmienioną wyłącznie etykietą nagłówka: obie karty wysokie otrzymują nazwę białą. Porównaj wyniki liczbowe i treść opisu.

Na zakończenie sporządź dwa akapity. Pierwszy będzie audytowalnym sprawozdaniem z tabeli, a drugi opisem, czego tabela nie pozwala wnioskować. Dołącz krótką notę o tym, że grupa wybrana na podstawie kolumny początkowej może mieć późniejszą średnią bliższą wspólnemu punktowi odniesienia w modelach, w których drugi składnik nie jest doskonałą kopią pierwszego. Nie używaj określenia „poprawa” dla liczby bliższej 10, ponieważ model nie określa kryterium wartościowania.

## 🖥️ Praktyka interaktywna i źródła

[Otwórz pakiet H5P](../h5p/36_1_praktyka_regresja_wybor_pary.h5p): cztery pola aktywne, cztery fazy suwaka, własna animacja jednorazowa z czterema klatkami oraz trzy pytania z feedbackiem. Pełna alternatywa tekstowa znajduje się w pakiecie oraz w niniejszym materiale. Pakiet ma zgodność statyczną z lokalnym wzorcem, jego działania w konkretnej instalacji Moodle nie testowano. [Klucz i samoocena](36_1_praktyka_regresja_wybor_pary_klucz.md), [12 pytań samosprawdzenia, GIFT](36_1_praktyka_regresja_wybor_pary.gift) z odpowiedziami i uzasadnieniami. GIFT sprawdzony statycznie, bez importu.

- Bland J. M., Altman D. G., [Some examples of regression towards the mean](https://www.bmj.com/content/309/6957/780), BMJ 1994, 309:780. Źródło pojęcia i znaczenia selekcji grup; nie przenosimy przykładów klinicznych.
- J. M. Bland, University of York, [Regression towards the mean](https://www-users.york.ac.uk/~mb55/talks/regmean.htm), wykład archiwalny, EN. Materiał metodologiczny, nie instrukcja postępowania.
- University of Helsinki, [Lecture 9: Statistical thinking](https://www.mv.helsinki.fi/home/mjxpirin/medstat_course/material/Topic9_lecture.pdf), EN, sprawdzony opis różnicy między tendencją statystyczną i błędem hazardzisty.

Materiały publiczne dodatkowe, sprawdzone metadane 27.12.2026, bez odtwarzania i bez kopiowania nagrań. Licencje poszczególnych filmów oraz warunki dalszego wykorzystania niepotwierdzone; podajemy tylko odsyłacze, nie pobieramy ani nie osadzamy plików. Napisy i dostępność regionalna mogą się różnić.

- [Regression to the Mean](https://www.youtube.com/watch?v=TBGGr4GtzKA), materiał z kursu Science and statistics for journalists zorganizowanego z NCTJ 13.11.2014 w Londynie, EN, publikacja około 2015, autor indywidualny niepotwierdzony.
- [Regresión a la media](https://www.youtube.com/watch?v=V0Xp1kjluaQ), José Antonio González według opisu, ES, około 2021, kraj niepotwierdzony. Zwróć uwagę wyłącznie na pojęcie źródeł zmienności.
- [How We're Fooled By Statistics](https://www.youtube.com/watch?v=1tSqSMOyNFE), Veritasium / Derek Muller, EN, około 2013, popularnonaukowe omówienie pułapki interpretacyjnej; przykłady nie są wzorcami do powtarzania. Weryfikuj twierdzenia w źródłach statystycznych.

Nie wykorzystano zewnętrznych grafik, audio ani filmów. Autorskie tabele, schemat i zasoby wizualne służą wyłącznie temu ćwiczeniu. Materiał wymaga recenzji dydaktycznej przed szerszym zastosowaniem.
