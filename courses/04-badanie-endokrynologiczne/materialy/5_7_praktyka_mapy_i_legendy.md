# 5.7 – Wartość, paleta i legenda: praktyka czytania map barwnych

🎯 Samodzielne ćwiczenie formujące, bez oceniania. Uzupełnienie modułu obrazowania zespolonego na poziomie ogólnej reprezentacji danych. Nie jest nauką interpretacji obrazów medycznych, doboru okien, ustawień aparatury, diagnostyki, pomiaru, oceny informacji zdrowotnej ani podejmowania decyzji klinicznych. Wszystkie przykłady to wymyślone karty z punktacją fikcyjnych katalogów, bez jednostek fizycznych oraz realnych danych. Nie używamy obrazów osób, medycznych plików, technik badania ani klinicznych progów.

## Cel i krótka teoria

W prezentacji obrazu występują co najmniej trzy warstwy: wartości danych, reguła kojarzenia wartości z oznaczeniem na mapie oraz opis tej reguły w legendzie. W pracy z fikcyjną siatką warto rozdzielić jeszcze czwartą warstwę: tekst alternatywny, z którego można uzyskać równoważną informację bez postrzegania poszczególnych kolorów. Te cztery warstwy oznaczymy D, K, L i T. Zmiana w K może zmieniać wygląd mapy mimo identycznej D. Brak L utrudnia odzyskanie nawet niektórych prostych relacji między symbolami i wartościami. Tekst T może zawierać pełne dane, tylko część danych albo opis wyglądu.

