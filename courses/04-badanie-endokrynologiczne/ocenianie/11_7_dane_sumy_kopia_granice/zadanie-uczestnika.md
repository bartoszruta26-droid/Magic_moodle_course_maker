# 11.7 | 📬 Zadanie oceniane: kontrola zgodności papierowego przekazu

Pakiet dydaktyczny dla tematu 11.7 „Telemedycyna w endokrynologii”, dotyczący wyłącznie matematycznego rozumowania o zgodności zapisu przed i po przekazaniu informacji. W pracowni wykorzystujemy zmyślone karty z oznaczeniami katalogu wystawy. Nie są to rekordy pacjentów, dokumentacja medyczna, identyfikatory rzeczywistych osób, wyniki pomiarów, instrukcje obsługi systemów ani procedury świadczenia telemedycyny. Nie używamy rzeczywistych danych, programów lub urządzeń. Mechanizmy są uproszczonymi regułami gry, nie standardem bezpieczeństwa lub techniczną specyfikacją wdrożenia. Nie należy używać ich do ochrony rzeczywistych danych.

**Czas:** 145 minut, w tym 105 minut praktyki. Maksymalnie 12 punktów według odrębnej rubryki prowadzącego; nie wyznaczamy progu zdania egzaminu zawodowego. Pracuj indywidualnie, na kartce, bez klucza. Możesz korzystać z tabel i własnych rysunków, a odpowiedzi przedstawić w całości tekstowo. Zapisuj obok obliczeń znaczenie wyniku i jego ograniczenia.

## 🎯 Efekty kształcenia

Uczestnik odróżnia zgodność syntaktyczną krótkiego przekazu od jego prawdziwości i aktualności. Potrafi wyliczyć dwa proste wskaźniki kontrolne dla fikcyjnych danych, rozpoznać, które rodzaje niezgodności wykrywają, a których nie. Umie skonstruować przykłady różnych rekordów prowadzących do tego samego wyniku kontrolnego. Rozumie, kiedy wartości mogą być odtworzone warunkowo i dlaczego samo dostrzeżenie rozbieżności nie wystarcza do przypisania przyczyny. Potrafi rozpoznać brak niezależności źródła kontrolnego oraz zachować tożsamość wersji. Na końcu przygotuje przejrzysty raport z faktycznego zakresu zgodności w papierowym modelu.

## 📘 1. Dane, kontrola danych i ich znaczenie

Organizator fikcyjnej wystawy przekazuje kartę z trzema liczbami a,b,c. Każda liczba oznacza liczbę kolorowych papierowych zakładek w jednym z trzech pudełek, a nazwy pudełek muszą pozostać przypisane do właściwego miejsca. Wartości są wyłącznie liczbami całkowitymi od 0 do 9 w ramach tej gry. Dwa dodatkowe pola S i W są obliczane przez autora kartki. S to suma trzech liczb, W to suma liczb ważonych pozycją: a+2b+3c. Nie są to rzeczywiste kody identyfikacyjne ani procedura ochrony danych. Są to obliczenia bez reszty z dzielenia, więc S i W mogą być większe niż dziewięć.

Podczas kopiowania kartki odbiorca może porównać ponownie wyliczone S i W ze starymi wartościami, przekazanymi wraz z danymi. Gdy coś się nie zgadza, wiemy, że przynajmniej jedno założenie o zgodności zostało naruszone. Może to być błąd w danych, w polu kontrolnym, w definicji, w przypisaniu wersji albo w samym przeliczeniu. Sama niezgodność nie wskazuje bez dodatkowych informacji miejsca ani przyczyny błędu. Jeśli obie wartości są zgodne, nadal nie oznacza to automatycznie, że wszystkie dane są identyczne z pierwotnym zapisem. W szczególności nie dowodzą, że autor poprawnie liczył zakładki w pudełku.

Z prostą sumą S mamy do czynienia także wtedy, gdy kolejność pól nie wpływa na wynik. Jeżeli a,b,c zamienią się miejscami, S pozostaje taka sama. Suma W uwzględnia pozycję, więc potrafi rozróżnić pewne permutacje. Jednak dwa różne trójki liczb mogą mieć identyczną sumę i identyczną sumę ważoną. Trzeba odróżnić wykrywanie niezgodności od pełnego odwzorowania danych. Kontrola matematyczna odrzuca te układy, które naruszają konkretne równania; nie potwierdza wszystkich własności, których w tych równaniach nie ma.

