# 74.1 — Ćwiczenie formujące: łączenie opisów i warunek wspólnego obiektu

Nieoceniane samodzielne zadanie do [Obserwacji uczestnictwa, dostosowania otoczenia i oceny dowodów](../74_1_integracja_sensoryczna_i_terapia_neurorozwojowa.md), czteroletni kurs naturopaty, semestr VI. Zadanie analizuje fikcyjne opisy papierowych symboli. Nie jest próbą sensoryczną, oceną rozwoju, badaniem osoby ani instrukcją terapii. Nie prezentujemy bodźców, nie mierzymy reakcji, nie wykonujemy żadnych manewrów ani nie zbieramy danych. Wartości są wyłącznie umownymi liczbami w modelu rachunkowym.

## 🎯 Cel i organizacja

Uczestnik potrafi odróżnić precyzję źródła od tożsamości opisywanego obiektu, wyjaśnić znaczenie wag zależnych od niepewności, rozpoznać, kiedy warunkowe połączenie dwóch opisów jest matematycznie zasadne, a kiedy należy zostawić je osobno. Umie uwzględnić wspólną składową błędu i rozróżnić wartość przypisaną hipotezie od ustalonego faktu. W szczególności nie wyprowadza z modelu wniosku o zdolnościach osoby czy skuteczności terapii.

Przygotuj tylko kartkę z tabelami i kalkulator opcjonalnie. Cztery stacje zawierają po sześć zadań, osobny klucz i krótką samoocenę. Nie ma punktów, kryteriów diagnostycznych ani progów. Jeśli nie korzystasz z diagramów, możesz wykonać całość w formie tekstowej. Nie odtwarzaj doświadczeń opisanych w źródłach.

## 1. Teoria w granicach neutralnego modelu

Badania nad integracją wielozmysłową rozróżniają problem oszacowania cechy obiektu z wielu informacji oraz problem ustalenia, czy te informacje w ogóle odnoszą się do tego samego obiektu. Ernst i Banks (2002) badali łączenie wskazówek wzrokowych i dotykowych w określonym zadaniu eksperymentalnym i porównali je z modelem ważenia zależnego od wariancji. Körding i współautorzy (2007) opisali model wnioskowania o wspólnej lub odrębnej przyczynie wskazówek. Są to badania podstawowe nad percepcją, a nie dowód skuteczności dowolnej interwencji nazywanej integracją sensoryczną. Nie przenosimy wyników na osoby, grupy rozwojowe czy konkretne terapie.

W ćwiczeniu używamy wyłącznie dwóch umownych opisów liczbowych X i Y pochodzących z fikcyjnych kart wykazu symboli. Opis X może wskazywać wartość 10, opis Y wartość 14. Czy powinniśmy otrzymać wspólne oszacowanie 12? Odpowiedź zależy od założenia, że obie wartości dotyczą tej samej cechy tego samego symbolu, mają zgodną skalę i odpowiednią charakterystykę niepewności. Jeżeli X opisuje symbol A, Y symbol B, uśrednianie nie tworzy automatycznie opisu żadnego z nich.

W pierwszym, celowo uproszczonym modelu zakładamy niezależne, nieobciążone oszacowania tej samej cechy ze znanymi dodatnimi wariancjami v_X i v_Y. Definiujemy precyzję p_X=1/v_X i p_Y=1/v_Y. Wagi wynoszą w_X=p_X/(p_X+p_Y), w_Y=p_Y/(p_X+p_Y), a połączone oszacowanie F=w_X·X+w_Y·Y. W ramach tych założeń wariancja połączenia wynosi 1/(p_X+p_Y). Mniejsza wariancja odpowiada większej wadze, ale nie dowodzi prawdziwości opisu, wspólnej tożsamości obiektu ani poprawności skali. Nie obliczamy wag z intuicyjnej opinii o konkretnych zmysłach; każda wartość v jest jawnie zadana w karcie.

