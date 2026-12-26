# 9.5. 🧩 Pracownia formująca: kierunek warunku, kontrprzykład i zakres reguły

**Powiązanie programowe:** moduł 9, temat 9.5 „Rozumowanie kliniczne” z course.md. Materiał niezależny, dotyczący wyłącznie logiki wnioskowania na fikcyjnych kartach muzealnych. Nie jest opisem diagnostyki, badania, decyzji medycznej ani algorytmem postępowania. Nie zawiera danych ludzi, objawów, progów, rozpoznawania chorób lub procedur. Nie przenoś reguł gry na opiekę zdrowotną. Ćwiczenie nieoceniane, bez progu zaliczenia.

**Czas:** 155 minut, w tym 115 minut samodzielnej pracy. Przygotuj papier, ołówek i cztery kartoniki. Klucz znajduje się w odrębnym pliku [odpowiedzi i samoocena](9_5_praktyka_kierunek_warunku_klucz.md). Bank [12 pytań samosprawdzenia](9_5_praktyka_kierunek_warunku.gift) stanowi odrębne ćwiczenie, nie część oceniania.

## 🎯 Cel i teoria

Uczestnik odróżnia warunek konieczny od wystarczającego, odczytuje zdanie warunkowe w prawidłowym kierunku, wykazuje błąd za pomocą kontrprzykładu, odróżnia poprawność rozumowania od prawdziwości przesłanek, identyfikuje zakres reguły oraz projektuje krótką notatkę, która wskazuje, co wynika, a czego nie rozstrzygnięto.

Reguła P → Q znaczy w klasycznym rachunku zdań, że nie może jednocześnie zachodzić P i nie zachodzić Q. P jest wystarczające dla Q; Q jest konieczne dla P. Nie wynika stąd, że P jest jedyną drogą do Q. Takie twierdzenie wymaga drugiej reguły Q → P. Jeżeli obie są prawdziwe w tym samym zakresie, można zapisać P ↔ Q. Reguła odwrotna Q → P nie jest automatycznie prawdziwa. Reguła przeciwstawna ¬Q → ¬P jest równoważna pierwszej implikacji w logice klasycznej. Zaprzeczenie P → Q ma postać P i ¬Q: jego wykazanie daje kontrprzykład. To pojęcia dotyczące logicznego modelu zdań, nie reguły biologiczne ani metody oceny pacjenta.

| P | Q | P → Q | Q → P | ¬Q → ¬P |
|---|---|---|---|---|
| tak | tak | prawda | prawda | prawda |
| tak | nie | fałsz | prawda | fałsz |
| nie | tak | prawda | fałsz | prawda |
| nie | nie | prawda | prawda | prawda |

Tabela dotyczy ustalonych wartości logicznych, nie brakujących danych; znak „?” oznacza, że nie znamy wartości, i nie jest trzecią wartością prawdy w tabeli klasycznej. Nie używamy słowa „fałsz” na oznaczenie nieodczytanej etykiety. Przy brakach można rozważyć możliwe uzupełnienia wiersza osobno, bez dowolnego wybrania jednego z nich.

Wnioskowanie od P i P → Q do Q jest poprawne (modus ponens). Od ¬Q i P → Q można przejść do ¬P (modus tollens). Potwierdzenie Q i reguły P → Q nie wystarcza do wyznaczenia P. Podobnie negacja P nie wystarcza do negacji Q. Poprawność tych wzorców można zobaczyć, budując tabelę czterech możliwości. Nawet logicznie poprawny wniosek jest prawdziwy wtedy, gdy prawdziwe są właściwe przesłanki. W zadaniach odróżniamy regułę przyjętą dla danego modelu od obserwacji w skończonym zbiorze kart. Brak kontrprzykładu w czterech obejrzanych kartach nie dowodzi reguły dla wszystkich możliwych kart.

### 🔎 Rozwiązany przykład

W muzeum istnieje fikcyjna umowa: każdy obiekt oznaczony stemplem P ma kopertę Q. Na stole znajdują się cztery kartoniki:

| karta | P | Q |
|---|---|---|
| A | tak | tak |
| B | nie | tak |
| C | nie | nie |
| D | ? | nie |

Karta B nie łamie reguły P → Q. Pokazuje, że Q może wystąpić bez P. Jest więc kontrprzykładem do zdania „każdy obiekt z kopertą ma stempel”. Karta C zgadza się z regułą, choć nie potwierdza jej niezależnie jako prawa ogólnego. Jeżeli przyjmujemy umowę jako obowiązującą, to na karcie D brak koperty wyklucza P; jest to wniosek z modelu, a nie odczyt stempla. Jeśli badamy, czy umowa w rzeczywistości obowiązuje, D ma nieodczytany stempel i pozostaje nierozstrzygnięta. Rozróżnienie jest kluczowe: założenie o regule nie może samo liczyć się jako niezależny dowód jej prawdziwości.

