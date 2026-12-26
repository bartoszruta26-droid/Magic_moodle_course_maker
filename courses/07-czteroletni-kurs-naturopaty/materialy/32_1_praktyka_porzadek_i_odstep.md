# 32.1. Porządek kategorii, odstęp i porównanie opisów — samodzielna praktyka formująca

📚 Powiązanie programowe: [32.1. Diagnostyka ortopedyczna i reumatologiczna – praktyczny wywiad i dokumentacja](../32_1_diagnostyka_ortopedyczna_i_reumatologiczna.md). W tej pracowni uczymy się odczytywać skalę porządkową i rozróżniać sposób kodowania od znaczenia opisu. Materiał zawiera **wyłącznie fikcyjne karty dokumentacyjne** o kompletności tekstu lub uporządkowaniu symboli. Nie oceniamy bólu, zakresu ruchu, osób ani narządów. Żadne dane nie reprezentują wyniku badania, progu klinicznego bądź wskazania do działania. Nie wykonujemy testów, zabiegów ani ruchów modelowanych na człowieku; zadania są całkowicie papierowe. Zaliczenie nie nadaje kompetencji klinicznych.

To **materiał nieoceniany, formujący**, do indywidualnej powtórki. [Klucz z wyjaśnieniami](32_1_praktyka_porzadek_i_odstep_klucz.md) i [odrębne 12 pytań samosprawdzenia](32_1_praktyka_porzadek_i_odstep_samosprawdzenie.gift) służą wyłącznie powtórce, nie należą do formalnego banku oceniania. Sugerowany czas: 90 minut, z możliwością podziału na krótsze części. Najpierw wykonaj stacje samodzielnie. Przy każdym zadaniu wskazuj regułę, zakres i jednostkę analizy, a nie tylko liczbę.

## Teoria: co naprawdę wynika z porządku

Kategorie nominalne służą rozróżnianiu typów bez konieczności określenia wzajemnej kolejności. Kategorie porządkowe mają umówiony porządek, ale sama kolejność nie dowodzi równych odstępów pomiędzy kolejnymi stopniami. W pojęciach klasyfikacji skal pomiarowych S.S. Stevensa oraz w słowniku NIST skala porządkowa przechowuje informację o kolejności. W naszym modelu cztery litery A,B,C,D oznaczają kolejne poziomy kompletności fikcyjnych dokumentów, w kierunku A<D, tj. od mniejszej do większej kompletności według jednej jawnej reguły. Litery nie oznaczają diagnoz, ograniczeń funkcjonalnych ani stanu człowieka. 

Jeżeli każdej literze przypiszemy jedną liczbę w rosnącej kolejności, np. 0,1,2,3, nie uzyskujemy automatycznie skali o równych odstępach. Inne rosnące kodowanie, np. 0,1,2,10, zachowuje kolejność kategorii. Zmienia jednak różnicę między ostatnimi liczbami i wartość średniej arytmetycznej kodów. Kiedy średnia zależy od arbitralnego rozszerzenia jednego odstępu, nie wolno opisywać jej jako dokładnej jednostki kompletności. Można oczywiście jawnie zdefiniować indeks liczbowy przy określonej regule punktowej, jednak wtedy wnioski odnoszą się do indeksu i jego założeń, nie samego porządku.

Rozkład kategorii można opisać przez liczebności, odsetki, uporządkowane kumulacje albo kategorię centralną. Dla pary środkowych wartości w zbiorze o parzystej liczbie kart podamy obie kategorie, jeśli różne, zamiast wymyślać nową kategorię między nimi. Ustalona wcześniej konwencja może wskazywać dolną lub górną pozycję centralną; podstawą jest rzetelne ujawnienie reguły. Porównanie pojedynczego obiektu w dwóch okresach pozwala policzyć przejście do wyższej lub niższej kategorii. Nie mówi jednak, ile jednostek właściwości zmieniło się w sensie metrycznym. 

Osobny problem pojawia się wtedy, gdy tę samą literę stosują dwa różne formularze. Wówczas należy najpierw ustalić definicje, kierunek, zakres i wersję słownika kodów. Zgodność słownika nie oznacza jeszcze, że dwa raporty dotyczą tej samej karty lub tej samej chwili. Brak oceny również nie należy do uporządkowanego szeregu A–D. Przypisanie mu kodu 0 powoduje włączenie luki do obserwowanych kategorii. Odpowiedzialne czytanie dokumentacji wymaga oddzielenia rangi, liczbowego kodu, wypełnienia formularza i tego, co się rzeczywiście zmieniło w zdefiniowanym modelu.

