# 1.3 — Ćwiczenie formujące: nasycenie i rezerwa w kaskadzie

Odrębne, nieoceniane zadanie samodzielne do tematu [Mechanizmy regulacji hormonalnej](../1_3_mechanizmy_regulacji_hormonalnej.md). Nie zastępuje lekcji ani banku egzaminacyjnego. Wszystkie liczby, funkcje i elementy poniżej są wymyślonymi oznaczeniami kart; nie reprezentują stężeń, dawek, wyników laboratoryjnych, rzeczywistych osób, parametrów biologicznych ani procedur. Nie przeliczamy ich na takie wielkości. Interesuje nas rozumienie pojęć w zakresie matematycznych własności abstrakcyjnego przekazu.

## 🎯 Co będziesz umieć?

- Wyjaśniać, dlaczego wzmocnienie na wcześniejszym etapie i końcowy poziom odpowiedzi nie są tym samym.
- Odróżniać ograniczenie zakresu od współczynnika nachylenia odcinka liniowego.
- Rozpoznawać rezerwę w każdym z bloków, a nie tylko różnicę między aktualnym wynikiem i maksymalnym wynikiem całego modelu.
- Wykazać, że różne wewnętrzne konstrukcje mogą dawać tę samą tabelę odczytów, nawet dla wszystkich dopuszczonych wejść.
- Rozróżniać samą zgodność obserwacji z modelem od dowodu jego jedyności.

## 1. Pojęcia i granice analogii

W przekazie informacji biologicznej pojedyncze zdarzenie może uruchomić wiele zdarzeń na następnym poziomie. Łańcuch takich zdarzeń tworzy szlak sygnałowy; jego wewnętrzne komponenty mogą wzmacniać lub modyfikować informację. W dydaktyce warto odróżniać wzmocnienie od samej maksymalnej wielkości odpowiedzi. Publikacja Huang i Ferrella z 1996 r. ilustruje, że wieloetapowe przebiegi biologiczne mogą wykazywać nieliniowość nawet wtedy, gdy własności pojedynczych elementów nie nasuwają takiego samego opisu odpowiedzi całej kaskady. Nie wyprowadzamy z tej publikacji żadnego zalecenia ani nie odtwarzamy jej doświadczeń.

Model papierowy jest celowo prostszy. Wyobraź sobie dwa okienka oznaczone A i B, przez które przesuwamy liczbę umownych żetonów. Okienko A może pomnożyć liczbę wejściową przez gA, ale ma kartonik ograniczający wynik do CA. Okienko B analogicznie ma mnożnik gB i kartonik CB. Zapisujemy:

- z = min(gA × x, CA), czyli liczba po A;
- y = min(gB × z, CB), czyli liczba po B.

W ćwiczeniu min oznacza mniejszą z dwóch liczb. Wszystkie liczby są nieujemne. Zwykle użyjemy całkowitych mnożników i liczników, by sprawdzić wynik bez kalkulatora. Dla każdej karty model zaczyna się od nowa i nie ma pamięci poprzedniego wejścia, sprzężenia zwrotnego, opóźnienia ani losowego błędu. Tych ograniczeń nie należy utożsamiać z rzeczywistymi układami; model służy wyłącznie badaniu zależności logicznej.

**Rezerwa lokalna** to tutaj różnica między kartonikiem ograniczającym a aktualną liczbą żetonów danego okienka. Dla A jest to CA − z, dla B: CB − y. Są to osobne rezerwy w dwóch oddzielnych miejscach modelu. Nie sumujemy ich, bo w razie zmiany wejścia wynik A staje się wejściem B. **Rezerwa całej kaskady** odnosi się do największego możliwego wyniku końcowego, który może być mniejszy od CB, jeśli A nie jest w stanie przekazać większej liczby żetonów. Dla tego dokładnie określonego modelu maksimum wynosi M = min(gB × CA, CB), a rezerwa końcowa R = M − y.

Ważne jest rozróżnienie: przy większym gA nie musi zwiększyć się M. Współczynnik określa zachowanie na odcinku, w którym kartonik nie ogranicza aktualnej liczby; kartonik CA określa maksymalną liczbę z A. B może nadal mieć część swojej nominalnej rezerwy, ale A nie jest w stanie udostępnić jej całej w tej konstrukcji.

