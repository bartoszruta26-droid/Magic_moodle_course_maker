# 6.12 • Ćwiczenie formujące: zakres przeczenia i twierdzenia o kompletności 🗂️

**Kurs badania endokrynologicznego, moduł 6 — dokumentacja.** Samodzielna praktyka logicznej interpretacji zapisów. Zadania nie są oceniane. Wszystkie przykłady to wymyślone karty biblioteczne, plakaty i koperty bez danych osobowych. Nie odnoszą się do stanu zdrowia, wyników badań, kryteriów diagnostycznych, czynności klinicznych ani decyzji terapeutycznych. Nie należy przenosić ich na ocenę osoby. Uczymy się precyzji językowej, która ma znaczenie dla rzetelnej dokumentacji, nie uczymy się rozpoznawania zaburzeń.

Przygotuj kartkę, ołówek i trzy kolumny zatytułowane „potwierdzone”, „zaprzeczone”, „nierozstrzygnięte”. Po wykonaniu każdej stacji sprawdź uzasadnienie w osobnym kluczu. Nie korzystaj z prawdziwych materiałów medycznych. Celem jest samodzielna kontrola zakresu zdań: odróżnienie przeczenia dotyczącego wszystkich elementów od zaprzeczenia pojedynczej właściwości, rozpoznanie zamkniętego i otwartego zakresu rejestru oraz przekształcenie dwuznacznej notatki w jednoznaczny komunikat.

## 1. Teoria — jedno słowo, kilka możliwych znaczeń

W języku potocznym „nie wszystkie karty są podpisane” oraz „wszystkie karty nie są podpisane” bywają używane zamiennie. Logicznie nie znaczą tego samego. Pierwsze zdanie przeczy twierdzeniu o wyjątkowości stanu wspólnego: wystarczy jeden niepodpisany element. Drugie mówi, że żaden element nie jest podpisany. Ma zatem mocniejsze wymaganie. Jeśli w pudełku jest jedna podpisana kartka i jedna bez podpisu, pierwsze zdanie jest prawdziwe, drugie fałszywe. To różnica w zasięgu przeczenia.

Podobnie „nie udokumentowano podpisu” nie jest tożsame z „udokumentowano brak podpisu”. Pierwsze może znaczyć, że dostępny dokument nie zawiera informacji na ten temat; drugie jest określonym zapisem negatywnym. Nie chodzi tu o automatyczne przypisywanie prawdy albo fałszu. Ustalenie dotyczy tego, co wiemy z ograniczonego, opisanego zbioru papierowych kart.

W3C opisuje w formalnej reprezentacji wiedzy rozróżnienie między założeniem otwartego świata i zamkniętego świata. W uproszczeniu: w otwartym zbiorze brak twierdzenia nie implikuje jego zaprzeczenia; w hipotetycznym zamkniętym wykazie można traktować niewymienienie jako nieobecność określonej cechy, jeżeli przyjęto taką regułę i kompletność wykazu. W warsztacie każda reguła zakresu jest zdefiniowana jawnie. Nie próbujemy instalować ontologii, przetwarzać dokumentacji klinicznej ani tworzyć narzędzia diagnozowania.

| Zdanie w raporcie katalogowym | Co oznacza | Co pozostaje do sprawdzenia |
|---|---|---|
| Wszystkie karty A–D podpisane | Każdy z czterech elementów ma podpis | Czy rzeczywiście mamy wiedzę o całej czwórce |
| Nie wszystkie karty A–D podpisane | Co najmniej jedna niepodpisana | Nie mówi, ile dokładnie ani która |
| Żadna karta A–D niepodpisana | Wszystkie cztery podpisane | Odróżnić od zdania „żadna nie jest podpisana” |
| Nie zapisano informacji o podpisie | Status podpisu niepoświadczony przez wskazany dokument | Status rzeczywisty nie wynika z braku pola |

![Infografika: zakres, fakt, przeczenie i granica wniosku](6_12_praktyka_zakres_przeczenia.svg)

```mermaid
flowchart TD
 A["📁 Określ zestaw kart"] --> B["Sprawdź konkretne twierdzenie"]
 B --> C{"Dowód lub zaprzeczenie?"}
 C -->|Dowód| D["Potwierdzone w zakresie"]
 C -->|Zaprzeczenie| E["Zaprzeczone w zakresie"]
 C -->|Żadne| F["Nieustalone"]
 D --> G["📝 Raport z określeniem zakresu"]
 E --> G
 F --> G
```

Alternatywa: najpierw ustala się zbiór, potem treść twierdzenia i sprawdza dowody za nim lub przeciw niemu. Jeżeli nie ma wystarczającego dowodu ani zaprzeczenia, pozostaje informacja nierozstrzygnięta. Każdy status opisuje się w odniesieniu do określonego zbioru.

## 2. Rozwiązany przykład