W artykule Crameri, Shephard i Heron z 2020 r. [The misuse of colour in science communication](https://doi.org/10.1038/s41467-020-19160-7) autorzy omawiają m.in. różnice między paletami mającymi jednolity porządek percepcyjny a mapami, które wprowadzają sztuczne granice i utrudniają porównania. Różnice barw nie są automatycznie różnicami zmierzonej wielkości. W [W3C WCAG 2.2, kryterium użycia koloru 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color) uwzględniono potrzebę przekazywania informacji w sposób, który nie polega wyłącznie na kolorze. W kursowej mapie dlatego używamy podpisów liczbowych albo jednoznacznych symboli i tekstowej alternatywy.

W modelu papierowym mamy tylko kategorie L, M, H (umowne poziomy punktów), przez co nie udajemy pełnej ciągłej mapy kolorów. Uporządkowanie symboli powinno być jawne: czy L oznacza niższą wartość od M, czy są to trzy niezależne nazwy działów katalogu? Można używać tych samych liter w obu przypadkach, lecz porządek jest własnością kodowania, nie wyglądu znaków.

| Warstwa | Pytanie do zadania | Przykład |
|---|---|---|
| D – dane | Co zapisano w komórce katalogu? | 3 punkty |
| K – kodowanie | Który symbol przypisano wartości? | M |
| L – legenda | Co znaczy symbol? | M to 2 lub 3 punkty |
| T – tekst | Czy czytelnik otrzymuje wartość lub jedynie kategorię? | „M; wartość dokładna niepodana” |

Nie nauczamy jakiejkolwiek palety dla rzeczywistego obrazowania. Symbol barwny nie jest podstawą oceny osoby, wyniku zdrowotnego czy decyzji. Przydatna umiejętność dydaktyczna to krytyczne odróżnienie danych od ich prezentacji, a nie samodzielna interpretacja badań.

## Rozwiązany przykład: dwie legendy, ta sama mapa danych

Na fikcyjnej karcie zapisano wartości w kolejności A1, A2, A3, A4: 0, 1, 2, 3. Reguła K1 przypisuje 0 i 1 symbolowi J, a 2 i 3 symbolowi C. Reguła K2 przypisuje 0 symbolowi J, 1 i 2 symbolowi S, 3 symbolowi C. Są to umowne nazwy kafelków, nie wartości kliniczne. 

| Karta | Dane D | K1 | K2 |
|---|---:|---|---|
| A1 | 0 | J | J |
| A2 | 1 | J | S |
| A3 | 2 | C | S |
| A4 | 3 | C | C |

Porównując mapy, zauważamy zmianę znaków w A2 i A3, choć wszystkie dane pozostały identyczne. Gdy znamy tylko K1 i jej wynik, z symbolu J można odczytać przynależność do pary 0/1, ale nie wartość dokładną. Jeżeli podano oba kodowania tej samej komórki, ich opisy można zestawić: K1 J i K2 S wskazują wspólną wartość 1, K1 C i K2 S wspólną 2. Warunek jest ważny: oba symbole muszą opisywać tę samą komórkę i tę samą wersję danych. Dwie mapy z różnych chwil nie dają takiej gwarancji.

Warto zauważyć różnicę między odzyskaniem danych a ich oszacowaniem. Nie trzeba przypisywać poziomowi S średniej 1,5; w modelu komórka miała jedną z dwóch całkowitych wartości. Podanie liczby 1,5 byłoby dodatkową konstrukcją, nie odzyskaniem odczytu. Jeżeli tekst T zawiera dokładne wartości, utrata informacji w K nie oznacza, że cały dokument utracił te dane. To osobne cechy konkretnej warstwy dokumentu.

[Autorska infografika SVG](5_7_praktyka_mapy_i_legendy.svg) przedstawia dwa kodowania tych samych czterech wartości. Podpisy J, S, C niosą tę samą informację co barwy; w SVG zapisano także oryginalną wartość D.

```mermaid
flowchart LR
 D["D: wartości"] --> K["K: kodowanie"]
 K --> L["L: znaczenie symboli"]
 D --> T["T: dokładny tekst"]
 L --> O["Odczyt symbolu z legendą"]
 T --> O
```

Alternatywa tekstowa: dane są przedstawiane według reguły kodowania, legenda pozwala odczytać symbole, a tekst może zachować dokładne wartości. Zmiana mapy nie musi być zmianą danych.

## 📝 Sześć stacji papierowych

Przygotuj kartkę i tabelę czterech pól D/K/L/T. Żadne zadanie nie wymaga koloru; wystarczy zapis liter. Rozwiązanie każdego zadania ma zawierać nie tylko wynik, ale również warunek, bez którego interpretacja straciłaby podstawę. Nie próbuj przenosić liczbowych granic z tego modelu na medycynę.

### A. Znajdź zmianę prezentacji

Na czterech kartach B1–B4 podano D kolejno 1, 3, 0, 2. Wersja K1 i K2 jest taka sama jak w przykładzie. Zapisz ciągi symboli obu map. Podkreśl komórki, w których zmienił się symbol. Następnie dla każdej komórki zapisz różnicę wartości D między wersjami, zakładając że wejście D pozostało takie samo. Czy różnice na mapie i różnice danych są tym samym? 

Dołóż teraz wersję D2: 1, 3, 1, 2, z niezmienną regułą K1. Oznacz, która wartość zmieniła się naprawdę i czy symbol również się zmienił. Krótki raport ma zawierać obydwa zjawiska: zmiana kodowania może wywołać zmianę symbolu bez zmiany D, a zmiana D może nie wywołać zmiany symbolu. Nie przedstawiaj jednego zjawiska jako dowodu wystąpienia drugiego.

### B. Kodowanie a znaczenie kategorii

Fikcyjna karta C zawiera cztery nazwy działów: Niebieski, Zielony, Czerwony, Zielony. Nie są to nasilenia, poziomy, kolejność ani punkty. Inny dokument używa nazw Niebieski, Zielony i Czerwony dla trzech uporządkowanych poziomów punktacji. W pierwszej legendzie N/Z/C są trzema nominalnymi etykietami. W drugiej legendzie N oznacza poziom L, Z poziom M, a C poziom H. 

Wyjaśnij dlaczego ciąg C,Z,N nie jest w pierwszej legendzie szeregiem od największej do najmniejszej wartości. W drugiej legendzie możesz porównać porządek, ale czy wiesz, o ile H przewyższa M? Jeśli nie podano odstępów liczbowych, nie można tego obliczyć. Sporządź osobny opis każdej legendy: jedna wymienia kategorie, druga porządek. Zapisz bezpieczny nagłówek dla tablicy, by odbiorca nie utożsamiał nazw barw z wartościowaniem tych kategorii.

### C. Dwie mapy i pomylone położenie

Dane na prostokątnej kartce uporządkowano w dwóch rzędach. Tabela D ma wartości:

| | lewa | prawa |
|---|---:|---:|
| górny rząd | 0 | 1 |
| dolny rząd | 2 | 3 |

Zapisz symbole K1 i K2 w odpowiadających komórkach. Następnie wyobraź sobie, że kopię K2 odczytano z zamianą lewej i prawej kolumny. Połącz symbole według ich pozornych współrzędnych i wyznacz dopuszczalne wartości. Czy dostaniesz sprzeczność? Jeśli wartości okażą się dopuszczalne w każdym polu, czy oznacza to, że połączenie było właściwe? Porównaj uzyskany układ z D.

Opis ten ma pokazać, że kontrola samej zgodności symboli nie sprawdza poprawności odniesienia komórek. Nie wyciągaj wniosków o rejestracji obrazów medycznych. W modelu pracujemy na papierze, mamy zdefiniowaną zamianę kolumn i znamy oryginalny układ katalogu. Zaznacz, że do poprawnego zestawienia symboli trzeba znać zarówno legendę, jak i przyporządkowanie tych samych komórek.

### D. Legenda w dwóch wersjach

Dokument E1 zawiera mapę J,S,S,C i legendę K2. Dokument E2 zawiera identyczną mapę, lecz inną legendę K3, w której J oznacza 3, S oznacza 1 lub 2, C oznacza 0. Zapisz dopuszczalne wartości w czterech polach dla E1 i E2. Następnie opisz, czy identyczność map dowodzi identyczności wartości. Sprawdź również, czy E1 i E2 mogą reprezentować tę samą pełną tablicę danych; jeżeli jedno pole to wyklucza, wskaż je.

Narysuj swój model dokumentu w dwóch wersjach: pola nazwy reguły, wersji danych, identyfikatora komórki i symbolu. W trzeciej wersji nie podano nazwy reguły, choć symbole są identyczne. Wyjaśnij dlaczego nie wolno dopisać jej w drodze domyślnej interpretacji. Zadanie nie polega na naprawie oprogramowania ani danych rzeczywistych, tylko na krytycznym czytaniu fikcyjnych kart.

### E. Dostępność oraz odwracalność opisu

Legenda K1 działa dla fikcyjnych kart D, ale tekst T1 zawiera wyłącznie sformułowanie „dwa jasne i dwa ciemne pola”. Tekst T2 brzmi „J,J,C,C; J odpowiada 0 lub 1, C odpowiada 2 lub 3”. Tekst T3 brzmi „0,1,2,3 w kolejności A1,A2,A3,A4”. Porównaj trzy teksty względem trzech pytań: czy znamy położenia symboli, czy znamy ich znaczenia i czy odzyskujemy dokładne wartości.

Ustal, która wersja może być równoważnym tekstem dla mapy kategorii, a która zawiera dokładniejsze dane niż mapa. Następnie zaproponuj tekst T4, który łączy opis mapy z legendą i jawnie zaznacza brak dostępu do danych liczbowych. Nie przypisuj mapie informacji, których nie było w źródle. Gdy odbiorca nie może odróżnić barw, nie oznacza to, że należy mu przypisać brak kompetencji; odpowiedzialność za dostępność dotyczy także konstrukcji materiału.

### F. Notatka końcowa i kontrola ograniczeń

Fikcyjny autor raportu wypowiada cztery zdania: „Jaśniejsza mapa dowodzi większej wartości danych”, „Identyczne barwy oznaczają identyczne liczby”, „Dwa razy większy zakres wyglądu oznacza dwa razy większą różnicę danych”, „Brak legendy można odtworzyć z intuicji”. Oceń każde zdanie według rozpatrywanego modelu i zmień na warunkowy opis. Wskaż, kiedy nie da się ustalić dokładnej wartości, lecz można ustalić kategorię albo porządek. Nie konstruuj żadnych progów zdrowotnych.

Następnie przygotuj trzy zdania do fikcyjnej recenzji materiału: co sprawdziłeś w dwóch mapach, czego nie ustaliłeś oraz jakiej informacji potrzebujesz do dalszego porównania. Użyj pól D/K/L/T. Zastosuj ten sposób do danych z przykładu A1–A4, a nie do prawdziwego obrazu. Porównaj odpowiedzi z [kluczem](5_7_praktyka_mapy_i_legendy_klucz.md) i [odrębnymi pytaniami samosprawdzenia](5_7_praktyka_mapy_i_legendy_samosprawdzenie.gift).

## 🎞️ Interaktywna mapa

[H5P: mapa wartości, kodowania i legend](../h5p/5_7_praktyka_mapy_i_legendy.h5p) – cztery hotspoty, cztery nieruchome fazy, krótki niepowtarzany GIF i dwa pytania z feedbackiem. Alternatywa tekstowa: D=0,1,2,3; K1=J,J,C,C; K2=J,S,S,C; legenda ustala znaczenie, tekst zachowuje informację bez koloru. Nie potwierdzono renderu ani importu Moodle. 

## 🌐 Źródła i materiały ilustracyjne

- Crameri F., Shephard G.E., Heron P.J. (2020), [The misuse of colour in science communication](https://www.nature.com/articles/s41467-020-19160-7), EN/międzynarodowe, artykuł i dodatkowy film dostępny przy publikacji.
- W3C WAI, [Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color), EN, międzynarodowy standard dostępności.
- Fabio Crameri, [The invisible power of colour in science](https://www.youtube.com/watch?v=tJ6aEIB61hY), TEDxUNINA Federico II, około 2025, EN, opis wystąpienia.
- Accessible Science Graphics Collection, [Colour map demonstration](https://s-ink.org/scientific-colour-map-demonstration), ok. 2024, EN, ilustracyjna demonstracja.
- Accessible Science Graphics Collection, [Colour palette and gradient types](https://s-ink.org/colour-palette-and-gradient-types), ok. 2024, EN, materiały graficzne jako odsyłacz.

Sprawdzono publiczne opisy i adresy, nie odtwarzano nagrań. Licencje poszczególnych ilustracji i filmu niepotwierdzone; nie kopiujemy żadnej grafiki, audio ani filmu. Pakiet zawiera wyłącznie autorskie papierowe schematy; nie udało się potwierdzić równie dopasowanych materiałów PL, CZ, SK, RU, ZH. Materiał do recenzji dydaktycznej. 