![Schemat dwóch okienek: wzrost, osiągnięcie kartonika A i pozostająca nominalna rezerwa B.](1_3_praktyka_nasycenie_i_rezerwa.svg)

```mermaid
flowchart LR
 X["Wejście x"] --> A["A: min(gA × x, CA)"]
 A --> Z["Liczba z"]
 Z --> B["B: min(gB × z, CB)"]
 B --> Y["Wyjście y"]
 CA["Kartonik A"] -. ogranicza .-> A
 CB["Kartonik B"] -. ogranicza .-> B
```

Alternatywa: najpierw A przekształca x i ogranicza liczbę z własnym kartonikiem; następnie B otrzymuje z, przekształca ją i ogranicza wynik y. Górna granica całego modelu zależy od obu kartoników i mnożnika B. Nominalne miejsce niewykorzystane w B nie oznacza, że model może je wszystkie wypełnić.

## 2. Rozwiązany przykład W

Dane na kartach: gA = 2, CA = 6, gB = 2, CB = 20. Liczymy z oraz y dla x równego 0, 1, 2, 3, 4 i 5. Zaczynamy od okienka A, nie od mnożenia końcowego przez 4, ponieważ mnożenie przez 4 działa wyłącznie przed ograniczeniem.

| x | z | y | Rezerwa A | Nominalna rezerwa B |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 6 | 20 |
| 1 | 2 | 4 | 4 | 16 |
| 2 | 4 | 8 | 2 | 12 |
| 3 | 6 | 12 | 0 | 8 |
| 4 | 6 | 12 | 0 | 8 |
| 5 | 6 | 12 | 0 | 8 |

Przy x równym 2 liczba y wynosi 8; rezerwa końcowa to 12 − 8 = 4. Nominalne miejsce w B to 20 − 8 = 12. Różnica jest istotna: dwanaście oznacza miejsce względem własnego kartonika B, cztery oznaczają to, ile może jeszcze wzrosnąć całe wyjście przy zachowaniu modelu. Przy x równym 4 rezerwa A wynosi zero, rezerwa B wciąż osiem, a końcowa zero. Dalsze zwiększanie x nie zmienia y, ponieważ A już przesyła najwyżej sześć.

Gdyby CA wynosiło 10 przy zachowaniu pozostałych reguł, maksymalne y wzrosłoby do 20. Gdyby zamiast tego CB wynosiło 24, maksimum pozostałoby równe 12. Te dwa kontrfakty są obliczeniami z kart, nie poradą zmieniania jakiegokolwiek rzeczywistego układu.

## 3. Stacje samodzielnej pracy

Cztery stacje zawierają po sześć zadań. Na kartce przygotuj kolumny x, z, y, rezerwa A, rezerwa B, rezerwa końcowa. Przy każdej stacji zacznij od własnych danych, nie kopiuj tabeli W jako odpowiedzi. W zadaniach z nieznanym polem zapisz zakres lub co najmniej dwa zgodne warianty, zamiast wpisywać pierwszą liczbę przychodzącą do głowy. Wyjaśnienie słowne jest równie ważne jak rachunek.

### A — Dwa różne miejsca utraty dalszego wzrostu

Karta I: gA = 3, CA = 9, gB = 2, CB = 20. Karta II: gA = 3, CA = 20, gB = 2, CB = 12. W obu kartach przed pierwszym ograniczeniem wynik końcowy rośnie o sześć na jeden krok x. Wykonaj niezależne obliczenia dla obu przypadków.

