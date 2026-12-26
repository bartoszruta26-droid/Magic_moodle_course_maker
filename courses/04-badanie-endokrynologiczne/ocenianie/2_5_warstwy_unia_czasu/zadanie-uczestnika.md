# 2.5. Ocenianie – budżet czasu: czynność główna, równoległa i pokrycie okna

**Kurs badania endokrynologicznego, moduł 2 – wywiad dotyczący stylu życia.** Pakiet do oceny rozumowania o sposobie zapisu czasu i znaczeniu opisu. Wszystkie karty, liczby minut i czynności są fikcyjną grą papierową polegającą na przypisywaniu znaczników do przedziałów. Nie są opisami zdrowia, rzeczywistych osób, wywiadami medycznymi ani zaleceniami zachowania. Nie będziemy oceniać diety, aktywności, snu, narażenia czy ryzyka choroby. Nie zbieramy danych osobowych. Ustalenie hipotetycznych reguł dokumentacji służy wyłącznie zrozumieniu ograniczeń raportu.

🎯 **Cel:** potrafisz rozdzielić budżet upływającego czasu od sumy czasów czynności, w tym równoczesnych. Rozpoznajesz różnicę między jednym przedziałem z dwiema zakodowanymi czynnościami a dwoma kolejnymi przedziałami. Zachowujesz brak danych i potrafisz określić, czy licznik odnosi się do głównej warstwy, warstwy dodatkowej, obu warstw lub ich wspólnego czasu. Interpretujesz wyłącznie zadanie matematyczne, nie wnioskujesz o narządach, hormonach ani potrzebie badania. Za pięć zadań można otrzymać po cztery punkty. Czas przewidywany 60–80 minut. Bank [GIFT](../../question-bank/2_5.gift) stanowi odrębne sprawdzenie pojęć. Zadanie pisemne jest możliwe do rozwiązania bez programu i bez H5P.

## 1. Cztery niezależne opisy czasu

W statystyce publicznej Harmonised European Time Use Surveys (HETUS) Eurostat wykorzystują dzienniczki budżetu czasu. W przyjętej metodologii występują osobne rubryki czynności głównej i czynności równoległej. GUS w badaniu budżetu czasu ludności 2023 również opisuje zastosowanie dzienniczków z dziesięciominutowymi przedziałami. To przykład metodologii statystycznej; nie jest to kwestionariusz służący do rozpoznawania zaburzeń endokrynologicznych. W niniejszym modelu nie stosujemy oficjalnych kategorii zdrowotnych, nie pobieramy żadnego zbioru danych, tylko rozpatrujemy papierowe czynności: sortowanie A, czytanie etykiet B, liczenie C i czynność D. Wszystkie są abstrakcyjnymi symbolami.

Wprowadź cztery pola: **G** – czynność główna, **R** – równoległa (w tym samym czasie), **U** – unia czasu, **B** – brak danych. Okres 10 minut nie zamienia się w 20 minut chronologicznych tylko dlatego, że na kartce zapisano dwie czynności. Można natomiast mówić o dwudziestu czynnościominutach, jeśli wyraźnie tak zdefiniowano jednostkę. To suma czasów przypisanych kodom, a nie fizyczny upływ czasu. W przyjętym szkolnym modelu na każdą minutę może przypadać najwyżej jedna potwierdzona czynność główna; dodatkowa może być oznaczona osobno. Nie oznacza to, że czynność główna jest ważniejsza dla zdrowia lub dla samej osoby. To umowna kategoria w zapisie.

Symbol „−” oznacza jawny brak czynności dodatkowej w określonym przedziale. Symbol „?” oznacza brak podstaw do ustalenia, czy warstwa R jest wypełniona. Nie zamieniaj ich. Gdy nie znamy warstwy głównej, ale dodatkową zapisano, potwierdzamy obecność dodatkowej w danym oknie, nie pełne pokrycie osi G. W podsumowaniu całego okna można używać czasu, w którym co najmniej jeden interesujący kod występował, ale jeśli kody pokrywają się, liczymy każdy odcinek chronologiczny tylko raz. Osobno można obliczyć czas każdej czynności i czas wspólny. Na osi minut stosujemy przedziały półotwarte, np. [0,10) i [10,20), które stykają się, ale nie nakładają. To konwencja arytmetyczna pracy papierowej, nie instrukcja prowadzenia wywiadu medycznego.

![Autorska mapa G/R/U/B przedstawia warstwę główną i równoległą, unię czasu oraz brak](mapa_czasu.svg)

```mermaid
flowchart TD
 G["🕒 G: czynność główna"] --> U["U: pokrycie osi czasu"]
 R["R: czynność równoległa"] --> U
 B["B: nieustalone pole"] --> P["Ograniczenie wniosku"]
 U --> P
```

Alternatywa: najpierw zapisujemy czynność główną i równoległą jako różne warstwy. Ich wspólny czas liczymy raz w unii chronologicznej. Brak danych zachowujemy oddzielnie i odnotowujemy w podsumowaniu. Nie jest to narzędzie oceny stylu życia konkretnej osoby.