Przykładowa notatka brzmi: „W kartach A–C nie stwierdzono kontrprzykładu do P → Q. Karta B obala odwrotność Q → P. W D pole P pozostaje nieodczytane. Przy przyjęciu reguły jako obowiązującej D miałaby P=nie; bez takiego założenia wymaga rozstrzygnięcia.” Jest to opis logiczny katalogu, nie komunikat kliniczny.

![Cztery warstwy rozumowania: zakres, kierunek, kontrprzykład, notatka](../assets/9_5_praktyka_kierunek_warunku.svg)

Autorska infografika. [Oryginalny animowany diagram](../assets/9_5_praktyka_kierunek_warunku.gif): cztery kolejno podświetlane fazy, alternatywa w tabelach i tekście tej lekcji; nie trzeba uruchamiać GIF.

```mermaid
flowchart TD
 A[Określ zakres i wersję reguły] --> B[Zapisz P oraz Q]
 B --> C[Zachowaj kierunek P do Q]
 C --> D{Czy istnieje karta P i nie Q?}
 D -->|Tak| E[Kontrprzykład w danym zakresie]
 D -->|Nie stwierdzono| F[Sprawdź zakres i braki]
 F --> G[Ogranicz końcowy wniosek]
 E --> G
```

Alternatywa: najpierw ustalamy zakres i wersję umowy, potem rekonstruujemy kierunek, szukamy wiersza P prawdziwe i Q fałszywe, a na końcu zapisujemy ograniczony wniosek; brak kontrprzykładu nie zwalnia ze sprawdzenia brakujących danych.

## 📝 Pracownia 1. Cztery kartoniki i cztery twierdzenia (20 min)

Wymyślony katalog zamknięty K zawiera dokładnie sześć etykiet. P oznacza „narysowana gwiazda”, Q „kolorowa ramka”. Wszystkie odczyty są pełne. Reguła R mówi: „Jeżeli etykieta ma gwiazdę, to ma ramkę”.

| etykieta | gwiazda | ramka |
|---|---|---|
| K1 | tak | tak |
| K2 | nie | tak |
| K3 | nie | nie |
| K4 | tak | tak |
| K5 | nie | tak |
| K6 | nie | nie |

1. Narysuj tabelę czterech formuł: R, jej odwrotność, przeciwstawna i zanegowanie samej przesłanki z zanegowaniem następstwa. Przy każdej zapisz słownie jej sens.
2. Oceń każdą jako zdanie o całym katalogu K. Nie licz sześciu kart w jedną średnią; pojedynczy kontrprzykład wystarczy do odrzucenia zdania ogólnego.
3. Dla każdej fałszywej formuły wskaż właściwy numer karty i wypisz parę wartości. Wytłumacz, dlaczego karta z P=nie i Q=nie nie jest kontrprzykładem do R.
4. Ułóż dwa zdania używające słowa „tylko” i „wystarczy” tak, aby dokładnie zachować kierunek R. Następnie zapisz zdanie, które brzmiałoby podobnie, ale nie jest równoważne.
5. Przygotuj małą fiszkę samokontroli: „Z tego, że wszystkie P są Q, nie wynika, że wszystkie Q są P”. Opisz ją własnym językiem na przykładzie K2 i K5.

Oddaj tabelę oraz objaśnienie maksymalnie sześcioma zdaniami. Nie wprowadzaj medycznego przykładu w miejsce kart. Porównaj dopiero po ukończeniu pracy z kluczem.

## 📝 Pracownia 2. Reguła przyjęta a reguła sprawdzana (25 min)

Archiwum wystawy L posiada deklarację projektową P → Q: P oznacza trójkątną naklejkę, Q obecność kartki z numerem. Czytelność kart jest różna. Wiersze mają być analizowane jako czysto symboliczne informacje.

| karta | P | Q |
|---|---|---|
| L1 | tak | tak |
| L2 | nie | tak |
| L3 | ? | nie |
| L4 | tak | ? |
| L5 | ? | tak |
| L6 | nie | ? |

A. Przyjmij najpierw, że reguła jest prawdziwa z założenia w tym papierowym świecie. Ustal wszystkie wartości brakujące, które można jednoznacznie wywnioskować, i zaznacz je literą W, nie jako bezpośrednio odczytane. Dla każdego pozostałego pytajnika podaj dwie zgodne możliwości.

