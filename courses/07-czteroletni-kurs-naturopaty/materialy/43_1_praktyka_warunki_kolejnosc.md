# 43.1 — Ćwiczenie formujące: składniki zadania, warunki wspólne i kolejność możliwa

**Czteroletni kurs naturopaty, semestr IV, moduł 43: kinezyterapia — ćwiczenia miejscowe złożone, analiza zadania i koordynacja.** Ten materiał rozwija wyłącznie logiczną umiejętność analizy złożonego zadania. Nie zawiera ćwiczeń ruchowych, technik pracy z ciałem, instrukcji terapii, diagnostyki, fizjologicznych parametrów lub danych osób. Wszystkie przykłady to fikcyjne kartki pracowni edukacyjnej i organizacja abstrakcyjnych czynności na papierze. Nie jest to plan kinezyterapii ani kwalifikacja do jakiejkolwiek aktywności. Nieoceniane samodzielne ćwiczenie, orientacyjnie 60–80 min. Wymaga recenzji dydaktycznej przed wykorzystaniem w kursie.

## 🎯 Analiza zadania złożonego bez wykonywania go

Złożone zadanie składa się z elementów, ale sama lista elementów nie zawsze mówi, w jakiej kolejności można je wykonywać i które z nich muszą wystąpić razem. To rozróżnienie jest istotne w nauce wstępnej analizy zadania i koordynacji. W rzeczywistej pracy specjalisty znaczenie mogą mieć kontekst, możliwości oraz bezpieczeństwo osoby, czego nasz model nie obejmuje. Dlatego nie wolno przenosić wyniku z papierowej planszy na działanie z człowiekiem. Uczymy się wyłącznie konstruowania i czytania prostych warunków logicznych w przygotowaniu fikcyjnego materiału szkolnego.

Literatura dotycząca porządkowania zadań, w tym *Mathematics for Computer Science* MIT OCW oraz rozdział OpenStax o zarządzaniu projektami, rozróżnia czas i następstwo elementów. Tutaj cel jest odmienny od mierzenia czasu czy sprawdzania trafności wykonania: badamy, czy istnieje dopuszczalny porządek zadań i jaki dokładnie warunek jest spełniony. Możemy mieć dwa różne, poprawne porządki, jeżeli część zadań nie ma wzajemnej zależności. Nie trzeba wybierać jednego tylko dlatego, że pojawił się pierwszy w instrukcji.

| Pole | Pytanie | Przykład |
|---|---|---|
| P — poprzednik | Co musi nastąpić przed elementem? | A przed B |
| W — wspólny warunek | Czy potrzebne są wszystkie, czy przynajmniej jedno z pewnych potwierdzeń? | A i B lub A albo B |
| K — kolejność | Czy konkretna lista respektuje zależności? | A,B,C oraz B,A,C mogą być poprawne |
| D — dowód | Czy mamy potwierdzenie zakończenia, czy tylko zamiar? | stan zaplanowane ≠ stan zakończone |

W grafie zależności przyjmujemy A→B jako zapis, że A musi być zakończone przed rozpoczęciem B. To nie jest schemat przemieszczania żadnej rzeczy ani model anatomiczny. Zapis warunku „A i B” oznacza, że oba muszą być potwierdzone. „A lub B” w zadaniach oznacza alternatywę nierozłączną, czyli co najmniej jedno z nich. „Dokładnie jedno” to odmienny warunek: jedno, ale nie oba. Nie zamieniaj tych sformułowań. Jeśli autor użył niejasnego słowa „lub” bez definicji, zachowujemy tę niepewność i prosimy o doprecyzowanie.

Do kontroli warunku możemy użyć czterech stanów: potwierdzone, niepotwierdzone zakończenie, niewiadome oraz jawnie niespełnione. Stan zaplanowany lub rozpoczęty nie jest końcowym potwierdzeniem. W zadaniach nie interpretujemy braku potwierdzenia jako braku możliwości wykonania. To jedynie granica wiedzy z papierowej karty.

![P/W/K/D — poprzednik, wspólny warunek, kolejność i dowód](../assets/43_1_praktyka_mapa_zaleznosci.svg)