[H5P](mapa_czasu.h5p) pozwala odkryć cztery pola, przejść cztery fazy, obejrzeć jednorazową animację i sprawdzić trzy pytania wraz z objaśnieniami. Alternatywa tekstowa jest w aktywności i poniżej. Nie trzeba korzystać z grafiki lub rozpoznawać koloru, aby wykonać pracę. Nie sprawdzono renderu w Moodle.

## 2. Rozwiązany przykład

Okno 40 minut podzielono na cztery odcinki. W pierwszych 10 minutach G=A, R=−; w następnych 10 G=A, R=B; w kolejnych 10 G=C, R=B; w ostatnich 10 G=D, R=?. Główna warstwa jest kompletna: A 20, C 10, D 10, razem 40 minut. Równoległy kod B jest potwierdzony przez 20 minut. U dla A oraz B to 30 minut, bo A zajmuje 20, B zajmuje 20, a występują razem przez 10, więc 20+20−10=30. Zliczenie 40 minut jako unii A i B byłoby podwójnym liczeniem wspólnego odcinka. Brak ostatniego pola R nie dowodzi, czy w dodatkowych 10 minutach wystąpił B, czy nie. Można więc zapisać „potwierdzone 30 minut unii A/B w całym 40-minutowym oknie; ostatnie R nieustalone”. Ostateczny zakres możliwej unii w modelu wynosi 30–40, jeśli brakująca warstwa może zawierać B. Nie jest to oszacowanie prawdopodobieństwa ani wniosek o zachowaniu człowieka.

## 3. Zadania oceniane

### Zadanie 1. Dwie warstwy, jeden zegar (4 punkty)

Poniżej fikcyjna plansza 60-minutowa.

| Minuty | G | R |
|---|---|---|
| 0–10 | A | − |
| 10–20 | A | B |
| 20–30 | C | A |
| 30–40 | B | − |
| 40–50 | C | B |
| 50–60 | D | ? |

Oblicz całkowity czas potwierdzonej warstwy głównej oraz potwierdzony czas każdego kodu A, B, C, D osobno w G i R. Podaj sumę czynnościominut potwierdzonych w obu warstwach. Oblicz czas występowania A w którejkolwiek warstwie, B w którejkolwiek warstwie, czas ich jednoczesnego wystąpienia oraz unię A/B. Zaznacz, czy liczby odnoszą się do potwierdzonego zapisu, czy pełnej rzeczywistości fikcyjnej planszy. Napisz, dlaczego łączny licznik czynnościominut może przekroczyć 60 i nie oznacza wydłużenia okresu. Nie podstawiaj zera za ostatnie R; wskaż, jak zmieniałaby się unia A/B, gdyby brakujący kod był A albo B.

### Zadanie 2. Dwa podobne zestawienia (4 punkty)

Dwie fikcyjne plansze mają okno 40 minut i te same ogólne czasy A i B. W X A występuje w minutach [0,20), B w [10,30). W Y A występuje w [0,20), B w [20,40). Opisy traktujemy jako pełne dla kodów A i B; inne minuty mogą zawierać inne kody. Narysuj dwie osie czasu na oddzielnych wierszach. Oblicz czas A, B, ich część wspólną, sumę czasów oraz unię w obydwu planszach. Czy oba zestawienia są identyczne, jeśli chodzi o liczbę odrębnych minut występowania co najmniej jednego kodu? Wskaż przedziały, które należą tylko do A oraz tylko do B. Zapisz podpis pod każdym wykresem, który rozróżnia „dwie czynności po 20 minut” od „pokrycia 30 lub 40 minut”. Wyjaśnij, czemu przedziały stykające się na 20 nie mają dodatniego czasu wspólnego. Nie interpretuj wyniku jako oceny aktywności fizycznej.

### Zadanie 3. Nieznana warstwa, znana druga warstwa (4 punkty)

| Minuty | G | R |
|---|---|---|
| 0–10 | A | ? |
| 10–20 | ? | B |
| 20–30 | A | B |
| 30–40 | C | − |
| 40–50 | ? | ? |
| 50–60 | D | − |

Oblicz pokrycie G znaną czynnością, pokrycie R określonym statusem (kod lub potwierdzone „−”), czas potwierdzonej obecności jakiegokolwiek kodu w co najmniej jednej warstwie oraz czas, w którym nie znamy obu warstw. Wypisz identyfikatory odcinków. Dla B ustal potwierdzoną unię w obu warstwach. Następnie przyjmij, że nieznana czynność może być B, lecz nie wolno dopisywać jej bez dowodu: podaj najmniejszą i największą możliwą unię B w całym oknie. Wyjaśnij, dlaczego potwierdzony kod R nie dowodzi kompletności G, a jawne „−” różni się od „?”. Nie stosuj wyliczeń do odzyskiwania brakujących danych ludzi.

### Zadanie 4. Powtórzenie i korekta, bez zmiany osi (4 punkty)