B. Zmień perspektywę: teraz reguła R jest hipotezą o zbiorze, a nie prawem zadanym do ćwiczenia. Określ, które częściowo odczytane wiersze mogą zawierać kontrprzykład. Wypisz oba potencjalne uzupełnienia L3 i L4 i ich konsekwencje. Ile kontrprzykładów najmniej i najwięcej zawiera cały zbiór, jeżeli pozostałe dane są stałe? Wyjaśnij, dlaczego brakujące pola nie mogą być uzupełniane za pomocą badanej reguły, jeśli celem jest jej niezależna weryfikacja.

C. Wykonaj korektę notatki: „Umowę udowodniono, ponieważ brakujące dane zostały uzupełnione zgodnie z umową”. Zapisz osobno informację o odczytanych danych, hipotezę i wynik warunkowy. Odróżnij odpowiedź na pytanie o możliwy świat od odpowiedzi na pytanie o fakty obserwowane.

D. Dodaj do notatki zdanie, które wskazuje, jakie jedno konkretne papierowe pole należy jeszcze odczytać, by rozstrzygnąć L3. Co można ustalić po potwierdzeniu P na tej karcie? Rozważ oba przypadki, bez dopisywania trzeciego znaczenia pytajnika.

## 📝 Pracownia 3. Łańcuch i równoległa możliwość (25 min)

W katalogu pamiątek M stosowane są trzy przyjęte reguły. P: „na etykiecie znajduje się trójkąt”; Q: „karta jest w kopercie”; R: „karta znajduje się w spisie”. Pierwsza reguła stanowi P → Q, druga Q → R. Dodatkowo część kart może zostać wpisana do spisu z powodu niezależnej umowy S → R.

| karta | P | Q | R | S |
|---|---|---|---|---|
| M1 | tak | ? | ? | nie |
| M2 | ? | ? | nie | nie |
| M3 | nie | nie | tak | tak |
| M4 | ? | tak | ? | ? |
| M5 | ? | nie | tak | ? |

1. Zapisz wynik złożenia pierwszych dwóch reguł. Wykorzystaj dwa kroki, a nie sam rysunek ze strzałkami. Wskaż wartość Q i R na M1.
2. Dla M2 uzasadnij kolejność wnioskowania od R=nie. Co wynika z reguły S → R? Nie wprowadzaj założenia, że S stanowi jedyną dodatkową możliwość.
3. Wyjaśnij na M3, dlaczego R nie implikuje Q ani P. Czy jest to kontrprzykład do złożonej reguły P → R? Podaj konkretną parę wartości dla każdego badanego zdania.
4. Rozwiąż M4 i M5. Wypisz jedynie pola rozstrzygnięte. Następnie dobierz dowolne dwa różne pełne uzupełnienia M5 zgodne z regułami; porównaj je oraz opisz, dlaczego znajomość R nie wyznacza całej historii karty.
5. Narysuj graf skierowany z trzema strzałkami. Pod grafem zachowaj tekstowy odpowiednik, żeby osoba, która nie widzi rysunku, mogła prześledzić każdy krok. Nie dodawaj strzałek wstecz bez osobnej przesłanki.
6. Zapisz trzyzdaniowe podsumowanie, w którym każde zdanie zawiera konkretną przesłankę i wniosek, a nie tylko deklarację „to wynik logiczny”.

## 📝 Pracownia 4. Zakres, wersja, sprzeczność (25 min)

Dwa katalogi tej samej fikcyjnej wystawy opisują różne edycje umowy. W V1 stempel P wymaga koperty Q. W V2 koperta Q wymaga stempla P. Archiwum posiada sześć odczytanych kart:

| karta | wersja | P | Q |
|---|---|---|---|
| A1 | V1 | tak | tak |
| A2 | V1 | nie | tak |
| A3 | V1 | tak | nie |
| B1 | V2 | tak | nie |
| B2 | V2 | nie | tak |
| B3 | V2 | tak | tak |

A. Zidentyfikuj kontrprzykłady oddzielnie: który łamie V1, który V2, które karty zgodne z własną wersją mogłyby łamać drugą wersję. Porównaj A2 i B1. Nie oceniaj starszej karty na podstawie nowszej umowy bez zmiany pytania.

B. Wyobraź sobie, że kartę A3 poprawiono na kopię A3b z Q=tak. Nie wiadomo, czy to poprawiony odczyt, czy zmieniona karta; A3b nie posiada informacji o wersji. Narysuj dwie możliwe historie dokumentu. W pierwszej poprawiono zapis, w drugiej zmienił się obiekt. Jakie dodatkowe metadane pozwalają odróżnić te historie? Nie wybieraj historii bez przesłanki.