[H5P: cztery pola zależności](../h5p/43_1_praktyka_mapa_zaleznosci.h5p) — cztery hotspoty, cztery fazy nawigacji z autorską animacją jednokrotną oraz trzy pytania z feedbackiem. Dostępny bez animacji odpowiednik stanowią tabela, przykład i klucz. Pakiet zapisano oraz sprawdzono statycznie, nie potwierdzono renderu ani importu do Moodle.

## ✍️ Przykład rozwiązany: projekt papierowego plakatu

W fikcyjnej pracowni przygotowano cztery części projektu: A — tytuł, B — legenda, C — połączenie obu na planszy, D — podpis wersji. C wymaga zakończenia A i B. D wymaga ukończonego C. Nie ma narzuconej kolejności między A a B. Wszystkie czynności są symbolami fikcyjnych zadań dokumentacyjnych, nie faktyczną pracą ruchową lub rehabilitacyjną.

```mermaid
flowchart TD
 A[A — tytuł] --> C[C — plansza]
 B[B — legenda] --> C
 C --> D[D — podpis wersji]
```

Alternatywa: najpierw potrzebne są A i B w dowolnej kolejności; po potwierdzeniu obydwu można w naszym modelu wykonać C, a potem D. Strzałki oznaczają relacje poprzedzania, nie polecenia dotyczące osoby.

Lista A,B,C,D jest dopuszczalna. Lista B,A,C,D także jest dopuszczalna, ponieważ A i B są od siebie niezależne. Lista A,C,B,D jest niedopuszczalna według przyjętej umowy: C występuje przed B. Nie chodzi o to, że każdy plakat musi powstawać w tej kolejności; chodzi o spójność z warunkami podanymi w konkretnym zadaniu.

Jeżeli stan kart to A potwierdzone, B zaplanowane, C niepotwierdzone, D nie rozpoczęto, nie wolno napisać, że warunek C jest spełniony. Sam plan B nie daje takiej informacji. Jeśli następnie pojawi się potwierdzenie B, warunek logiczny rozpoczęcia C jest spełniony w modelu. Nie jest to jeszcze potwierdzenie ukończenia C. Potrzebny będzie odrębny zapis. To właśnie różnica między gotowością wynikającą z zależności a faktycznie dokonanym działaniem.

Możemy rozpatrzyć inny fikcyjny wariant: C ma dwa alternatywne szablony, z których wystarczy jeden zatwierdzony. Warunek byłby wtedy A lub B, a nie A i B. Jeśli A potwierdzone, B nie, warunek alternatywny jest spełniony, a wspólny nie. Po potwierdzeniu obu warunek alternatywny nadal jest spełniony, ale „dokładnie jeden” już nie. Nie wystarczy narysować dwóch strzałek. Obok należy dopisać, jaka logika łączy warunki. To dwa niezależne modele, nie zmiana warunków bez upoważnienia.

## 🧩 Pięć stanowisk papierowych

### 1. Sprawdź dozwolone kolejności

Pracownia ma sześć symbolicznych kart A–F. Warunki: A→C, B→C, C→E, B→D, D→F, E→F. Autor określa wszystkie połączenia jako konieczne, czyli F wymaga D oraz E. Nie ma dodatkowych zależności.

| lista | kolejność |
|---|---|
| L1 | A,B,C,D,E,F |
| L2 | B,D,A,C,E,F |
| L3 | A,C,B,D,E,F |
| L4 | B,A,C,E,F,D |
| L5 | B,A,D,C,E,F |

Dla każdej listy zapisz „zgodna” lub „niezgodna” z warunkami i wskaż pierwszą naruszoną zależność, jeśli istnieje. Nie wybieraj poprawnej kolejności tylko dlatego, że jest alfabetyczna. Wypisz wszystkie bezpośrednie poprzedniki F, następnie poprzedniki pośrednie. Czy A jest bezpośrednim poprzednikiem F? Czy może mimo to być potrzebne wcześniej? Zaproponuj jeszcze jedną inną poprawną kolejność, której nie ma w tabeli.

Narysuj swój graf na papierze, a następnie spróbuj zamienić pozycje graficzne A i B bez zmiany strzałek. Czy nasze decyzje o L1–L5 ulegną zmianie? Uzasadnij, odnosząc się do źródłowej listy, nie wyglądu.

