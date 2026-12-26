# 1.3 🧩 Praktyka formująca: kolejność znaków a liczebność w modelu informacji

Materiał samodzielny, nieoceniany, do modułu 1, temat 1.3: fizjologia funkcji neurologicznych. Wszystkie znaki, karty i reguły są fikcyjnymi modelami papierowymi. Nie reprezentują realnych neuronów, wyników, zapisów elektrofizjologicznych, stanów osób ani parametrów biologicznych. Nie wykonujemy żadnych badań, stymulacji, pomiarów, doświadczeń, analizy rzeczywistych sygnałów ani procedur; nie wnioskujemy o zdrowiu czy leczeniu. Celem jest wyłącznie rozumienie różnicy między ilością informacji zachowanej w dwóch opisach symbolicznej sekwencji.

## 🎯 Cel

Uczestnik odróżnia liczebność poszczególnych znaków od ich kolejności, a następnie od liczby typu sąsiedztw i jawnej pozycji. Potrafi skonstruować dwa odmienne układy, które mają ten sam histogram, odczytać ograniczenia skróconego opisu, zrekonstruować możliwe sekwencje przy prostych regułach i wskazać, gdy rozwiązanie nie jest jedyne. Uczy się, że niepełna reprezentacja informacji wymaga ograniczonego wniosku. Nie tworzy modelu rzeczywistej czynności układu nerwowego.

## 📖 Teoria

W naukach podstawowych opisuje się przekazywanie i przetwarzanie informacji przez układ nerwowy. Jednym z pytań badawczych jest to, które cechy zapisanej aktywności mają znaczenie dla określonej funkcji. W literaturze neurofizjologicznej rozróżnia się między innymi opisy ilościowe aktywności i opisy uwzględniające względną kolejność lub czas zdarzeń. Istnienie uporządkowanego ciągu nie dowodzi jednak samo przez się, że konkretny biologiczny odbiorca wykorzystuje dany porządek; trzeba odróżnić reprezentację analizowaną przez badacza od rzeczywistego mechanizmu. W tym materiale przechodzimy wyłącznie do **oderwanej od biologii analogii papierowych znaków**, aby ćwiczyć właśnie ograniczenie wnioskowania.

Zbiór kart o znakach A i B ułożonych w rzędzie możemy opisać na kilka sposobów. Pierwszy zapis to uporządkowana sekwencja, np. A-B-B-A. Drugi to histogram, czyli liczebność znaków: A=2, B=2. Trzeci to zbiór sąsiednich par uporządkowanych: AB, BB, BA. Jeśli liczymy wszystkie wystąpienia par, uwzględniamy także ich powtórzenia. Te opisy nie są równoważne. Histogram informuje o identyczności liczebności, ale nie odtwarza kolejności. Liczebność sąsiedztw zachowuje lokalną relację, jednak sama nie zawsze odtwarza początek, koniec czy wszystkie pozycje całego rzędu. Podajemy więc wprost, jakiego rodzaju informację zachowano.

| Zapis | Co przechowuje | Czego sam nie rozstrzyga |
|---|---|---|
| sekwencja A-B-B-A | znaki na wszystkich czterech pozycjach | fizycznego czasu i mechanizmu |
| histogram A=2, B=2 | liczby znaków | ich porządku |
| pary AB, BB, BA | sąsiedztwa w zadanej konwencji | nie zawsze całej kolejności |
| pierwszy=A, ostatni=A | pozycje brzegowe | zawartości środka bez dalszych danych |

W naszych zadaniach pozycja to miejsce na kartce, ponumerowane od lewej. Nie są to sekundy, częstości, amplitudy, wielkości fizjologiczne ani próbki realnych sygnałów. Nie wprowadzamy sztucznego czasu. Dwie kolejne pozycje są sąsiednie w zapisanej kolejności, ale nie ustalamy odległości czasowej. W rzędzie o długości n jest n−1 sąsiednich par, jeżeli liczymy zwykłą listę bez połączenia końca z początkiem. Jeżeli umawiamy się na okrąg, pojawia się jeszcze jedna para. Zmiana konwencji zmienia opis, dlatego trzeba ją jawnie zaznaczyć.

## 🗺️ Diagram i materiały

[Autorska infografika SVG](1_3_praktyka_kolejnosc_i_sasiedztwo.svg) • [Oryginalna animacja GIF czterech faz](1_3_praktyka_kolejnosc_i_sasiedztwo.gif) • [Klucz do ćwiczeń](1_3_praktyka_kolejnosc_i_sasiedztwo_klucz.md) • [Samosprawdzenie GIFT – odczyt tekstowy, bez importu](1_3_praktyka_kolejnosc_i_sasiedztwo_samosprawdzenie.gift).

```mermaid
flowchart TD
 S["Sekwencja A A B B"] --> H["Histogram A 2, B 2"]
 S --> P["Pary AA, AB, BB"]
 T["Sekwencja A B A B"] --> H
 T --> Q["Pary AB, BA, AB"]
```