Na przykład zmiana jednej liczby o +1, bez zmiany pozostałych i odpowiednich pól kontrolnych, zmieni S o jeden i W o wagę zmienionego miejsca. Zmiana dwóch liczb może mieć skutki przeciwne. Przesunięcie jednej jednostki z pola a do pola b zachowuje S, lecz zmienia W o jeden. Zmiana jednocześnie trzech liczb w odpowiedniej relacji może zachować obie sumy. W ćwiczeniu nie modelujemy celowego fałszowania dokumentów ani rzeczywistych zabezpieczeń. Celem jest logiczna świadomość ograniczeń wskaźnika i odróżnienie jego zgodności od zgodności pełnego rekordu.

## 📘 2. Niezależność, wersja i źródło

Wyobraź sobie dwa odrębne zdarzenia. W pierwszym autor liczy zakładki, zapisuje a,b,c i oblicza S,W. W drugim czytelnik przepisuje liczby, traci pierwotne wartości kontrolne i oblicza nowe S,W z tej samej kopii. Jeżeli kopia ma nieprawidłową liczbę, nowe wartości będą z nią matematycznie zgodne. Taka zgodność potwierdza działanie rachunku na kopii, ale nie świadczy o wierności pierwotnej karcie. Do porównania potrzeba zachowanego punktu odniesienia i jasnego powiązania z właściwą wersją.

Jeżeli między V1 a V2 autor świadomie zmienił liczbę zakładek, poprawny zestaw S,W także może się zmienić. Nie jest to dowód błędu transmisji. Dlatego nie wolno porównywać danych z V2 do wartości kontrolnych V1, chyba że jasno badamy różnicę między wersjami. W fikcyjnym archiwum posługujemy się pełnym kluczem obiekt, wersja i trzy pola, zaś w opisie wyniku rozróżniamy: pola zgodne, częściowo dostępne, niespójne z regułą oraz wymagające wyjaśnienia. Nie nadajemy im statusu wiarygodności całej osoby lub rzeczywistej dokumentacji.

Ważna jest również różnica między wykryciem a odtworzeniem. Jeżeli brakuje dokładnie jednego pola, znamy dwie pozostałe oraz wiemy, że S i W należą do tej samej poprawnej wersji, możemy wyliczyć brakującą wartość i sprawdzić inne równanie. Mimo to wartość wyliczoną oznaczamy jako wyliczoną, nie odczytaną. Jeżeli brakuje większej liczby pól, równania mogą dopuszczać wiele możliwości. Należy wskazać zbiór możliwości, a nie wybierać arbitralnie najwygodniejszą. W ćwiczeniu nie określamy żadnych reguł postępowania dla rzeczywistego przekazu medycznego.

![Cztery warstwy zgodności przekazu: dane, sumy, kopia, granice](../../assets/11_7_dane_sumy_kopia_granice.svg)

*Rysunek 1. Autorski schemat. Alternatywa: źródło a,b,c ma osobne sumy S i W. Kopia może zachowywać lub naruszać te relacje; przy zgodności zachowujemy zakres wniosku, a przy rozbieżności nie przypisujemy automatycznie przyczyny.*

```mermaid
flowchart TD
 A["Papierowe źródło a,b,c"] --> B["Pola kontrolne S i W"]
 A --> C["Kopia a',b',c'"]
 C --> D["Ponowne obliczenia"]
 B --> E{"Ta sama wersja i zgodność?"}
 D --> E
 E --> F["Zgodność określonych relacji"]
 E --> G["Niespójność do opisania"]
```

Alternatywa: osobno przechowujemy dane i pola kontrolne źródła, następnie przeliczamy wartości kopii. Zgodność potwierdza jedynie sprawdzone relacje, a rozbieżność wskazuje konflikt, bez arbitralnego przypisywania przyczyny.

## 📝 3. Rozwiązany przykład

Karta K, V1 zawiera (2,4,6). S wynosi 12. W wynosi 2+8+18=28. Kopia A zawiera (4,2,6). S nadal wynosi 12, W wynosi 4+4+18=26. Zgodność S nie pozwalała wykryć przestawienia pól, ale W ujawnia niezgodność z pierwotnym W. Kopia B zawiera (3,2,7). S wynosi 12 i W wynosi 3+4+21=28. Mimo zgodności obu liczb kopia B nie ma identycznego układu jak źródło. Oba przykłady pokazują różny zakres informacji. Jeśli porównamy bezpośrednio wszystkie pola z pierwotną kartą, różnica jest widoczna. Jeżeli nie mamy dostępu do pierwotnej trójki, znamy jedynie ograniczenia pochodzące z S i W, które nie zawsze dają jednoznaczne odtworzenie.

