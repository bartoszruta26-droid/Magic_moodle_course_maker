# 2.3. Praktyka formująca: pojedyncza odmienność a zmiana segmentu

## 🎯 Cel i granice ćwiczenia

Temat 2.3 programu kursu wymienia analizę czasu i dynamiki. W tym niezależnym pakiecie uczymy się jednej umiejętności interpretacyjnej: oddzielenia pojedynczego odmiennego wpisu od zmiany sposobu opisu całego późniejszego fragmentu uporządkowanej listy. Pracujemy na fikcyjnych literach w papierowej kartotece wystawy. Nie są to dane medyczne, okresy obserwacji osoby, objawy, przebiegi chorób, sygnały, wyniki pomiarów ani rzeczywisty zapis kliniczny. Nie wyznaczamy żadnych progów, algorytmów wykrywania zdarzeń, sposobów prowadzenia badań, diagnoz ani leczenia. 

Nauka ma charakter formujący, bez stopni. Po pracy uczestnik powinien potrafić:
- zaznaczyć element odstający od sąsiednich wpisów bez przypisywania mu przyczyny;
- rozróżnić pojedynczy element, kolejny spójny blok oraz powrót wcześniejszego symbolu;
- opisać granicę pomiędzy segmentami jako relację sąsiednich pozycji w zachowanej kolejności;
- wyjaśnić, co wnioskujemy z samego kodu, a czego nie można ustalić;
- rozpoznać, kiedy jedna lista dopuszcza kilka opisów zależnych od celów zadania;
- zachować niepewność, jeśli nie ma kolejnego fragmentu albo legenda zmienia się w trakcie.

## 📖 Różny symbol nie zawsze oznacza nowy segment

Wyobraź sobie katalog papierowych kart wystawy. Każda karta ma określony identyfikator pozycji i literę oznaczającą rodzaj układu graficznego. Litera A może oznaczać układ z jednym obramowaniem, B układ z dwoma obramowaniami, C inny określony typ. To wymyślona legenda, a nie cecha osoby lub obiektu fizycznego. Poszczególnych symboli nie porządkujemy liczbowo. B nie jest „większe” ani „gorsze” od A. Możemy jedynie mówić, że symbol jest taki sam lub inny względem przyjętej legendy.

Jeśli otrzymamy listę A,A,A,B,A,A,A, możemy opisać kartę w pozycji czwartej jako pojedynczą odmienność otoczoną wpisami A. Nie wiemy, czy powstała wskutek błędu redakcyjnego, świadomego wyboru czy z innego powodu. Jeśli otrzymamy A,A,A,B,B,B,B, mamy inny układ: pierwszy jednorodny fragment A i drugi jednorodny fragment B. Można wskazać granicę pomiędzy trzecią i czwartą pozycją. Granica jest opisem sąsiedztwa na liście; nie jest informacją o tym, kiedy lub dlaczego dokonano zmiany poza kartoteką. 

W tym pakiecie słowem **segment** nazywamy spójny ciąg pozycji o tej samej literze według jednej znanej legendy. **Pojedyncza odmienność** to przykład segmentu długości jeden, otoczony przez dwa fragmenty z tą samą literą. To przyjęta tutaj opisowa konwencja, nie reguła statystyczna do zastosowania w zewnętrznym świecie. **Zmianą segmentu** nazywamy relację między dwoma następującymi po sobie odmiennymi fragmentami. Możemy wyróżnić blok dwuelementowy i blok wieloelementowy w konkretnym zadaniu, ale nie wyznaczamy liczby elementów jako progu automatycznego wykrywania zmian. Nie istnieje w tym ćwiczeniu reguła „po n kartach zmiana jest udowodniona”.

Należy rozdzielić dwie rzeczy: opis tego, co zapisano, i wyjaśnienie dlaczego. Nawet lista o dwóch wyraźnie różnych blokach nie dowodzi, że autor kart świadomie przestawił sposób pracy w konkretnej chwili. Zmiana legendy może w całości zmienić znaczenie opisu bez zmiany wyglądu kart. Pojedynczy nietypowy wpis może być prawidłowy, dlatego nie wolno go automatycznie usunąć ani nazwać błędem. W analizie statystycznej NIST odróżnia między innymi odmienny pojedynczy punkt od przesunięć charakterystyki wielu zapisów. Tutaj korzystamy tylko z ogólnego rozróżnienia pojęciowego, a nie z technik identyfikacji odstających obserwacji lub obliczania statystycznych granic.

| Zastany zapis | Co można opisać | Czego nie wiemy |
|---|---|---|
| A,A,B,A | pojedynczy inny wpis z powrotem do A | przyczyna B |
| A,A,B,B | dwa spójne fragmenty | czy B utrzyma się dalej |
| A,A,B,B,A,A | ograniczony blok B i powrót do A | powód bloku B |
| A,A,B | odmienny wpis na skraju zapisu | czy B był początkiem dalszego bloku |

