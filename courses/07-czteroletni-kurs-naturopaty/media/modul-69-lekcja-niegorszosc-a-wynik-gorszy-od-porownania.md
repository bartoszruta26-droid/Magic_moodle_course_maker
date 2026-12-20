# Moduł 69. „Nie gorszy o ustalony margines” nie znaczy „taki sam”

**Cel:** odczytasz, czy przedział ufności wyklucza ustaloną stratę i czy jednocześnie wskazuje gorszy wynik. Zmienisz stronę porównania, gdy mniej oznacza lepiej.

## Teoria

Pytanie o **niegorszość** dotyczy tego, czy dane wykluczają pogorszenie o określony, uzasadniony wcześniej margines. To nie jest pytanie, czy różnica wynosi zero. Jeśli przedział w całości leży po gorszej stronie zera, ale nie sięga ustalonego marginesu, można jednocześnie otrzymać wynik gorszy w porównaniu z kontrolą i spełnić założoną granicę niegorszości. W ćwiczeniu posługujemy się fikcyjnym progiem i podanymi przedziałami 95%; prawdziwy plan wymaga odrębnego uzasadnienia marginesu i jakości porównania.

## Rozwiązany przykład

W fikcyjnym teście uwagi **więcej punktów oznacza lepiej**. Różnica to nowy program minus porównanie. Margines pogorszenia ustalono na 4 punkty, więc dolny koniec przedziału musi być **powyżej −4**. Otrzymano **[−3; −1]**. Przedział jest powyżej −4, więc spełnia przyjętą granicę, ale jest też cały poniżej zera: wynik nowego programu jest gorszy w tym porównaniu. Nie są to sprzeczne stwierdzenia.

## Zrób samodzielnie

W drugim fikcyjnym teście liczymy błędy: **mniej oznacza lepiej**. Nadal odejmujemy wynik porównania od wyniku nowego programu. Margines to 4 błędy więcej. Odczytaj dwie niezależne karty:

- A: przedział **[1; 3]**.
- B: przedział **[−1; 5]**.

Który koniec przedziału porównasz z marginesem? W której karcie możemy powiedzieć „gorszy wynik, ale mniej niż ustalony margines”? Dlaczego objęcie zera przez przedział B nie wystarcza do niegorszości?

### Odpowiedź i uzasadnienie

Porównujemy **górny koniec** z +4. **A:** 3 < 4, więc przedział wyklucza 4 dodatkowe błędy; cały jest powyżej zera, czyli wskazuje więcej błędów w nowym programie. **B:** 5 > 4, więc nie wyklucza przekroczenia zgłoszonej straty. Zawiera też zero, ale brak rozstrzygnięcia różnicy względem zera nie jest dowodem niegorszości względem +4.

Dane nie opisują skuteczności rzeczywistej interwencji. Źródła metodologiczne: [EMA, Guideline on the choice of the non-inferiority margin](https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf) i [FDA, Non-Inferiority Clinical Trials](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/non-inferiority-clinical-trials).