![Cztery pola: A to samo uporządkowanie i różne odległości kodów, B rozkłady oraz kumulacje, C wersja i definicja kodu, D sparowane przejścia i braki.](32_1_praktyka_porzadek_i_odstep.svg)

[H5P — Porządek i odstęp](../h5p/32_1_praktyka_porzadek_i_odstep.h5p) zawiera cztery klikalne pola z objaśnieniami, cztery przełączane plansze, oryginalną czteroklatkową animację i pytania z informacją zwrotną. Alternatywy tekstowe są w pakiecie oraz w niniejszym materiale. Sprawdzenie struktury pliku i zasobów odbyło się statycznie. Nie testowano jego importu ani działania w Moodle.

```mermaid
flowchart TD
 A["📋 Nazwij kategorię i obiekt opisu"] --> B["↕️ Sprawdź porządek i kierunek"]
 B --> C["🔢 Oddziel kod od odstępu"]
 C --> D["🔄 Porównaj wersje i sparowane zapisy"]
 D --> E["📝 Zachowaj braki oraz ograniczenia"]
```

Alternatywa: najpierw identyfikujemy kategorię i obiekt. Potem sprawdzamy porządek, kierunek i to, czy odległości mają udokumentowane znaczenie. Porównujemy wersje formularzy oraz pary dotyczące tego samego obiektu; brakujące odpowiedzi pozostają jawne.

### Przykład rozwiązany (zacznij tutaj)

Trzy fikcyjne karty P mają kategorie A,A,D, a trzy karty Q – B,B,B. Kodowanie I: A=0,B=1,C=2,D=3. Średnia kodów P=(0+0+3)/3=1, Q=(1+1+1)/3=1; według tego indeksu występuje remis. Kodowanie II: A=0,B=1,C=2,D=10. Średnia kodów P wynosi 10/3≈3,33, Q nadal 1. Kodowanie III: A=0,B=5,C=6,D=7. Średnia P=7/3≈2,33, Q=5. Wszystkie trzy kodowania zachowują kolejność A<B<C<D, lecz dają odmienny ranking średnich. Natomiast centralna kategoria P to A, Q to B, niezależnie od przypisanych kodów; rozkłady pozostają A,A,D oraz B,B,B. To nie znaczy, że każdy możliwy sposób porównania grup musi dawać ten sam wynik: centralna pozycja i udział najwyższej kategorii mówią o różnych własnościach. Zapis „P jest lepsze od Q” bez określenia, którym kryterium się posłużono, nie jest uzasadniony.

---

## Stacja A — kod nie wyznacza metryki (zadania podstawowe)

Dwa zestawy składają się z pięciu fikcyjnych kart o kompletności opisanej kategoriami A<B<C<D. Kodowanie I i II wykorzystują te same litery, różnią się przypisanymi liczbami.

| Kategoria | Kod I | Kod II |
|---|---:|---:|
| A | 0 | 0 |
| B | 1 | 1 |
| C | 2 | 4 |
| D | 3 | 10 |

Zestaw R: A,B,B,C,D. Zestaw S: B,B,C,C,C.

1. Zapisz porządek obu zestawów według liter. Wskaż wartość centralną (trzecia pozycja), najczęstszą kategorię i najwyższą kategorię w każdym z nich. Nie wyprowadzaj z tego jednej oceny ogólnej.
2. Przelicz wszystkie pozycje na kody I, oblicz średnie. Następnie wykonaj to samo z kodem II. Oceń, czy ranking średnich jest stały. Podaj, co w obu kodowaniach pozostaje niezmienne niezależnie od różnic liczbowych.
3. Porównaj dwie pary kart A→B oraz C→D. W kodowaniu I oblicz różnice liczb, a w II oblicz je ponownie. Czy jednakowy jeden krok w porządku daje zawsze jednakową różnicę liczbową?
4. Recenzent chce powiedzieć „przejście C→D oznacza sześć razy większą zmianę niż A→B”. Ustal, skąd pochodzi taka liczba, i wyjaśnij dlaczego nie jest właściwością samego porządku. Jak sformułować zdanie, jeśli chce podać dokładnie różnicę konkretnego kodu?
5. Zaproponuj trzecie rosnące kodowanie, w którym odległość A–B jest większa niż C–D. Przekształć jedną kartę z przykładów i sprawdź, czy kolejność kategorii pozostaje prawidłowa.
6. Zapisz wniosek w trzech częściach: co wiadomo o kolejności; co wiadomo wyłącznie o zdefiniowanym indeksie; czego nie wiadomo o odległości między kategoriami.