### 2. Wszystkie, co najmniej jedno, dokładnie jedno

W fikcyjnym modelu wybór materiału do plakatu może mieć trzy odmienne umowy. W1 wymaga potwierdzonych dokumentów X i Y. W2 wymaga X lub Y (co najmniej jednego). W3 wymaga dokładnie jednego z X i Y; oba naraz są niespójne z umową. Wszystkie to warunki papierowego projektu, nie warunki medyczne.

| przypadek | X potwierdzony | Y potwierdzony |
|---|---|---|
| P1 | nie | nie |
| P2 | tak | nie |
| P3 | nie | tak |
| P4 | tak | tak |

Sporządź tabelę czterech wierszy i trzech warunków, wpisując tak/nie. Ile z czterech przypadków spełnia W1, ile W2, ile W3? Czy W2 i W3 mogą dać identyczną liczbę spełnionych warunków dla ograniczonej części tych danych, mimo że ich definicje są różne? Sprawdź to na P1–P3 i porównaj z pełną tabelą. Który przypadek pozwala je odróżnić?

Następnie w karcie P5 nie ma informacji o Y, natomiast X jest potwierdzone. Opisz, które wnioski są rozstrzygalne, a które pozostają warunkowe. Nie wstawiaj automatycznie „nie” w miejsce niewiadomego. Zadaj autorowi pytanie, które wyjaśni brakujące pole bez narzucania odpowiedzi. Porównaj sytuację P5 z P2, która ma jawny zapis „nie”.

### 3. Zależność i dowód ukończenia to dwie rzeczy

Pracownia korzysta z sześciu kart dokumentacyjnych: R1, R2, R3, R4, R5, R6. W każdym wierszu przedstawiono osobne zadanie; warunek dotyczy poprzedników, a własny stan dotyczy zapisanej informacji o danym zadaniu.

| zadanie | konieczne poprzedniki | własny stan |
|---|---|---|
| R1 | brak | zakończone, potwierdzone |
| R2 | brak | zaplanowane |
| R3 | R1 i R2 | rozpoczęte |
| R4 | R1 | zakończone, potwierdzone |
| R5 | R3 | brak informacji |
| R6 | R4 i R5 | zaplanowane |

Wypisz wszystkie zadania, których warunki poprzedzania są potwierdzone, i oddzielnie wszystkie z potwierdzonym zakończeniem. Czy lista jest identyczna? Zidentyfikuj niespójność w notatce o R3: odnotowano rozpoczęcie, ale R2 jeszcze tylko zaplanowano. Nie zakładaj, że zapis o R3 jest kłamstwem. Możliwe jest nieuzupełnienie stanu R2 albo odstąpienie od przyjętej umowy; potrzebna jest informacja wyjaśniająca.

Wyobraź sobie nową wersję: potwierdzono R2, R3 nadal ma stan rozpoczęte, a pozostałe karty niezmienione. Ponownie wypisz zadania spełniające warunki poprzedzania oraz zakończone. Czy R5 stało się gotowe? Czy R6? Własnymi słowami opisz, dlaczego samo potwierdzenie R2 nie spełnia automatycznie wszystkich kolejnych warunków w łańcuchu.

### 4. Jedna liczba, różne brakujące karty

W dwóch niezależnych fikcyjnych pakietach X i Y występują te same cztery warunki: C wymaga A i B, D wymaga C, E wymaga B, F wymaga D i E. Stan potwierdzenia wszystkich kart źródłowych jest następujący:

| karta | pakiet X | pakiet Y |
|---|---|---|
| A | tak | tak |
| B | tak | nie |
| C | nie | tak |
| D | tak | tak |
| E | nie | nie |
| F | nie | nie |

Oblicz liczbę potwierdzonych kart w każdym pakiecie. Następnie dla każdego opisz gotowość warunków C,D,E,F. Czy identyczny wynik liczbowy potwierdzeń oznacza, że oba pakiety mają te same możliwości dalszych etapów? Które potwierdzone karty budzą pytanie o sprzeczność z zapisanymi poprzednikami? Odróżnij kartę, która jest gotowa do wykonania, od tej, która ma potwierdzone zakończenie mimo braku wcześniejszego potwierdzenia poprzednika.

