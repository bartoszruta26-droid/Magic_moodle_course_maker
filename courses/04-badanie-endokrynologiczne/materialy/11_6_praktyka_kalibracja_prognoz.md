# 📊 11.6. Praktyka formująca: kalibracja prognoz i zdolność porządkowania

**Kurs badania endokrynologicznego, moduł 11, temat 11.6: sztuczna inteligencja.** Odrębne ćwiczenie nieoceniane, dotyczące krytycznej lektury doniesień o kalibracji modeli. Wszystkie dane to wymyślone koperty biblioteczne zawierające lub niezawierające naklejki X. Nie dotyczą stanu zdrowia, choroby, ryzyka klinicznego, rozpoznań, danych pacjentów ani parametrów laboratoryjnych. Nie projektujemy narzędzia medycznego, nie wyznaczamy progu działania, nie doradzamy wdrożenia i nie przetwarzamy rzeczywistych dokumentów. Możesz wykonać pracę na papierze, bez kalkulatora i bez limitu czasu.

## 🎯 Po ćwiczeniu

Rozróżnisz ocenę zgodności deklarowanych prawdopodobieństw z częstością zdarzenia w grupie od zdolności rozróżniania kopert. Nauczysz się odtworzyć dwa punkty wykresu wiarygodności, sprawdzić, czy wysoka deklarowana pewność jest poparta dokładnie opisanym wynikiem, oraz policzyć prostą średnią kwadratów odchyleń prognoz. Zobaczysz, kiedy agregacja zasłania odmienną sytuację grup. Wyjaśnisz, dlaczego mała zgodność na ośmiu papierowych kartach nie wystarcza do zapewnienia poprawności modelu w nowych zbiorach. To ćwiczenie pojęciowe, nie badanie skuteczności klinicznej sztucznej inteligencji.

## 📖 Trzy odmienne pytania

Prawdopodobieństwo p to liczba od 0 do 1, przypisana zdarzeniu o określonej definicji, tu „koperta zawiera X”. Odpowiedź y przyjmuje w zwrotnym wykazie wartość 1 (tak) albo 0 (nie). Jeśli nie znamy odpowiedzi, znajdzie się znak ?, nie zero. Prognoza p=0,75 dla pojedynczej koperty nie jest deklaracją, że trzy czwarte naklejki znajduje się w jej środku. Interpretacja jest probabilistyczna: w dużej kolekcji podobnych właściwie ocenianych przypadków z taką samą prognozą oczekiwalibyśmy zgodności częstości zdarzenia z deklarowaną wartością, przy spełnieniu określonych warunków.

Kalibracja to pytanie, czy wartości prognoz odpowiadają obserwowanym częstościom. Dla małych grup porównujemy średnie p i częstość y=1, ale wynik takiego porównania jest tylko obserwacją tej grupy. Jeśli cztery koperty otrzymają p=0,75 i trzy zawierają X, zgodność w tej grupie jest dokładna. Nie gwarantuje to, że każda przyszła czwórka będzie miała trzy X. Nawet przy sensownym prawdopodobieństwie częstości w małych zbiorach mogą się różnić. Nie wolno więc określać niezawodności systemu na podstawie jednego zgodnego zestawu.

Zdolność porządkowania to inne pytanie: czy wartości p układają koperty z X wyżej od kopert bez X. Jeżeli wszystkim kopertom przypiszemy tę samą prognozę, może ona odpowiadać częstości dla całej kolekcji, ale nie odróżnia kopert. Odwrotnie: dwie listy wartości mogą zachowywać ten sam ranking, lecz różnić się kalibracją. W naszych zadaniach nie zamieniamy wartości p na decyzje o zaliczeniu, leczeniu czy rozpoznaniu. Badamy jedynie właściwości listy liczb. W szczególności nie wybieramy wartości granicznych dla żadnego zastosowania.