1. Oblicz z i y dla x od 0 do 5, włącznie z końcami. Zaznacz, gdzie po raz pierwszy pojawia się powtarzający się wynik i czy w tej samej chwili oba okienka muszą osiągnąć swoje kartoniki.
2. Przy x równym 4 oblicz trzy rezerwy: lokalną A, nominalną B i końcową. Wyjaśnij różne znaczenie trzech wartości.
3. Dla każdej karty ustal maksymalny wynik całego modelu przy dowolnym nieujemnym x, nie tylko maksimum w podanej tabeli. Dlaczego metoda oparta wyłącznie na CB daje błędną odpowiedź dla jednej z kart?
4. Rozważ rozszerzenie nominalnego kartonika B o cztery jednostki modelu. Oblicz nowe maksimum, nie zmieniając A. Wyjaśnij, dlaczego ta sama zmiana opisu jednego bloku może mieć różny skutek w dwóch układach.
5. Analogicznie rozszerz tylko CA o trzy względem pierwotnych wartości. Czy w obu kartach wzrośnie M? Wskaż ograniczenie, które pozostaje istotne.
6. Przygotuj krótkie porównanie kart w jednym zdaniu. Uwzględnij fakt, że obie mają ten sam początkowy mnożnik całkowity, lecz różnią się miejscem ograniczenia.

### B — Większy mnożnik, ten sam sufit

Karta III: gA = 2, CA = 8, gB = 3, CB = 30. Karta IV: gA = 4, CA = 8, gB = 3, CB = 30. Tylko jeden mnożnik jest zmieniony. Zaplanuj cztery obliczenia w taki sposób, aby rozróżnić wcześniejsze osiągnięcie ograniczenia od jego podwyższenia.

1. Oblicz z oraz y dla x równych 1, 2, 3 i 4. Zapisz osobno te wartości; nie zaokrąglaj liczb ani nie przepisuj kolumn bez sprawdzenia.
2. Oblicz M i rezerwę końcową przy x równym 1, następnie przy x równym 3. W którym przypadku różnica rezerw między kartami zniknie wcześniej?
3. Oblicz przyrost y między x równym 1 i 2, a potem między 3 i 4. Porównaj przyrosty z początkowym iloczynem gA × gB.
4. Czy większa odpowiedź przy x równym 1 dowodzi większego M? Zapisz pełny kontrprzykład z obu kart i odnieś go do stwierdzenia o wzroście mnożnika.
5. Zmień w karcie III wyłącznie gB na 4. Porównaj nowe M z poprzednim. Wytłumacz, dlaczego zmiana gB może wpływać na maksymalną wartość osiągalną, podczas gdy zmiana gA przy stałym CA nie zwiększa jej w tych kartach.
6. Sformułuj własne dwa pytania do rozpoznania właściwości układu: jedno dotyczące małych x, drugie dotyczące najwyższej możliwej wartości wyjścia. Nie używaj tych pytań do rzeczywistych pomiarów.

### C — Zgodne wyjścia, niewidoczna struktura

Karta V: gA = 2, CA = 6, gB = 3, CB = 24. Karta VI: gA = 3, CA = 9, gB = 2, CB = 18. Obydwie mają taki sam iloczyn mnożników. Tym razem interesuje nas nie tylko tabela, lecz także dowód dotyczący wszystkich nieujemnych wartości x w modelu.

1. Oblicz z i y dla x równych 0, 1, 2, 3 i 5. Porównaj kolumny pośrednie i końcowe.
2. Ustal M dla obu kart. Zapisz, czy równość M i początkowego mnożnika oznacza, że CA, CB, gA i gB muszą być jednakowe.
3. Wykaż wprost, jak z zapisu min(gA × x, CA) otrzymujemy równoważne wyrażenie dla wyniku y przy dodatnim gB. Użyj M i iloczynu mnożników. Nie zakładaj, że wszystkie funkcje można swobodnie składać tak samo.
4. Zastosuj wynik do V oraz VI. Czy obserwacja samych y dla wszystkich x rozróżni te karty, jeśli model naprawdę ma podaną postać?
5. Przy x równym 2 porównaj rezerwę A i B w obu kartach. Czy jednakowa rezerwa końcowa oznacza jednakowe rezerwy lokalne?
6. Wymyśl trzecią kartę z dodatnimi całkowitymi mnożnikami, która ma to samo końcowe wyrażenie, ale inny CA niż V i VI. Udowodnij zgodność z równaniem, nie tylko z trzema wybranymi wierszami.

### D — Niepełny odczyt i granice wnioskowania