![Cztery pola: pojedyncze B, blok B, granica, niepełny skraj](2_3_praktyka_pojedynczy_wpis_i_segment.svg)

```mermaid
flowchart TD
 A["Uporządkowana lista liter"] --> B["Sprawdź zakres i wspólną legendę"]
 B --> C["Wyróżnij spójne bloki, bez przypisywania przyczyn"]
 C --> D["Opisz granice pomiędzy znanymi pozycjami"]
 D --> E["Zapisz, czego nie wiemy o dalszej liście"]
```

Alternatywa: najpierw ustal, w jakiej kolejności podano litery i czy znaczą to samo. Opisz widoczne jednolite fragmenty oraz konkretne sąsiednie pozycje, między którymi występuje zmiana. Jeżeli fragment jest odcięty lub brakuje legendy, zachowaj ograniczenie wniosku. [Ćwiczenie H5P](../h5p/2_3_praktyka_pojedynczy_wpis_i_segment.h5p) przedstawia cztery pola odkrywania, fazy animacji bez dźwięku oraz wybory z wyjaśnieniami. Papierowa wersja jest równoważna dydaktycznie.

## 📝 Przykład rozwiązany krok po kroku

Fikcyjna kartoteka pierwszej wersji katalogu zawiera osiem pozycji:

| Pozycja | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Wersja P | A | A | B | A | A | A | A | A |
| Wersja Q | A | A | A | A | B | B | B | B |

W P widzimy segment A w pozycjach 1–2, segment B w pozycji 3 oraz A w pozycjach 4–8. Granice w zapisanej liście to 2/3 oraz 3/4. W Q pierwszy segment A zajmuje 1–4, drugi B zajmuje 5–8. Granica to 4/5. Pierwsza lista przedstawia pojedynczy B otoczony A, druga jednorodny końcowy blok B. W obu występuje co najmniej jedna litera B. Nie można jednak zastąpić obu opisów wspólnym stwierdzeniem „pojawił się inny typ” bez utraty ważnej informacji o uporządkowaniu. 

Gdyby ktoś dostarczył nam tylko pierwsze trzy pozycje wersji P, zobaczylibyśmy A,A,B. Nie moglibyśmy rozpoznać powrotu do A, choć dalsze karty rzeczywiście zawierają A. Na podstawie skróconego fragmentu można uczciwie napisać „ostatni znany wpis jest B; dalszego przebiegu nie dostarczono”. Po odnalezieniu następnej kartki A opis staje się bardziej szczegółowy. Pierwszy zapis nie był błędny, pod warunkiem że jawnie wskazywał zakres swojej wiedzy. Właśnie dlatego nie należy traktować pojedynczego końcowego wpisu jako dowodu dalszego stałego segmentu.

## 🧩 Sześć stacji papierowych

Każdą stację wykonaj na fikcyjnych kartach, bez urządzeń, programów lub rzeczywistej obserwacji. Zapisz zakres, opis widocznych fragmentów oraz ograniczenie wniosku. Numery są wyłącznie pozycjami listy, nie jednostkami czasu.

### Stacja 1. Te same litery, inne rozmieszczenie

Porównaj A,A,B,A,A,B,A,A i A,A,A,A,A,A,B,B. Policz A i B w każdej liście. Następnie zapisz segmenty wraz z pierwszą i ostatnią pozycją. Wskaż wszystkie przejścia między odmiennymi literami. Czy równe liczebności liter oznaczają ten sam układ segmentów? Ułóż trzecią listę z sześcioma A i dwoma B, w której oba B tworzą jeden blok umieszczony wewnątrz listy. Wyjaśnij, czym opis tego bloku różni się od dwóch pojedynczych B oraz końcowego bloku B. Nie przypisuj powodów rozmieszczenia liter.

### Stacja 2. Odmienny segment i powrót

W katalogu drugiej wystawy figurują trzy listy: A,A,B,A,A,A; A,A,B,B,B,A; A,A,B,B,B,B. Dla każdej określ początek i koniec widocznego fragmentu B oraz wskaż, czy można stwierdzić powrót do A w ramach dostarczonego zapisu. Sporządź osobny opis każdego przypadku. Następnie wyjaśnij, czy brak powrotu w trzeciej liście dowodzi, że B utrzymało się po zakończeniu rejestru. Wymyśl dwa różne dalsze ciągi zgodne z tym, co już zapisano: jeden przedłużający B, drugi wracający do A. Wyjaśnij, dlaczego żaden nie jest automatycznie dalszą historią katalogu.

### Stacja 3. Granica nie jest całą historią

Kartki o kolejnych identyfikatorach K,L,M,N,O,P mają symbole A,A,A,B,B,B. Jeden redaktor zapisuje „zmiana od N”, drugi „przejście na granicy M/N”, trzeci „B w trzech ostatnich kartach”. Porównaj znaczenia tych zdań. Czy każde z nich w równym stopniu określa pełne fragmenty listy? Co trzeba dopisać do pierwszego zdania, aby nie sugerowało nieznanego przebiegu poza P? Następnie przyjmij, że zachowano wyłącznie M oraz N. Czy można wtedy stwierdzić długość bloku B? Opisz dokładnie różnicę między granicą widoczną w dwóch sąsiednich kartach a informacją o całym późniejszym segmencie.