Średnia kwadratów różnic między p i y, znana w literaturze jako wynik Briera dla zdarzeń dwuwartościowych, zbiera informacje o jakości prognoz w jednej liczbie. Obliczamy (p−y)² dla każdej koperty, potem średnią arytmetyczną tych wartości. Jeśli prognoza p=0,75 i y=1, składnik wynosi (−0,25)²=0,0625; jeśli y=0, wynosi 0,5625. To nie jest „procent prawidłowych decyzji”, nie jest też czystą miarą samej kalibracji. Dokumentacja scikit-learn podkreśla, że wynik łączy kilka własności prognoz i zbioru. Dlatego nadal warto obejrzeć poszczególne grupy. W ćwiczeniu rachunek ma sprawdzić rozumienie różnicy między prognozą i odpowiedzią, nie podsunąć sposobu zastosowania AI w medycynie.

![Cztery fazy: prognoza, obserwacja, ranking i odchylenie](11_6_praktyka_kalibracja_prognoz.svg)

```mermaid
flowchart TD
 A["📦 Prognoza p dla koperty"] --> B["Zgodna definicja X i wynik y"]
 B --> C["Grupuj równe prognozy"]
 C --> D["Porównaj p z częstością X"]
 B --> E["Sprawdź uporządkowanie"]
 B --> F["Policz średnią (p−y)²"]
 D --> G["Trzy odrębne opisy"]
 E --> G
 F --> G
```

Alternatywa tekstowa: najpierw upewniamy się, że prognoza i wynik dotyczą tej samej koperty oraz definicji X. Następnie osobno opisujemy zgodność częstości w grupach, uporządkowanie i średnie kwadratowe odchylenie. Żaden wynik nie jest oceną kliniczną.

## 🧪 Rozwiązany przykład

| Grupa | Prognoza p dla każdej koperty | Wyniki y czterech kopert |
|---|---:|---|
| A | 0,25 | 1, 0, 0, 0 |
| B | 0,75 | 1, 1, 1, 0 |

W A częstość X wynosi 1/4=0,25, w B 3/4=0,75. Wykres wiarygodności rysujemy na osiach średnia p (pozioma) i częstość X (pionowa). Otrzymujemy punkty (0,25;0,25) i (0,75;0,75), oba na przekątnej. Zapamiętaj, że oś pionowa jest odczytem grupowym, a nie rzeczywistym prawdopodobieństwem pojedynczej koperty poznanym z pomiaru. Cztery koperty na punkt stanowią bardzo małą umowną kolekcję.

W A jedna koperta ma y=1 i składnik 0,5625, pozostałe trzy y=0 z wartością 0,0625 każda. Suma 0,75, średnia 0,1875. W B trzy koperty z y=1 mają po 0,0625, jedna z y=0 ma 0,5625; suma również 0,75. Wynik wszystkich ośmiu kopert to (0,75+0,75)/8=0,1875. W rankingu B znajduje się przed A, ale obie grupy zawierają różne y, stąd nie ma doskonałego rozróżnienia. Mimo zgodności punktów z przekątną wciąż istnieją rozbieżności dla pojedynczych kopert. Wynik nie opisuje zdrowia żadnej osoby.

## ✍️ Pięć stacji praktycznych

Przepisz tabele, używaj wartości dziesiętnych lub dokładnych ułamków. Każde obliczenie dotyczy wyłącznie określonych papierowych danych. Nie przenoś wartości do kalkulatorów ryzyka, systemów AI ani raportów klinicznych. Najpierw wykonaj odpowiedzi a–d, potem skorzystaj z klucza. Każdy punkt wykresu podaj razem z liczebnością grupy, a każdą średnią razem z opisem kopert, których dotyczy.

### Stacja 1. Dwie zgodności grupowe

| Grupa | p | y |
|---|---:|---|
| C | 0,25 | 0, 0, 0, 1 |
| D | 0,75 | 1, 0, 1, 1 |

a. Policz odczytane X i częstość w każdej grupie. Podaj dwa punkty (p; częstość) oraz liczby kopert. Na kartce narysuj osie od 0 do 1. Nie umieszczaj pojedynczych y na wykresie grupowej wiarygodności jako punktów częstości równych prognozie.

b. Oblicz odchylenie częstość−p w każdej grupie. Sformułuj ograniczony wniosek, uwzględniając niewielką liczebność. Czy punkt na przekątnej zapewnia odtworzenie y dla każdej koperty?

c. W D wskaż kopertę z y=0 oraz jej składnik kwadratu odchylenia. Porównaj go z jednym składnikiem w D dla y=1. Wyjaśnij, dlaczego obydwa składniki mogą istnieć mimo idealnej zgodności grupowej.