Alternatywa: oba rzędy zawierają po dwie litery A i B. Pierwszy ma pary AA, AB, BB, drugi AB, BA, AB. Histogramy są identyczne, ale porządek i sąsiedztwa różnią się. Animacja GIF odsłania cztery pola w jednym czterosekundowym przebiegu, bez pętli. Nie wymaga oglądania, jest dostępny pełny statyczny opis. Nie zbudowano pakietu H5P, ponieważ nie ma zgodnego lokalnego wzorca w tym kursie. Na końcu znajduje się wyraźnie nieoperacyjna specyfikacja przyszłej prezentacji.

## ✍️ Przykład rozwiązany W: ten sam histogram, odmienne pary

Ułóż cztery papierowe karty w dwóch rzędach R1=A,A,B,B oraz R2=A,B,A,B. Krok pierwszy: nazwij użyty opis. W obu przypadkach sekwencja ma cztery pozycje, A występuje dwa razy i B dwa razy. Uczestnik, który otrzymał tylko te dwie liczebności, nie może na ich podstawie wybrać między R1 i R2.

Krok drugi: zapisz trzy sąsiednie pary w każdym rzędzie. W R1 otrzymujemy AA, AB, BB, w R2 AB, BA, AB. Możemy zachować histogram par:

| rząd | AA | AB | BA | BB | razem |
|---|---:|---:|---:|---:|---:|
| R1 | 1 | 1 | 0 | 1 | 3 |
| R2 | 0 | 2 | 1 | 0 | 3 |

Zatem histogram par rozróżnia te dwa układy. Nie przesądzamy jednak, że rozróżni każde możliwe uporządkowanie. Przykład: A,B,A oraz B,A,B mają po jednej parze AB i BA, lecz różnią się pierwszym i ostatnim znakiem i histogramem pojedynczych liter. To inne pytanie niż samo zliczenie par. Jeżeli znamy wszystkie liczebności i znaki brzegowe, pewne układy mogą nadal pozostawać niejednoznaczne; zadanie F pokaże taki przykład. W modelu nie przypisujemy większej wartości któremukolwiek uporządkowaniu.

## 🔎 Sześć zadań samodzielnych

### A. Równy histogram

Porównaj papierowe rzędy K1=A,A,A,B,B,B, K2=A,B,A,B,A,B i K3=B,B,A,A,B,A. Policz A i B w każdym. Następnie zapisz pięć sąsiednich par, licząc powtórzenia. Porównaj liczebność par AA, AB, BA, BB. Wskaż, które dwa rzędy rozpoczynają się tym samym znakiem, czy odpowiadają sobie wszystkie pozycje, i czy histogram może odróżnić dowolne dwa rzędy. Ułóż zdanie ograniczające wniosek do danej własności opisu. Nie przypisuj symbolom funkcji neurologicznych.

### B. Minimalny dodatkowy opis

Otrzymujesz dwa rzędy M=A,B,B,A oraz N=B,A,A,B. Histogram jest taki sam. Policz pary, zidentyfikuj znaki brzegowe i wybierz jedną dodatkową informację, która wystarcza do rozróżnienia tych dwóch konkretnych kandydatów. Czy pierwszy znak wystarczyłby zawsze do zrekonstruowania dowolnego rzędu o długości cztery i histogramie A2/B2? Podaj równoważny kontrprzykład: dwa takie rzędy z tym samym pierwszym znakiem, ale inną kolejnością. Wyjaśnij różnicę między odróżnieniem dwóch określonych możliwości i pełnym odtworzeniem wszystkich możliwych układów.

### C. Brak pozycji nie jest znakiem

Karta P zawiera pięć pól: A, B, ?, A, B. Znak zapytania oznacza brak zapisu; dozwolone symbole w hipotetycznym pełnym rzędzie to A lub B. Napisz oba możliwe ukończenia rzędu. Oblicz histogram i pary każdego z nich. Następnie wskaż, które sąsiedztwa są znane bez wypełniania brakującej pozycji, a które pozostają nieustalone. Nie zastępuj nieznanej pozycji arbitralnym znakiem. Czy wiemy, jaki znak występował najczęściej? Czy możemy przynajmniej ustalić liczbę znanych par AB? Rozróżnij stwierdzenie „w dwóch miejscach na pewno AB” od „w całej sekwencji dokładnie dwa AB”.

### D. Konwencja otwarta i zamknięta

Rząd Q ma znaki A,A,B,A,B. Policz pary w konwencji otwartej. Następnie załóż na czysto fikcyjnej kartce, że koniec i początek są połączone w okrąg. Dopisz tylko nową parę i przelicz histogramy par. Czy liczba znaków w obu wersjach pozostaje identyczna? Czy liczba par jest taka sama? Napisz dwa podpisy pod rysunkiem zawierające nazwę zastosowanej konwencji. Jeżeli inny uczestnik podał pięć par, nie uznawaj od razu jego wyniku za błędny, tylko ustal, jak rozumiał zamknięcie rzędu.

### E. Zmiana kolejności bez zmiany zawartości