Katalog obejmuje cztery plakaty A,B,C,D. Dla A i B potwierdzono obecność pieczęci, dla C zapisano brak pieczęci, dla D brak informacji. Twierdzenie „wszystkie są opieczętowane” jest zaprzeczone przez C. „Nie wszystkie są opieczętowane” jest potwierdzone przez C. „Żaden nie ma pieczęci” jest zaprzeczone przez A oraz B. „Dokładnie dwa plakaty mają pieczęć” nie jest jeszcze rozstrzygnięte, ponieważ D może mieć pieczęć albo jej nie mieć, a pozostałe trzy wartości znamy. Nie należy odrzucać twierdzenia tylko dlatego, że czwarty status jest nieznany. Poprawna notatka brzmi: „Dwa potwierdzone, jeden potwierdzony brak, jeden nieustalony; liczba opieczętowanych wynosi od dwóch do trzech w zbiorze A–D, zakładając zgodność zapisanych wartości”. Przedział jest logiczną granicą możliwości, a nie oszacowaniem statystycznym ani prawdopodobieństwem. Zapis „2 z 4 potwierdzone” opisuje stan informacji, nie pełen stan czterech plakatów.

## 3. Sześć stacji papierowych

### A. Zakres przeczenia w sześciu zdaniach

Koperty K1–K5 są pięcioma różnymi obiektami. Dla K1 i K2 wiadomo, że mają czerwony znaczek, dla K3 i K4 wiadomo, że go nie mają, dla K5 zapisano status „nieustalone”. Ustal status każdego zdania: (a) wszystkie koperty mają znaczek, (b) żadna nie ma znaczka, (c) nie wszystkie mają znaczek, (d) przynajmniej jedna ma znaczek, (e) dokładnie trzy mają znaczek, (f) przynajmniej cztery mają znaczek. W tabeli podaj dowód konkretną kopertą albo dwa możliwe uzupełnienia niewiadomego pola. Nie traktuj K5 automatycznie jako nieposiadającej znaczka. Następnie zapisz w dwóch zdaniach różnicę między „wszyscy z pięciu znanych” a „wszyscy z tych, których stan ustalono”. Wybierz stwierdzenie, które pozostaje zaprzeczone niezależnie od wartości K5. Wyjaśnij dlaczego wskazanie jednego kontrprzykładu jest wystarczające do zaprzeczenia twierdzeniu o wszystkich, ale do wykazania braku znaczków we wszystkich kopertach potrzebny byłby pełny zakres. Zapisz także przedział liczby kopert z czerwonym znaczkiem oraz warunki, w których liczba byłaby jednoznaczna.

### B. Zamknięty wykaz kontra fragment archiwum

Dwa wykazy identycznie wymieniają karty P i R z właściwością „format kwadratowy”. Wykaz Z jest kompletnym spisem wszystkich kwadratowych kart z zamkniętej czwórki P,Q,R,S w wersji A. Wykaz O jest jedynie fragmentem materiałów znalezionych w katalogu, o nieznanym pokryciu tej samej czwórki. Wypełnij cztery wiersze z kolumnami „status w Z”, „status w O”, „uzasadnienie”. Dla Q i S zaproponuj dwie różne historie pasujące do O, ale niepasujące jednocześnie do Z. Zastanów się, jak zmieni się wniosek, jeśli kompletność Z dotyczy innej wersji niż O. Zapisz dwie jednozdaniowe etykiety, które odróżniają dostępność zapisu od faktycznego stanu karty. Nie zakładaj, że plik oznaczony jako kompletny sam w sobie dowodzi poprawności treści. Na potrzeby zadania przyjęto bezbłędność wpisów, a nie potwierdzono jej w prawdziwym archiwum.

### C. Dwie właściwości i niejednoznaczne „i”

Karta A ma zieloną etykietę i podpis, B tylko etykietę, C tylko podpis, D nie ma żadnej z tych dwóch cech. Karta E ma nieustalony status obu cech. Narysuj tabelę 5×2. Porównaj zdania „nie ma karty z etykietą i podpisem”, „istnieje karta bez etykiety i bez podpisu”, „nie każda karta ma obie cechy”, „każda karta nie ma co najmniej jednej cechy”. Zapisz status każdego twierdzenia i kontrprzykład, jeśli jest zaprzeczone. Wyjaśnij różnicę między zaprzeczeniem połączeniu dwóch właściwości i zaprzeczeniem każdej z nich osobno. Na podstawie B podaj przykład, w którym „nie ma obu cech” jest prawdziwe, a „nie ma żadnej” fałszywe. Następnie zredaguj takie zdanie o karcie B, które nie wymaga od czytelnika domyślania się zasięgu spójnika. Na osobnej kartce spróbuj przedstawić obie reguły w postaci dwóch zbiorów, które na siebie zachodzą.

### D. Kwantyfikatory i wspólna właściwość