## Stacja B — rozkład, kumulacja i różne kryteria (zadania średnio trudne)

Dwa inne zestawy dokumentów X i Y mają po dziesięć kart, wypełnionych według tego samego słownika. Podano jedynie rozkład kategorii, nie mamy powiązań pojedynczych kart.

| Kategoria | X | Y |
|---|---:|---:|
| A | 1 | 0 |
| B | 2 | 4 |
| C | 3 | 4 |
| D | 4 | 2 |

1. Oblicz odsetek kart w każdej kategorii w obu zestawach. Podaj licznik i mianownik w przynajmniej dwóch przykładach.
2. Zbuduj tabelę liczebności kumulatywnych „co najmniej B”, „co najmniej C” oraz „co najmniej D”. Porównaj X i Y niezależnie na każdym poziomie.
3. Czy można powiedzieć, że X ma nie mniejszy udział kart od dowolnego poziomu niż Y? A odwrotnie? Uzasadnij odpowiedź na podstawie dwóch różnych punktów kumulacji, zamiast opierać się jedynie na najwyższej kategorii.
4. Wypisz pozycje piątą i szóstą obu zestawów po uporządkowaniu. Jeżeli są identyczne, podaj centralną kategorię. Jeżeli są różne, zachowaj parę środkowych kategorii, zamiast tworzyć nową wartość pomiędzy nimi.
5. Nowy zestaw Z ma dwie karty A, trzy B, trzy C i dwie D. Porównaj kumulacje Z i Y. Czy dla wszystkich przegród kategorii Y ma co najmniej tak wysoki udział? Wyjaśnij, co mówi taki wniosek o rozkładach, a czego nie mówi o indywidualnych kartach.
6. Przygotuj krótkie podsumowanie bez wyrażenia „lepszy zestaw” bez kryterium. Zapisz osobno udział najwyższej kategorii i udział kart od co najmniej B. Wskaż, czemu jeden wskaźnik nie zastępuje drugiego.

## Stacja C — definicja i wersja skali (zadania trudniejsze)

Katalogi V1 i V2 opisują kompletność papierowej karty. V1 używa kolejności A<B<C<D, V2 używa X<Y<Z i notuje dodatkową etykietę „NT” jako nieustalony odczyt. Różnice definicji są udokumentowane następująco:

| V1 | Znaczenie |
|---|---|
| A | żadnego z trzech pól nie potwierdzono |
| B | potwierdzono dokładnie jedno pole |
| C | potwierdzono dokładnie dwa pola |
| D | potwierdzono wszystkie trzy pola |

| V2 | Znaczenie |
|---|---|
| X | żadnego pola nie potwierdzono |
| Y | potwierdzono jedno lub dwa pola |
| Z | potwierdzono wszystkie trzy pola |
| NT | brak odczytu |

Karty V1: K1:A, K2:B, K3:C, K4:D, K5:brak. Karty V2: K6:X, K7:Y, K8:Z, K9:NT. Obie listy to odrębne obiekty.

1. Utwórz jawne mapowanie V1→V2 i zapisz, które kategorie są równoważne zakresowo, a które połączono. Jak należy oznaczyć K5? Nie twórz odpowiednika A dla braku.
2. Dla V2→V1 wskaż, w których przypadkach istnieje dokładnie jedna możliwość. Dla Y przedstaw dwie możliwe wartości bez wyboru jednej. Uzasadnij, dlaczego odwzorowanie działa inaczej w obu kierunkach.
3. Przelicz wiersze V1 do wspólnego pogrubionego słownika X,Y,Z,NT/brak. Następnie zsumuj obie kartoteki w tej samej wersji definicji. Oblicz liczebności i odsetki wśród odczytanych kart, osobno liczbę nieodczytanych.
4. Recenzent porównuje pierwotne udziały C w V1 i Y w V2. Czy są miarą tego samego zakresu? Zapisz, z jakim połączeniem kategorii V1 można porównać Y, a czego z Y nie da się ustalić.
5. W niezależnej sytuacji formularz V3 używa liter A,B,C,D, ale odwrócił ich znaczenie, tak że A oznacza potwierdzenie wszystkich pól, D żadnego. Ktoś uznaje zgodność A między V1 i V3 za zgodność treści. Zaproponuj poprawne jawne mapowanie, z oznaczeniem wersji.
6. Opracuj formę metryki porównania: wersja słownika, jednostka, kierunek porządku, zakres, status braku i relacja mapowania. Wyjaśnij, że zmiana nazwy skali lub kodu nie oznacza zmiany rzeczywistej kompletności karty.