W drugim wariancie nie łączymy opisów, lecz przechowujemy dwa oddzielne wpisy X i Y. Jeśli nie wiemy, czy obiekt jest wspólny, możemy pokazać oba warunkowe wyniki. W niektórych zadaniach podamy dodatkowo umowną wagę q hipotezy wspólnej. Wyłącznie jako decyzję w modelu papierowym definiujemy wynik dla cechy X: M_X=qF+(1−q)X. Dla q=0 zachowujemy oszacowanie X, dla q=1 używamy F. To nie jest pełna rekonstrukcja publikowanego modelu bayesowskiego. Nie wyznaczamy q z rzeczywistych zachowań, nie ustalamy progów ani nie twierdzimy, że układ nerwowy zawsze realizuje tę samą strategię. q jest podane, nie oszacowane.

| Pole | Znaczenie |
|---|---|
| X, Y | Opisy liczbowe papierowego symbolu |
| v_X, v_Y | Zadane wariancje opisu, dodatnie |
| w_X, w_Y | Wagi przy wspólnym obiekcie w uproszczonym modelu |
| F | Warunkowe wspólne oszacowanie |
| q | Zadana waga hipotezy wspólnej, nie pomiar |
| ? | Informacja nieznana |

![Mapa czterech faz: dwa opisy, tożsamość obiektu, wagi i wspólny albo oddzielny wynik.](74_1_praktyka_fuzja_i_rozdzielenie.svg)

```mermaid
flowchart TD
 X[Opis X] --> Q{Wspólny obiekt i skala?}
 Y[Opis Y] --> Q
 Q -->|tak w modelu| W[Sprawdź założenia wariancji]
 W --> F[Oblicz warunkowe F]
 Q -->|odrębne| O[Zachowaj X i Y osobno]
 Q -->|nieustalone| H[Pokaż oba warianty]
 F --> H
 O --> H
```

Alternatywa: najpierw ustala się, czy opisy odnoszą się do jednej cechy i tożsamości. Jeśli tak i spełniono założenia, można wyznaczyć modelowe wagi i F. Jeśli nie, oddzielne opisy się zachowuje. W razie niewiedzy obie interpretacje pozostają warunkowe.

## 2. Rozwiązany przykład W

Karty X i Y opisują tę samą liczbę przypisaną fikcyjnemu znakowi A w jednej skali. X=10, Y=14, v_X=1, v_Y=4. Precyzje wynoszą 1 i 1/4. Wagi to 1/(1+1/4)=0,8 oraz (1/4)/(1+1/4)=0,2. F=0,8·10+0,2·14=10,8. Wariancja 1/(1+1/4)=0,8. W modelu wspólnym oszacowanie leży bliżej bardziej precyzyjnego X. Nie jest to dowód, że X jest prawdziwsze: założono nieobciążoność i niezależność. Gdyby Y opisywało inny symbol, liczba 10,8 nie miałaby tego samego znaczenia.

Jeżeli założona w karcie waga hipotezy wspólnej wynosi q=1/2, M_X=0,5·10,8+0,5·10=10,4. Nie oznacza to, że symbol ma dokładnie 10,4 albo że wspólna hipoteza została udowodniona. To warunkowy wynik przy zadanej q. Przy q=0 wynik M_X pozostaje 10, przy q=1 równy jest 10,8. Należy zachować wynik X, F i q jako osobne pola, aby było widać wpływ przyjętego modelu. 

## 3. Stacja A — precyzja i warunkowa fuzja

Trzy fikcyjne karty opisują ten sam symbol A oraz jedną skalę. W każdym wierszu model deklaruje niezależne nieobciążone opisy. 

| Karta | X | Y | v_X | v_Y |
|---|---:|---:|---:|---:|
| A1 | 8 | 12 | 1 | 1 |
| A2 | 8 | 12 | 1 | 4 |
| A3 | 8 | 12 | 4 | 1 |