W kopercie Z pozostała tylko karta wyniku: x równe 0, 1, 2 i 3 dają y odpowiednio 0, 5, 10 i 15. Nie ma informacji dla większych x i nie podano stanu z. Wiadomo, że stosowano dwa okienka w modelu z rozdziału 1, z dodatnimi mnożnikami całkowitymi. Nie znamy kartoników.

1. Jaki iloczyn mnożników jest zgodny z pierwszym przyrostem, jeżeli przy x równym 1 wynik nie był ograniczony? Wyjaśnij, dlaczego wniosek jest warunkowy i wskaż, co kolejne wiersze mówią o tym warunku.
2. Zaproponuj kartę z M równym 15 oraz kartę z M równym 25, której podane cztery wiersze są takie same. Dla obu podaj gA, CA, gB, CB.
3. Wyznacz wyniki y dla x równego 4 i 5 w obu zaproponowanych modelach. Oblicz ich końcowe rezerwy przy x równym 3.
4. Dodatkowy zapis mówi, że przy x równym 2 wartość z wynosiła 2. Czy wystarcza to do rozróżnienia dwóch zaproponowanych przez ciebie kart? Jeżeli nie, wyjaśnij, dlaczego dodatkowa obserwacja może informować o mnożniku, ale nie rozstrzygać całej rezerwy.
5. Narysuj tabelę z trzema kolumnami „podane”, „wyliczone warunkowo” i „nieustalone”. Umieść w niej przykładowo y przy 3, M i stan z przy 2 po dodaniu dodatkowego zapisu.
6. Zapisz końcowy wniosek o kopercie Z. Wyraźnie oddziel największą zaobserwowaną wartość od największej możliwej; wskaż, po czym można by rozpoznać, czy inna karta z tym samym odczytem istnieje.

## 4. Materiały

🧩 [H5P: mapka rezerwy kaskady](../h5p/1_3_praktyka_nasycenie_i_rezerwa.h5p) — cztery hotspoty, cztery przewijane fazy, autorski czteroklatkowy GIF 300 × 160 (1,8 s na klatkę, niezapętlony), trzy pytania i alternatywa tekstowa. Zadanie można wykonać bez animacji na podstawie tabel i opisów. Sprawdzenie statyczne, nie import do Moodle i nie test renderowania.

[Odrębny klucz z rubryką](1_3_praktyka_nasycenie_i_rezerwa_klucz.md) i [12 pytań samosprawdzenia z feedbackiem](1_3_praktyka_nasycenie_i_rezerwa_samosprawdzenie.gift). Nie są oceną ani zmianą banku.

### Źródła i materiały publiczne

- OpenStax, [Biology 2e, 9.2 Propagation of the Signal](https://openstax.org/books/biology-2e/pages/9-2-propagation-of-the-signal), EN, USA, dostęp publiczny; ogólne pojęcie kaskady i wzmocnienia.
- C.Y. Huang, J.E. Ferrell Jr., 1996, [Ultrasensitivity in the mitogen-activated protein kinase cascade](https://pubmed.ncbi.nlm.nih.gov/8816754/), PNAS, DOI 10.1073/pnas.93.19.10078, EN, USA; pierwotna praca naukowa, odsyłacz do abstraktu. Nie przenosimy jej parametrów do ćwiczenia.
- OtterBioTutor, [4-16 Cell Signaling](https://www.youtube.com/watch?v=T5imrJrMj0o), 2023-09-23, EN; według opisu rozdziały o kaskadzie i wzmocnieniu.
- Professor Dave Explains, [Receptors: Signal Transduction and Phosphorylation Cascade](https://www.youtube.com/watch?v=VatdTJka3_M), 2016-09-06, EN, USA; ogólne pojęcie przekazywania informacji.
- [Señalizacion celular: Componentes de la cascada de señalización](https://www.youtube.com/watch?v=vyMbIgGGcWA), Hector Omar Rodriguez, 2023-08-04, ES. Materiał uzupełniający do słownictwa hiszpańskiego.

Weryfikacja 27.12.2026: strony i metadane publiczne, bez odtwarzania filmów; prawa do ponownego użycia nagrań, dostępność napisów i regionalny dostęp niepotwierdzone. Wyłącznie linki, bez kopiowania grafik lub nagrań. Autorska grafika i animacja obrazują tylko umowny model.