W X uzupełnij potwierdzenie C, lecz zachowaj resztę. W Y uzupełnij potwierdzenie B, lecz resztę zachowaj. Porównaj gotowość C,D,E,F w obu nowych wersjach. Czy liczba gotowych warunków po uzupełnieniu jest identyczna? Jeżeli tak, wskaż listy warunków, aby sprawdzić, czy ukrywają różnicę. Pamiętaj, że badamy formalne potwierdzenia kart, nie jakość wykonania czynności.

### 5. Zablokowany cykl i niejasna alternatywa

Zespół fikcyjnej wystawy przekazał trzy wersje umowy. Z1: A→B, B→C, C→A, C→D. Z2: A→B, B→C, C→D (relacja C→A została jawnie wycofana przez autora projektu). Z3: A→B, A→C, zapis „B lub C przed D” bez określenia, czy chodzi o co najmniej jedno czy dokładnie jedno.

W Z1 wypisz cykl i wyjaśnij, dlaczego nie istnieje dopuszczalna kolejność pełnej listy. Nie usuwaj dowolnej strzałki na własną rękę. W Z2 podaj zgodną kolejność. W Z3 zaproponuj dwie interpretacje warunku D, a następnie rozważ stan B i C potwierdzone. W której interpretacji D może według umowy przejść do następnego statusu? Czy samo spełnienie warunku dowodzi, że D ukończono? Napisz krótki komunikat do autora fikcyjnych kart, który wskazuje niejasność bez przypisywania winy.

Na zakończenie zaprojektuj własny zestaw pięciu kart z przynajmniej jedną parą niezależnych poprzedników. Narysuj graf, podaj dwie dopuszczalne kolejności i jedną celowo niezgodną, a partnerowi lub samemu sobie daj wyłącznie listę relacji do sprawdzenia. Porównaj wynik z kluczem. W tej praktyce nie odgrywa się żadnej czynności ruchowej.

## 🔗 Źródła i multimedia

- [MIT OpenCourseWare — Mathematics for Computer Science, Directed Acyclic Graphs & Scheduling](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf#page=342), EN, rozdział 9.5, zależności poprzedzania w abstrakcyjnym modelu.
- [OpenStax — Foundations of Information Systems, 9.2 Setting Up and Managing Projects for Success](https://openstax.org/books/foundations-information-systems/pages/9-2-setting-up-and-managing-projects-for-success), EN, kontekst rozróżnienia kolejności, ograniczeń i planowania.
- [MIT OpenCourseWare — Lecture 14: Digraphs and DAGs](https://www.youtube.com/watch?v=E33i67e_X9Q), Erik Demaine, 22.07.2025, EN; opis CC BY-NC-SA, tylko link.
- [Universitat Politècnica de València — The network of precedence](https://www.youtube.com/watch?v=M88o6rqeirE), Víctor Yepes Piqueras, 28.11.2011, opis EN, kanał hiszpański, język audio niepotwierdzony.
- [Universitat Politècnica de València — Calculating a precedence network](https://www.youtube.com/watch?v=3wuBct63HhI), Víctor Yepes Piqueras, 28.11.2011, opis EN, kanał hiszpański, język audio niepotwierdzony. Oba filmy UPV są częściami tego samego kursu, nie niezależnymi źródłami.

Metadane odnośników sprawdzono 26.12.2026. Nie potwierdzono odtworzenia, kompletności napisów ani licencji do ponownego użycia nagrań UPV; podano tylko publiczne linki. Nie używano kadrów i dźwięku, wszystkie grafiki niniejsze są autorskie. Źródła służą wyłącznie do nauki rozumienia abstrakcyjnych zależności, nie praktycznego postępowania z człowiekiem. Zdjęcia i wideo nie są potrzebne do wykonania ćwiczenia.

Po samodzielnej pracy przejdź do [klucza](43_1_praktyka_warunki_kolejnosc_klucz.md) i [samotestu](43_1_praktyka_warunki_kolejnosc_samotest.md). Brak ocen, punktów i progu zaliczenia.