Trzy kartonowe teczki T1,T2,T3 mają różne dostępne etykiety. T1 ma A,B; T2 ma B,C; T3 ma A,C. Załóż, że listy etykiet są kompletne. Każda teczka ma co najmniej jedną etykietę. Czy istnieje jedna etykieta wspólna wszystkim teczkom? Czy „każda teczka posiada jakąś etykietę” implikuje „istnieje etykieta, którą ma każda teczka”? Narysuj tabelę relacji między teczkami a etykietami i zaznacz wszystkie wspólne przecięcia. Potem wyobraź sobie, że dopisano D na każdej z trzech teczek. Jak zmienia się odpowiedź na pytanie o wspólną etykietę i która własność pozostała prawdziwa w obu wariantach? Przygotuj krótkie zdanie dla osoby czytającej samą tabelę. Wskaż jawnie, czy mówisz o istnieniu co najmniej jednej etykiety dla każdego obiektu, czy jednej określonej etykiecie wspólnej. Nie utożsamiaj podobieństwa w parach ze wspólną cechą całej trójki.

### E. Pusty zakres, reguła i przykład

Skrzynia Z zawiera zero kart. O skrzyni Y nie wiadomo, ile kart zawiera. W klasycznej logice zdanie „każda karta w Z ma pieczątkę” nie ma kontrprzykładu, ponieważ Z jest pusta. Jednocześnie zdanie „istnieje karta w Z, która ma pieczątkę” jest fałszywe. Zapisz, dlaczego te twierdzenia nie są sprzeczne. W kontekście katalogowania napisz zamiast wprowadzającego w błąd „wszystkie opieczętowane” jasny komunikat o zerowej liczbie kart. Dla Y przedstaw dwie możliwe historie zgodne z brakiem danych, w jednej z nich teczka jest pusta, w drugiej zawiera dwie karty z odmiennymi właściwościami. Ustal, czy z nieznanej liczby kart wynika brak kontrprzykładów. Na końcu porównaj dwa znaczenia zdania „nie znaleziono kart bez pieczątki”: stwierdzenie o przeglądniętym zbiorze i twierdzenie o nieistnieniu takich kart w całym archiwum. Zaproponuj oznaczenie, które umożliwi zachowanie tej różnicy.

### F. Redakcja wieloznacznej notatki

Wersja raportu v1 mówi „nie wszystkie dokumenty bez podpisu zostały zarchiwizowane”. Dostępne są cztery karty: A bez podpisu, zarchiwizowana; B bez podpisu, niezarchiwizowana; C podpisana, niezarchiwizowana; D nieustalony podpis i nieustalony stan archiwizacji. Przygotuj dwie kolumny cech. Sprawdź, czy B wystarczy do potwierdzenia zdania v1. Następnie wyjaśnij, dlaczego zdanie „żaden dokument bez podpisu nie został zarchiwizowany” jest niezgodne z danymi. W osobnej notatce zapisz, dlaczego C nie jest świadectwem wspierającym pierwsze zdanie; nie należy do zbioru dokumentów bez podpisu. Zredaguj v2, które opisuje ustalone fakty o A,B,C i brak informacji o D. Zachowaj v1 jako materiał do porównania, nie jako dodatkowy dowód. W ostatnim zdaniu nazwij dokładnie tę rzecz, której nie można potwierdzić: całkowitej liczby niezarchiwizowanych kart bez podpisu w czwórce. Przed zajrzeniem do klucza podkreśl w swojej notatce zakresy wyrażeń „nie”, „każdy”, „co najmniej jeden”.

## 4. Źródła i materiały audiowizualne

- W3C, [OWL 2 Primer](https://www.w3.org/TR/owl-primer/), druga edycja, 2012, międzynarodowy standard EN: formalne rozumienie otwartego i zamkniętego świata. Nie jest wytyczną kliniczną.
- MIT OpenCourseWare, [Lecture 1: Predicates, Sets, and Proofs](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/resources/61200-sp24-lecture01-2024feb06_mp4/), USA, 2024, EN: podstawy predykatów.
- Universitat Politècnica de València, [Quantifiers in Predicate Logic](https://www.youtube.com/watch?v=49C_D9_0t84), Hiszpania, 2022 według metadanych, EN.
- Universitat Politècnica de València, [Ejercicios sencillos de simbolización en Lógica de predicados](https://www.youtube.com/watch?v=chP-C7J-nE4), Hiszpania, 2021 według metadanych, ES: znaczenie zakresu i języka naturalnego.

Opisy linków sprawdzono 26.12.2026, nie potwierdzono pełnego odtworzenia ani praw do ponownego rozpowszechniania. Grafiki i przykłady papierowe są autorskie; nie kopiowano nagrań. Z materiałów korzystaj jako z ilustracji matematyki, nie jako źródeł zasad wykonywania badań.

🎞️ [H5P — zakres przeczenia](../h5p/6_12_praktyka_zakres_przeczenia.h5p): cztery hotspoty, cztery fazy, własna animacja i trzy pytania z feedbackiem. Dostępny odpowiednik tekstowy w przykładzie, diagramie i osobnym kluczu. Pakiet sprawdzono statycznie, nie importowano do Moodle i nie potwierdzono działania interakcji w tym środowisku.