Plansza początkowa V1 opisuje cztery kolejne przedziały po 10 minut: A z R=−, B z R=A, C z R=−, D z R=−. Korekta V2 mówi, że w drugim przedziale G i R zostały zamienione w eksporcie, więc G powinno być A, R=B. W pozostałych przedziałach nic nie zmieniono. Oblicz czasy A i B w G przed korektą i po niej, czasy A/B w R oraz unię występowania A i B w obu warstwach. Czy zmiana przypisania główna/równoległa oznacza zmianę liczby odrębnych minut, w których oba kody były zapisane? Ustal, czy wskazuje zmianę zdarzeń na osi czasu, czy korektę klasyfikacji. Napisz neutralny ślad wersji: poprzedni zapis, nowy zapis, źródło korekty w fikcji i odcinek czasu, bez modyfikowania innych przedziałów. Nie stwierdzaj, że wykonano nową czynność.

### Zadanie 5. Zrozumiałe podsumowanie przedziału (4 punkty)

Fikcyjna notatka brzmi: „Kod A 30 minut, B 30 minut, razem 60 minut w 40-minutowym okresie. Osoba musi mieć wyjątkowo długi okres aktywności”. Autor posiada tabelę, w której A i B pokrywają się przez 20 minut; reszta zapisów dotyczy innych czynności. Przeformułuj notatkę. Oblicz unię, wskaż sumę czynnościominut, a następnie zapisz różnicę między opisem zdarzeń a oceną osoby. Zaproponuj cztery rubryki w nowej wersji formularza: czas początku/końca, kod G, kod R i status danych; dopisz definicję „nieustalone” i „brak dodatkowej”. Wskaż, o jaką informację należałoby zapytać autora modelu, jeśli nie wiadomo, czy A i B były jednoczesne, czy następowały po sobie. Przygotuj krótkie podsumowanie z legendą dostępną także tekstowo. Nie wymagaj rzeczywistego wywiadu od żadnej osoby; pracujemy na papierowych symulacjach.

### Uzupełnienie zadania 5: pytanie o zakres

Jeśli alternatywny raport obejmuje tylko piętnaście minut wycięte ze środka pierwotnego okna, nie porównuj jego licznika wprost z licznikiem całego okresu 40-minutowego. Napisz zakres obu wersji i wyjaśnij, jakie przedziały trzeba wyodrębnić we wspólnym zakresie. W grze mogą być dostępne tylko zbiorcze liczby A/B dla całego okna, więc nie da się ustalić części przypadającej na wycinek bez zapisów źródłowych. Wtedy odpowiedź „nieporównywalne bez dodatkowych danych” jest poprawnym wynikiem. Nie obliczaj proporcji zakładając równomierne rozłożenie kodów na osi, gdy nie ustalono takiego warunku. Jest to rozszerzenie interpretacji w tym samym zadaniu, bez dodatkowych punktów.

## 4. Źródła i materiały multimedialne

- [Eurostat, Information on data – HETUS](https://ec.europa.eu/eurostat/web/time-use-surveys/information-data), EN; metodologiczne tło rozdzielenia okresów i czynności. [HETUS 2018 guidelines, reedycja 2020](https://ec.europa.eu/eurostat/documents/3859598/11597606/KS-GQ-20-011-EN-N.pdf/2567be02-f395-f1d0-d64d-d375192d6f10), EN; główne i dodatkowe czynności, zasady dzienniczka.
- [GUS, Dobowy budżet czasu ludności w 2023 r.](https://stat.gov.pl/obszary-tematyczne/warunki-zycia/dochody-wydatki-i-warunki-zycia-ludnosci/dobowy-budzet-czasu-ludnosci-w-2023r-%2C35%2C1.html), PL, 2024; użycie 10-minutowych odcinków w badaniu statystycznym.
- [Statistics Canada, Time Use Survey: How does the diary work and what questions are asked?](https://www.statcan.gc.ca/en/sc/video/time-use-survey-questions), 2022, EN, film o strukturze dzienniczka.
- [Statistics Canada, Time Use Survey: What if I was doing more than one activity at the same time?](https://www.statcan.gc.ca/en/sc/video/time-use-survey-activity), 6.07.2022, EN, film o rozróżnieniu działań jednoczesnych.
- [UNICEF MICS, Latest Developments on Collecting Data on Children's Time Use](https://www.youtube.com/watch?v=9h00AWsDOWU), 8.03.2023, EN, webinar metodologiczny. Nie wykorzystujemy danych dzieci; rozpoznajemy wyłącznie pojęcia dotyczące projektowania pomiaru czasu.

Metadane i opisy zweryfikowano 26.12.2026; nie potwierdzono odtworzenia nagrań, praw do kopiowania ani napisów. Nie pobrano i nie skopiowano materiałów, w tym chronionej muzyki lub grafik. Autorskie grafiki i H5P przedstawiają wyłącznie fikcyjne plany. Materiał wymaga recenzji dydaktycznej i technicznej; nie importowano go do Moodle.