d. Ktoś oznacza całe D słowem „pewne X”. Zredaguj odpowiedź mówiącą o trzech X i jednym braku X, nie o stanie zdrowia. Wyjaśnij, dlaczego nie wyciągamy wniosku o dowolnych nowych kopertach z tej samej liczby.

### Stacja 2. Ten sam ranking, inne wartości

Te same osiem kopert co w stacji 1 ma teraz dwie listy prognoz, A2 oraz B2. Definicja X oraz wyniki pozostają identyczne.

| Grupa | A2 p | B2 p | y |
|---|---:|---:|---|
| C | 0,25 | 0 | 0, 0, 0, 1 |
| D | 0,75 | 1 | 1, 0, 1, 1 |

a. Porównaj uporządkowanie grup i remisów dla A2 i B2. Czy zmiana samych wartości usunęła z grupy C kopertę z X lub z D kopertę bez X?

b. Narysuj punkty obu list prognoz. Dla B2 oblicz częstość−p i nazwij kierunek rozbieżności dla C i D. Nie stosuj uproszczenia „wyższa pewność to większa wiarygodność”.

c. Oblicz średnią kwadratową A2 (możesz wykorzystać rozwiązany przykład) i B2. Dla B2 wypisz liczbę składników równych 1 oraz liczbę składników równych 0. Porównaj obie średnie, nie nazywając żadnej z nich odsetkiem trafnych decyzji.

d. Opisz, co wiemy z rankingu, co z punktów wiarygodności, a co z wyniku kwadratowego. Nie twierdź, że zmiana zakresu liczb stanowi samodzielny dowód poprawy wykorzystania AI. W tym modelu jest to zmiana deklaracji dla tych samych papierowych danych.

### Stacja 3. Jedna stała prognoza

Wciąż używamy ośmiu kopert z C i D. Lista K przypisuje wszystkim p=0,5. Lista A2 zachowuje wartości 0,25 dla C i 0,75 dla D.

a. Dla K oblicz łączną częstość X i punkt wiarygodności. Czy K zawiera informację pozwalającą uporządkować koperty według wartości p? Wyjaśnij, dlaczego odpowiedź jest taka sama dla dowolnej kolejności papierów.

b. Oblicz składniki (p−y)² w K dla y=0 oraz y=1 i ich średnią. Porównaj K z A2. Pokaż, że dwie listy mogą mieć zgodne punkty wiarygodności, a mimo to otrzymać inne średnie kwadratowe.

c. Wyobraź sobie nową ósemkę: wszystkie koperty z C zawierają X, wszystkie z D nie zawierają X. Dla K oraz A2 wypisz punkty wiarygodności w tym nowym, jawnie wymyślonym zbiorze. Nie modyfikuj historycznych wyników.

d. Napisz dwa zdania o ograniczeniach porównania: zgodność punktu dla K nie oznacza rozróżniania, natomiast nowe dane mogą zmienić zgodność A2. Wskaż, jakiego dodatkowego kontekstu wymagałby rzeczywisty artykuł badawczy, bez projektowania wdrożenia medycznego.

### Stacja 4. Agregacja zasłania różnicę

W dwóch niezależnie oznaczonych partiach papieru wszystkie prognozy są takie same, p=0,5. W partii E są cztery koperty: 1,1,1,0. W partii F cztery koperty: 1,0,0,0.

a. Policz częstość X oddzielnie i różnicę częstość−p dla E i F. Narysuj dwa punkty na osobnych diagramach albo oznacz je podpisami; nie rozróżniaj ich tylko kolorem.

b. Połącz wszystkie osiem kopert, oblicz łączną częstość X i punkt grupowy. Dlaczego wynik jest zgodny, mimo że oba osobne punkty były poza przekątną?

c. W V2 partia E otrzymuje jeszcze cztery fikcyjne koperty, wszystkie z X. F pozostaje ta sama. Wszystkie prognozy nadal 0,5. Oblicz częstości oddzielnie i łącznie. Porównaj łączną częstość z prostą średnią dwóch częstości partii. Pokaż, że zmiana proporcji partii może zmienić wynik łączny bez zmiany deklarowanych p.