## Stacja D — sparowane przejścia, niewykonane odczyty i raport

Poniższy zestaw opisuje te same fikcyjne karty w dwóch okresach, według niezmienionego słownika A<B<C<D. Nie wiadomo, dlaczego niektóre odczyty są nieobecne. Nie przypisujemy im automatycznie najniższej kategorii.

| Karta | Okres 1 | Okres 2 |
|---|---|---|
| O1 | A | B |
| O2 | B | D |
| O3 | C | C |
| O4 | D | B |
| O5 | B | B |
| O6 | A | brak |
| O7 | brak | C |
| O8 | D | C |

1. Wskaż pary kompletne, liczbę kart z oboma odczytami i dwie niekompletne. Nie dopisuj brakującej kategorii, nawet jeśli druga pozycja jest znana.
2. Wśród kompletnych par policz przejścia w górę, w dół i bez zmiany. Podaj odsetki z odpowiednim mianownikiem. Nie obliczaj zmiany metrycznej z różnic numerów rang.
3. Narysuj tabelę przejść, w której wiersz to okres 1, kolumna okres 2. Zapisz tylko sześć kompletnych par; karty niekompletne zachowaj w osobnej notatce. Wyjaśnij, jak się liczy diagonalę i pozadiagonalne pozycje.
4. Porównaj marginalne rozkłady kategorii okresu 1 i 2 wśród wszystkich dostępnych odczytów, nawet jeśli dotyczą innych kart. Dlaczego podobna liczba dostępnych odpowiedzi w obu okresach nie gwarantuje identycznego zbioru par?
5. Zapisz ostrożne granice liczby przejść w górę pośród wszystkich ośmiu kart, zakładając, że brakujące odczyty mogłyby przyjąć dowolną kategorię A–D. Dla O6 i O7 rozważ oddzielnie możliwe kierunki. Nie stwierdzaj, że te granice są faktycznie zaobserwowanymi zmianami.
6. Sporządź końcową notę opisującą pokrycie par, rozkład zmian oraz znane luki. Zapisz, dlaczego wynik nie nadaje się do wyliczenia średniej wielkości poprawy lub pogorszenia.

### Źródła i publiczne multimedia

- [S. S. Stevens, On the Theory of Scales of Measurement](https://pubmed.ncbi.nlm.nih.gov/17750512/), Science, 1946, DOI 10.1126/science.103.2684.677, EN; klasyczne źródło rozróżnienia typów skal.
- [NIST CSRC Glossary – ordinal scale](https://csrc.nist.gov/glossary/term/ordinal_scale), NIST, USA, EN; definicja skali porządkowej.
- 📺 [W1_L4: Introduction & types of data – scales of measurement](https://www.youtube.com/watch?v=EVGVlzMuhIo), IIT Madras, Indie, ok. 2021, EN.
- 📺 [#2 Types of Data | Introduction to Probability and Statistics](https://www.youtube.com/watch?v=z7AE2kUoZYU), NPTEL-NOC IITM, Indie, 06.05.2019, EN.
- 📺 [Levels of Measurement – Nominal, Ordinal, Metric](https://www.youtube.com/watch?v=_0QvZfOgaHI), Statistikquelle, 05.10.2020, opis EN; materiał dodatkowy, niezależny od definicji źródłowych.

Publiczne strony i ich metadane sprawdzono podczas opracowania. Nie odtwarzano materiałów, nie potwierdzono licencji na ponowne wykorzystanie ani dostępności napisów. Nie kopiowano grafik, nagrań ani muzyki. Wykonanie ćwiczeń nie wymaga odtwarzania filmów.