A1. Oblicz precyzje, wagi i F dla A1. Porównaj z prostą średnią. 
A2. Powtórz rachunek dla A2. Dlaczego F jest bliższe X, mimo że X i Y są takie same jak w A1?
A3. Powtórz dla A3. Wyjaśnij zmianę wagi, nie nazywając jednego fikcyjnego kanału „z natury lepszym”.
A4. Oblicz modelową wariancję F w A1, A2 i A3. Czy A2 i A3 mogą mieć tę samą wariancję F, ale odmienne F? Wskaż wartości.
A5. Karta A4 zachowuje X=8, Y=12, v_X=1, v_Y=? . Co jest możliwe do obliczenia bez wartości v_Y? Czy można domyślnie przyjąć wagę 0,5?
A6. Ułóż porównanie A2 do A3 w dwóch zdaniach, zawierające wspólny obiekt, warunki modelu, różnicę wagi i granicę wniosku. Nie stwierdzaj, że model mierzy zdolności uczestnika.

## 4. Stacja B — wspólny albo odrębny obiekt

Karty B1–B4 podają X=20, Y=30, v_X=1, v_Y=4. B1: oba opisy odnoszą się do symbolu M, jedna skala i zadane założenia niezależności oraz nieobciążoności. B2: X opisuje M, Y opisuje N. B3: identyfikator Y nieznany. B4: oba odnoszą się do M, ale skala Y pozostaje nieznana.

B1. Oblicz F oraz wagi w B1. Wskaż symbol, którego dotyczy wynik.
B2. Czy w B2 ta sama arytmetyczna liczba F byłaby uzasadnionym oszacowaniem M? Zapisz poprawne dwa oddzielne opisy.
B3. W B3 podaj dwa warunkowe warianty: X i Y tego samego symbolu, albo odrębnych. Oddziel możliwość obliczenia arytmetycznej liczby od możliwości ustalenia, co ona opisuje.
B4. W B4 identyfikator jest wspólny, ale skala nieznana. Jakiej informacji brakuje do fuzji? Nie przyjmuj, że równy identyfikator automatycznie wyrównuje skale.
B5. W osobnej karcie zapisano, że Y jest dokładną kopią X, nie niezależnym opisem. Jak zmieniłaby się możliwość wnioskowania o wariancji połączenia? Nie przypisuj kopii nowej precyzji.
B6. Sporządź tekstowy raport z czterech przypadków, wymieniając dla każdego identyfikator, skalę, status niezależności i status fuzji. Zachowaj możliwość odmowy wniosku bez utożsamiania jej z błędem osoby.

## 5. Stacja C — waga hipotezy wspólnej

Model C ma X=10, Y=20, v_X=v_Y=1. Karty C1–C4 podają odrębnie q: 0, 1/4, 1/2, 1. Definiujemy M_X=qF+(1−q)X.

C1. Oblicz F i M_X dla wszystkich czterech q. Porównaj skrajne przypadki.
C2. Oblicz M_Y=qF+(1−q)Y w tych samych czterech kartach. Czy M_X i M_Y są równe przy każdym q? 
C3. Wskaż, o ile zmieni się M_X przy przejściu od q=1/4 do 1/2, a o ile przy przejściu od 1/2 do 1. Czy zmiana zależy od różnicy F−X?
C4. Przyjmij nową kartę, X=10, Y=10 i te same wariancje. Oblicz M_X dla q=0 oraz q=1. Czy identyczny wynik pozwala odróżnić zadane q? Uzasadnij.
C5. Karta C5 ma te same X,Y i wagi co C1–C4, ale q niepodane. Wskaż dwa możliwe wyniki M_X zgodne z definicją. Dlaczego wybór wartości q nie może wynikać z samego istnienia dwóch kartek?
C6. Zapisz wniosek wyraźnie odróżniający F przy wspólnej hipotezie, wynik mieszany M_X i samą hipotezę. Nie wyprowadzaj z q informacji o percepcji konkretnego człowieka.