### Stacja 4. Inny kod, inna legenda

W pozycjach 1–4 pierwsza wersja legendy określa A jako pojedyncze obramowanie, B jako podwójne. W pozycjach 5–8 użyto drugiej legendy, w której A oznacza podwójne obramowanie, B pojedyncze. Lista liter to A,A,A,A,B,B,B,B. Zapisz segmenty samych symboli. Następnie według dostarczonych legend odtwórz rodzaje obramowania po każdej stronie granicy. Czy zmiana symbolu oznacza tutaj zmianę reprezentowanej cechy? Zaproponuj krótkie wyjaśnienie dla redaktora i wskaż, jakie znaczenie miałby wynik, gdyby druga legenda nie była dostępna. Nie domyślaj się jej treści w takim wariancie.

### Stacja 5. Możliwe opisy a zakres pojęcia

Lista Z ma litery A,A,B,B,C,C,B,B,A,A. Opisz ją najpierw jako ciąg dokładnych symboli, tworząc segment dla każdej kolejnej grupy identycznych liter. Następnie w fikcyjnym zadaniu przyjęto uproszczoną legendę: A pozostaje A, a B i C opisuje się wspólną literą X, ponieważ pytanie dotyczy tylko rozróżnienia obramowania A od pozostałych. Odtwórz nową listę i jej segmenty. Czy różne wyniki oznaczają, że jeden redaktor popełnił błąd? Co traci nowa legenda? Wskaż, czy z uproszczonego zapisu można odzyskać, gdzie pierwotnie występowało C. Nie utożsamiaj dwóch opisów różnych pytań.

### Stacja 6. Odmienny wpis czy błędna karta?

W fikcyjnym archiwum zachowała się lista A,A,A,B,A,A. Obok pozycji czwartej dopisano odręcznie „sprawdzić”. Nie ma zachowanej notatki wyjaśniającej ten dopisek. Pierwszy redaktor chce skasować B jako błąd, drugi nazywa B potwierdzonym początkiem nowego sposobu pracy. Opisz, czego dowodzi oryginalna lista, a czego nie dowodzi dopisek. Zapisz dwa możliwe znaczenia B, oba zgodne z zachowanym dokumentem: prawidłowo oznaczona odmienna karta i błąd przepisywania. Jak powinien wyglądać raport bez rozstrzygania przyczyny? Dodatkowy wariant: zachowany pierwowzór potwierdza literę B. Które twierdzenie można teraz doprecyzować, a którego nadal nie można wyprowadzić?

## 📚 Źródła i materiały uzupełniające

- NIST/SEMATECH, [EDA: Run-Sequence Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/eda33p.htm), USA, EN, podręcznik instytucjonalny: różnica pomiędzy przesunięciem charakterystyki a pojedynczą odmiennością. Tylko kontekst pojęciowy, bez stosowania reguł statystycznych.
- NIST, [What are outliers in the data?](https://www.itl.nist.gov/div898/handbook/prc/section1/prc16.htm), USA, EN, charakterystyka nietypowych obserwacji. Nie wykorzystujemy opisanych metod progowych w ćwiczeniu.
- Linda Zhou, [Time Series Anomaly Detection](https://www.youtube.com/watch?v=I58aW_w1dwk), Bay Piggies, EN, 30.01.2022, region USA według organizatora; metadane zawierają terminologię odmienności i zmian. Materiał dodatkowy, tylko rozróżnienia pojęciowe, nie implementacja.
- KhanAcademyFrancophone, [Identifying outliers in a statistical series](https://www.youtube.com/watch?v=TEfQNOq6gEY), FR według kanału, 15.12.2023, region afiliacji niepotwierdzony; opis podaje CC BY-SA, odsyłamy bez kopiowania. Nie używamy reguły IQR.
- NPTEL IIT Bombay, [Components of a Time Series & Measures of Forecast Accuracy](https://www.youtube.com/watch?v=iLpf3C-XToM), Indie, metadane EN, 26.02.2024, wykład o wyróżnianiu składowych uporządkowanych zapisów; nie wykorzystujemy prognozowania.

Publiczne metadane zweryfikowano 27.12.2026; nie potwierdzono odtwarzania, napisów, dostępu regionalnego ani praw do kopiowania innych nagrań. Niczego nie skopiowano. Oryginalny diagram i animacja odnoszą się wyłącznie do fikcyjnego katalogu. [Klucz](2_3_praktyka_pojedynczy_wpis_i_segment_klucz.md) i [samosprawdzenie](2_3_praktyka_pojedynczy_wpis_i_segment_samosprawdzenie.md).