Kopia C zostaje odczytana jako (2,?,6). Przy założeniu poprawnego S=12 z V1 brakujące b=4. W=28 potwierdza zgodność z drugim równaniem. W raporcie piszemy „b=4 wyliczone warunkowo ze źródłowej sumy i dwóch znanych pól”, a nie „odczytano cztery”. Jeżeli W miałoby wartość 25, to wnioski wymagałyby ponownego sprawdzenia założeń; nie moglibyśmy twierdzić, że wykryliśmy jeden konkretny błąd.

## 🧪 4. Zadanie A. Dwa wskaźniki, różne relacje (20 min)

Oryginał R, V1: a=1,b=3,c=5. Wszystkie kopie mają przypisane pierwotne S i W, ale nie zmieniamy ich podczas obliczeń.

| Kopia | a | b | c |
|---|---:|---:|---:|
| A1 | 1 | 3 | 5 |
| A2 | 3 | 1 | 5 |
| A3 | 1 | 4 | 5 |
| A4 | 2 | 1 | 6 |
| A5 | 1 | 3 | 4 |

1. Oblicz źródłowe S, W. Podaj obie wartości z każdej kopii.
2. Dla każdej kopii zapisz zgodność S, zgodność W oraz pełną zgodność trójki z oryginałem. Nie sklejaj trzech odpowiedzi w jedno zbiorcze „tak”.
3. Wskaż, która kopia wykazuje ograniczenie sumy nieważonej oraz która ujawnia ograniczenie obu wskaźników. Podaj jawne liczby.
4. Redaktor napisał „S i W są zgodne, więc kopia jest identyczna”. Skoryguj zdanie na podstawie tabeli.
5. Przygotuj krótkie wyjaśnienie dla osoby, która widzi tylko oba pola kontrolne, ale nie może przeczytać pierwotnej trójki.

## 🧪 5. Zadanie B. Jedno pole nieczytelne (20 min)

Dostępne są cztery fikcyjne karty. Pytajnik oznacza, że nie odczytano pola. W pierwszych trzech wierszach przyjmujemy na potrzeby zadania, że wartości kontrolne odnoszą się do tej samej poprawnej wersji.

| Karta | a | b | c | S | W |
|---|---:|---:|---:|---:|---:|
| B1 | 2 | ? | 5 | 11 | 25 |
| B2 | ? | 3 | 2 | 9 | 16 |
| B3 | 4 | 1 | ? | 8 | 15 |
| B4 | 1 | ? | 4 | 9 | 25 |

1. Dla B1–B3 wyznacz brakujące pole najpierw z S, potem sprawdź niezależnie zgodność z W.
2. Dla B4 sprawdź, czy obydwa równania dają tę samą wartość b. Zapisz dwa warunkowe wnioski, pokazujące sprzeczność.
3. Nie poprawiaj arbitralnie żadnego pola. Wymień przynajmniej dwa założenia, które powinny być sprawdzone w tym fikcyjnym zapisie.
4. Zaproponuj osobne etykiety dla wartości odczytanej, wyliczonej i nierozstrzygniętej. Wyjaśnij, dlaczego zastępowanie pytajnika liczbą bez oznaczenia źródła ukrywa różnicę między obserwacją a wnioskiem.
5. Wybierz jeden z poprawnych wierszy i przygotuj zapis historii V1/V2, uwzględniając pierwotny pytajnik oraz wyliczoną wartość.

## 🧪 6. Zadanie C. Zbiór możliwości (25 min)

Otrzymujesz kartę bez danych wejściowych, lecz z S=9 oraz W=18. Wartości a,b,c są liczbami całkowitymi od 0 do 9 w ramach gry.

1. Wyprowadź zależność między a i c, odejmując odpowiednio równania sumy i sumy ważonej. Ustal wszystkie trójki zgodne z tymi danymi.
2. Podaj liczbę rozwiązań i pokaż, że są różnymi kartami, a nie różnymi zapisami tej samej karty.
3. W nowej wersji odczytano b=3. Które rozwiązanie pozostaje? Czy odczyt b mógłby być niezgodny z pozostałymi warunkami? Podaj konkretny przykład.
4. Jeżeli dodatkowe źródło mówi jedynie, że a jest większe od dwóch, które trójki pozostają? Porównaj moc tej informacji z dokładnym odczytem b=3.
5. W komentarzu rozdziel ograniczenia wynikające z równań od wartości, które hipotetycznie dopisałby redaktor. Nie podawaj jednego ostatecznego rozwiązania w przypadku, w którym istnieje kilka równoprawnych możliwości.