C. Oceń komunikat „Po poprawce mamy wszystkie karty zgodne z regułami”. Wskaż problem z B2 i nieustaloną historią A3b. Zapisz uczciwszą wersję w prostym języku, rozdzielając rejestr zapisów od zbioru samych obiektów.

D. Zaproponuj arkusz audytu kolumny „wersja reguły, identyfikator karty, wartości P/Q, odczyt lub wniosek, sprzeczność, ograniczenie”. Wypełnij cztery wiersze dla A2,A3,B1,B2. Pokaż, jak zmienia się wynik, kiedy ktoś połączy reguły V1 i V2 w równoważność. Wyjaśnij, że uzyskanie P ↔ Q wymaga jednoczesnego obowiązywania obu reguł dla tych samych kart i wersji.

## 📝 Pracownia 5. Komunikat bez nadinterpretacji (20 min)

W publikacji szkolnego muzeum zapisano: „Gdy eksponat jest podpisany symbolem K, katalog ma jego opis D”. Organizatorzy chcą z tego wyprowadzić cztery twierdzenia:
- „Każdy opis D oznacza podpis K”.
- „Brak D oznacza brak K”.
- „Jeśli nie ma K, nie może istnieć D”.
- „Każdy podpis K jest wystarczający do stwierdzenia D pod założeniem reguły”.

Wydruk próbny zawiera obiekt O1 z K i D, O2 bez K z D, O3 bez K i bez D, O4 z nieodczytanym K i bez D. Wybierz poprawne twierdzenia pod założeniem reguły i odrębnie wskaż zakres obserwacji. Zapisz jeden kontrprzykład dla obu błędnych twierdzeń. Następnie sformułuj krótką odpowiedź dla osoby, która nie zna symboli logicznych: najpierw nienaruszona informacja, potem wniosek warunkowy, następnie brakująca informacja, na końcu zakres. Przeczytaj partnerowi lub samodzielnie sprawdź, czy odpowiedź nie zamienia „jeżeli” na „tylko wtedy i tylko wtedy”.

Zaproponuj kolejny przykład z własnymi wymyślonymi oznaczeniami kart. Musi mieć dwie reguły różniące się kierunkiem i dokładnie cztery możliwe konfiguracje dwóch pól. Ułóż kartę, która obala tylko regułę odwrotną. W notatce nazwij wymyśloną wersję i nie odwołuj się do rzeczywistej praktyki medycznej.

## 📚 Źródła i materiały multimedialne

- OpenStax, *Introduction to Philosophy*, 5.2 [Logical Statements](https://openstax.org/books/introduction-philosophy/pages/5-2-logical-statements), EN, publikacja katalogowa ok. 2022; definicje konieczności i wystarczalności, tekst OER; nie reprodukuj ilustracji bez weryfikacji osobnych praw.
- OpenStax, *Contemporary Mathematics*, [2.7 Logical Arguments](https://openstax.org/books/contemporary-mathematics/pages/2-7-logical-arguments), EN, ok. 2023; formalna poprawność wnioskowań. Zastosowanie do kart jest autorskie.
- Wi-Phi/Khan Academy [Język: Zdania warunkowe, część 1](https://pl.khanacademy.org/partner-content/wi-phi/wiphi-metaphysics-epistemology/wiphi-language/v/conditionals-pt1), EN z PL napisami, data nieustalona, film; porównaj zakres materialnej implikacji.
- Seungrak Choi, Hallym University, [It's Logical 3.2](https://www.youtube.com/watch?v=HBELkKt8QE4), Korea, tytuł/metadane EN/KR, język mówiony niepotwierdzony, ok. 2022; warunki konieczne i wystarczające.
- Elaine Rich i Alan Cline, FREGE: A Logic Course, [Necessary and Sufficient Conditions](https://www.youtube.com/watch?v=QtMFyTV8jfg), USA, EN według tytułu/opisu, ok. 2015; relacja z kontrapozycją.
- Khan Academy India NCERT, [Propositions and their Converses](https://www.khanacademy.org/math/ncert-math-class-9-new/x56891bfac37feca0%3Apropositions-and-their-converses/x56891bfac37feca0%3Aproposition-and-converse/v/propositions-and-their-converses), EN według metadanych, data nieustalona; zestawianie różnych kierunków zdań.

Metadane i opisy powyższych źródeł sprawdzono 26.12.2026. Nie odtworzono filmów; dostęp może zależeć od regionu. Licencje filmów niepotwierdzone, wyłącznie publiczne odsyłacze, bez pobierania lub kopiowania. Nie są to źródła wiedzy klinicznej. Cała grafika i animacja w tym pakiecie jest autorska, bez zapożyczonych zasobów.