d. Przygotuj krótki opis tabeli z V1 i V2, zawierający liczebności, częstości i ograniczenie agregacji. Nie zmieniaj definicji X, nie twierdź, że partie reprezentują grupy ludzi. Wskaż, dlaczego łączenie różnych wersji bez podpisu utrudnia interpretację.

### Stacja 5. Brak wyniku zwrotnego i ograniczone wnioski

| Grupa | p | y czterech kopert |
|---|---:|---|
| G | 0,25 | 0, 0, ?, 1 |
| H | 0,75 | 1, 1, ?, 0 |

a. Wypisz częstości wśród odczytanych wyników dla G i H, wraz z liczebnością odczytanych i wszystkich kopert. Nie licz nieznanej odpowiedzi jako zera; zapisz znak ? obok liczby odczytanych.

b. Dla każdej grupy rozważ dwa hipotetyczne pełne stany: ?=0 lub ?=1. Oblicz częstości w tych dwóch stanach. Podaj dolną i górną możliwość częstości w obrębie czterech kopert, zaznaczając, że nie jest to przedział ufności.

c. Oblicz średnią kwadratów (p−y)² wyłącznie dla sześciu znanych odpowiedzi. Porównaj ją z wartością z rozwiązania dla ośmiu pełnych odpowiedzi. Dlaczego wynik sześciu nie jest dowodem lepszego albo gorszego modelu dla całego zbioru, skoro nie odczytano dwóch kopert?

d. Zbuduj notatkę dla czytelnika wykresu: definicja zdarzenia X, zakres znanych danych, liczby nieznane, ograniczenie przy małej grupie, brak decyzji klinicznych. Nie proponuj sposobu ustalania progów ani nie wykorzystuj materii ćwiczeniowej do zastosowań medycznych.

## 🌍 Źródła i materiały uzupełniające

- [scikit-learn, Probability calibration](https://scikit-learn.org/stable/modules/calibration.html), EN, dokumentacja otwartego projektu; opis diagramów wiarygodności oraz różnicy między kalibracją a szerszymi miarami.
- [Guo, Pleiss, Sun, Weinberger, On Calibration of Modern Neural Networks](https://arxiv.org/abs/1706.04599), 2017, EN, publikacja badawcza; pojęcie kalibracji deklarowanej pewności, a nie instrukcja postępowania klinicznego.
- [scikit-learn, Probability Calibration curves](https://scikit-learn.org/stable/auto_examples/calibration/plot_calibration_curve.html), EN, ilustracje pojęciowe z danych syntetycznych; nie kopiujemy kodu ani wykresów.
- [Brian Lucena, Probability Calibration Workshop – Introduction](https://www.youtube.com/watch?v=A1NGGV3Z4m4), 30.12.2020, EN, numeristical/PyData Global; według opisu wprowadzenie do pojęcia.
- [Brian Lucena, Probability Calibration Workshop – Lesson 1](https://www.youtube.com/watch?v=QUXfYgGlwtU), 30.12.2020, EN, wykład warsztatowy o diagramach wiarygodności.
- [DataMListic, Model Calibration – Brier Score Explained](https://www.youtube.com/watch?v=BiaebXlgfNQ), 01.03.2023, EN; według opisu edukacyjny przykład prognozy prawdopodobieństwa. Wnioski o samym wyniku Briera weryfikuj w dokumentacji głównej, nie na podstawie tytułu.
 
Weryfikacja obejmuje publiczne opisy i metadane; nie odtworzono filmów ani nie potwierdzono licencji do powielania. Nie pobieramy nagrań, nie kopiujemy kodu i nie stosujemy danych rzeczywistych. W tym przebiegu brak trafnych potwierdzonych filmów PL/CZ/RU/ZH; nie wymyślamy adresów. Grafika jest własna. Materiał wymaga recenzji dydaktycznej; nie stanowi dowodu jakości modelu klinicznego.

## 🔄 Dalej

Otwórz [klucz](11_6_praktyka_kalibracja_prognoz_klucz.md), wykonaj [12 pytań](11_6_praktyka_kalibracja_prognoz_samosprawdzenie.md). W [H5P](../h5p/11_6_praktyka_kalibracja_prognoz.h5p) przewidziano cztery fazy ilustrowane z odpowiednikiem tekstowym. Nie zaimportowano go do Moodle; nie zapisuje ocen w kursie.