Rząd V1=A,A,B,B,A,B. Redaktor V2 zamienił miejscami pola 2 i 3. Wypisz nową sekwencję, wskaż dokładnie, które pozycje zmieniły znak. Zlicz pary przed i po zmianie. Porównaj, czy histogram pojedynczych liter się zmienił. Zastanów się, jak skorygować protokół, który zawiera wyłącznie informację „liczebności bez zmian” i zgodnie z celem ma także pozwalać odtworzyć właściwy porządek. Nie nadpisuj pierwotnego rzędu; oznacz go V1 i pokaż obok V2.

### F. Własny kontrprzykład z tymi samymi parami

Zbuduj dwa różne rzędy długości sześć, każdy zaczynający i kończący się literą A, z A=3 i B=3. W obu ma wystąpić taka sama liczba każdej uporządkowanej pary AA, AB, BA, BB. Możesz przesuwać papierowe karty bez zmiany ich liczebności, zapisując kolejne propozycje, ale nie stosuj żadnego oprogramowania. Zapisz poprawne dwa kontrprzykłady lub wyjaśnij, które warunki pozostają trudne do spełnienia. Po rozwiązaniu omów z partnerem, które informacje zachowane w obu opisach nadal nie wystarczają do odtworzenia całej kolejności. Zastanów się, czy podanie jednej konkretnej pozycji może rozróżnić te dwa wybrane rzędy. Nie twierdź, że jedna dodatkowa pozycja zawsze wystarcza dla dowolnej sekwencji.

## 🎬 H5P – NIEOPERACYJNA SPECYFIKACJA

W fizycznym drzewie tego kursu brak zweryfikowanego zgodnego lokalnego pakietu bogatego H5P. Nie tworzono pakietu ani nie importowano go. Oryginalne zasoby SVG i GIF są oddzielne od przyszłej prezentacji.

| Ekran | Działanie | Feedback / odsłonięcie |
|---|---|---|
| 1 | odczytaj R1 i R2 | pokaż pełne rzędy, pozycje nie są czasem |
| 2 | wpisz liczebność A i B | odsłoń histogram, oba identyczne |
| 3 | wybierz histogram par | odsłoń AA, AB, BB i AB, BA, AB, porównaj |
| 4 | rozpoznaj, czego skrócony zapis nie przechowuje | pokaż różne sekwencje o tej samej liczebności |
| 5 | odpowiedz, czy para i pierwszy znak wystarczą zawsze | feedback: nie, zadanie F daje kontrprzykład; sformułuj ograniczenie |

Proponowana prezentacja: cztery przyciski odsłaniające kolejne warstwy diagramu, piąta karta z pytaniem i wyjaśnieniem, statyczna wersja z pełnymi danymi i kluczem. Nawigacja klawiaturą i wyraźne „dalej”, „wstecz”; żaden wniosek nie zależy od koloru ani ruchu. Bez dźwięku, migotania, limitu czasu czy automatycznego wymuszania animacji. Załączony GIF jest zasobem samodzielnym, cztery fazy, nie animacją uruchomionego H5P.

## 📚 Źródła i multimedia

- [OpenStax, Anatomy and Physiology, 12.1 Basic Structure and Function of the Nervous System](https://openstax.org/books/anatomy-and-physiology/pages/12-1-basic-structure-and-function-of-the-nervous-system), EN, wydanie podręcznikowe; ogólny kontekst funkcji informacyjnej.
- [Temporal Coding in Olfaction, NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/sites/books/NBK55968/), EN, rozdział 2009, rozróżnienie opisu czasowego i ilościowego; nie odtwarzamy doświadczeń.
- [Harvard Online, Excitation and inhibition of neurons](https://www.youtube.com/watch?v=EVMbro2wblU), EN, 19.04.2017, film wprowadzający o komunikacji komórkowej.
- [Neuroscientifically Challenged, 10-Minute Neuroscience: Neurons](https://www.youtube.com/watch?v=5p9ucgRDie8), EN, 14.05.2023, film edukacyjny o podstawowych pojęciach.
- [MIT OpenCourseWare, Introduction to Visual Neuroscience, Leyla Isik](https://ocw.mit.edu/courses/res-9-003-brains-minds-and-machines-summer-course-summer-2015/resources/tutorial-1-leyla-isik-introduction-to-visual-neuroscience/), EN, 2015, wykład, tylko kontekst pojęciowy.
- [MIT OpenCourseWare, Computational Roles of Neural Feedback, Gabriel Kreiman](https://ocw.mit.edu/courses/res-9-003-brains-minds-and-machines-summer-course-summer-2015/resources/lecture-1-1/), EN, 2015, wykład o koncepcjach przekazywania informacji; nie wykonuj doświadczeń.

Publiczne adresy i metadane zweryfikowano 26.12.2026, nie odtwarzano nagrań, nie kopiowano treści ani nie potwierdzono indywidualnych licencji. Brak potwierdzonych trafnych źródeł PL/CZ/SK/RU/ZH/JA oznacza pominięcie. Grafiki i animacja są autorskie. Recenzja dydaktyczna i sprawdzenie renderu Moodle pozostają odrębnymi zadaniami.