## 6. Stacja D — wspólny błąd i znaczenie raportu

Fikcyjny model opisów tego samego symbolu A: dwa niezależne składniki błędu e_X i e_Y mają średnią zero oraz wariancję 1. W wariancie D1 X=T+e_X, Y=T+e_Y. D2 ma dodatkowo wspólną składową B o wariancji 3, niezależną od obu e: X=T+B+e_X, Y=T+B+e_Y. T to nieznana wartość papierowego symbolu, nie osoba. Obliczamy zwykłą średnią L=(X+Y)/2, nie wyznaczamy T.

D1. Rozwiń L−T w modelu D1 i oblicz wariancję tej różnicy. Posłuż się niezależnością składników.
D2. Rozwiń L−T w modelu D2. Oblicz wariancję. Dlaczego B występuje w wyniku w pełnym zakresie, mimo uśrednienia?
D3. Oblicz wariancję pojedynczych X−T i Y−T w D2. Jaką błędną wariancję średniej otrzymalibyśmy, gdybyśmy potraktowali te wartości jako niezależne? Porównaj z D2.
D4. Dla D2 oblicz X−Y; co znika z różnicy? Czy bliskość obu opisów dowodzi małego wspólnego błędu?
D5. Karta D3 ma X=10, Y=10, ale informacja o wspólnej składowej jest ?. Czy sama zgodność liczb uzasadnia przyjęcie wariancji z D1? Zapisz dwa warunkowe warianty.
D6. Przygotuj notatkę o ograniczeniu modelu: gdy nie wiadomo, czy opisy pochodzą od wspólnego obiektu, i gdy nie wiadomo, czy mają wspólną składową błędu. Rozdziel te dwa pytania, ponieważ wspólna tożsamość i statystyczna niezależność nie są tym samym. 

## 📌 Materiały

[Klucz i samoocena](74_1_praktyka_fuzja_i_rozdzielenie_klucz.md) · [12 pytań samosprawdzenia](74_1_praktyka_fuzja_i_rozdzielenie_samosprawdzenie.gift) · [Infografika H5P](../h5p/74_1_praktyka_fuzja_i_rozdzielenie.h5p).

Pakiet ma cztery hotspoty, cztery fazy odkrywania obrazów, autorski GIF 4 klatki po 1,8 sekundy bez pętli i trzy pytania formatywne z informacją zwrotną. Alternatywa: tabele i opis tekstowy powyżej. Walidacja struktury i grafiki statyczna, bez importu i renderu Moodle.

Źródła zweryfikowane 27.12.2026: M. O. Ernst, M. S. Banks, 2002, [Humans integrate visual and haptic information in a statistically optimal fashion](https://pubmed.ncbi.nlm.nih.gov/11807554/), EN, publikacja badawcza; K. P. Körding i in., 2007, [Causal Inference in Multisensory Perception](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0000943), EN, CC BY, własna parafraza. Badania podstawowe, nie dowód skuteczności terapii; nie kopiujemy z nich bodźców lub metod.

Media publiczne, metadane bez odtworzenia i bez potwierdzonych praw reprodukcji: Niemcy/Francja EN, IfADo, Virginie van Wassenhove, 2021 [Temporal attention & comodulation in multisensory causal inferences](https://www.youtube.com/watch?v=uGQwks2quBw); USA EN, Vanderbilt University, Mark Wallace, 2014 [Neurons to Perception](https://www.youtube.com/watch?v=qrnnorzcPeg); USA EN, Benjamin Rowland, ok. 2021 [Multisensory Integration: Development, Plasticity, and Applications](https://www.youtube.com/watch?v=5e99tJDrrGY), instytucja kanału niepotwierdzona. Materiały mają szerszy zakres niż ćwiczenie. Nie wymagamy oglądania, odtwarzania bodźców ani wykonywania metod klinicznych.