## 🧪 7. Zadanie D. Wersja i niezależność dowodu (20 min)

| Rekord | Dane | Pola kontrolne | Pochodzenie |
|---|---|---|---|
| D1 | (2,1,3) | S=6,W=13 | źródło V1 |
| D2 | (2,2,3) | S=7,W=15 | źródło V2 |
| D3 | (2,2,3) | S=6,W=13 | kopia z polami kontrolnymi V1 |
| D4 | (3,1,3) | S=7,W=14 | kopia i ponownie obliczone sumy |

1. Oblicz ponownie S,W i sprawdź zgodność każdego wiersza z jego własnym zapisem kontrolnym.
2. Które wiersze mają dane identyczne z V2? Które pola kontrolne pochodzą z innej wersji?
3. D4 powstało z przepisania D2, lecz pola kontrolne obliczono ponownie z kopii. Wyjaśnij, dlaczego zgodność D4 z własnymi sumami nie jest niezależnym dowodem zgodności z D2.
4. Przygotuj dwie odrębne kolumny raportu: wynik testu zgodności rachunkowej oraz potwierdzenie tożsamości wersji i źródła.
5. Napisz, jaka dodatkowa informacja pozwoliłaby rozdzielić błąd kopiowania od świadomej zmiany wersji. Pozostań w fikcyjnym archiwum.

## 🧪 8. Zadanie E. Raport z ograniczeń (20 min)

Organizator fikcyjnej wystawy otrzymał pięć zdań: „S jest zgodne, więc kolejność pól jest poprawna. W jest zgodne, więc na pewno prawdziwa jest cała treść. Dwa równania zawsze jednoznacznie odtwarzają trzy pola. Zgodność wartości kontrolnych wyliczonych z kopii potwierdza wierność źródłu. Brakująca liczba wyliczona z sumy była odczytana w pierwotnym wydaniu”.

Popraw każde zdanie i podaj kontrprzykład z pracowni lub własną konstrukcję. Następnie zaprojektuj krótką kartę raportu, na której oddzielisz identyfikator papierowej karty i wersję, zapis oryginalny, obliczenia, status zgodności oraz ograniczenie. Wskaż, jakie znaczenie mają dwa dodatkowe pola kontrolne i dlaczego nie zastępują odczytu źródłowego dokumentu. Na końcu opisz własną parę trójek o tej samej sumie S i różnym W. Pokaż obliczenia i nazwij założenia. Wszystkie liczby odnoszą się tylko do ilości zakładek w papierowym zadaniu.

## Źródła i materiały uzupełniające

- [CS Unplugged, Error Detection](https://classic.csunplugged.org/activities/error-detection/), University of Canterbury, NZ/EN, przykład ogólnej idei dodatkowej informacji do wykrywania błędów; dostępne tłumaczenia PL/RU/ZH i inne. Nasze zadanie z dwiema sumami jest niezależnym autorskim modelem, nie kopią ćwiczenia.
- [GS1, Glossary](https://ref.gs1.org/glossary/), EN, definicja dodatkowego znaku kontrolnego dotyczącego zgodności formalnej. Nie stosujemy rzeczywistych identyfikatorów ani algorytmów GS1.
- [UC Computer Science Education, Unplugged: Part 11 – Parity / Error detection](https://www.youtube.com/watch?v=gBPZOpT4DPU), NZ/EN, 2008-10-24, wideo o idei sprawdzania zapisu.
- [Darshan University, Error Detection & Correction Technique](https://www.youtube.com/watch?v=GsMermlZU-I), prof. Maulik Trivedi, Indie/EN, 2018-05-22, wykład, ogólne rozróżnienie metod kontrolnych.
- [NPTEL IIT Kharagpur, Parity Generator and Checker](https://www.youtube.com/watch?v=lw21I8VBTrQ), Indie/EN, 2019-05-06, wykład o kontroli parzystości, nie instrukcja do wdrożenia.
- [NPTEL IIT Guwahati, Code Conversion, Parity Bit Generator](https://www.youtube.com/watch?v=-WTESd2NnxM), Chandan Karfa, Aryabartta Sahu, Indie/EN, 2024-02-22, wykład o reprezentacji i kontroli informacji.

Metadane oraz opisy publicznych materiałów sprawdzono 26.12.2026. Nie potwierdzono odtworzenia nagrań ani licencji do ich kopiowania. Nie pobierano filmów, muzyki i grafik. Wykorzystano własną infografikę i papierowe przykłady, nie rzeczywiste algorytmy medyczne lub zabezpieczenia.
