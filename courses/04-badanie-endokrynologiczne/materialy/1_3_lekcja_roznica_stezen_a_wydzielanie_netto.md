# Lekcja 1.3. Różnica stężeń a ilość uwalniana w czasie

**Cel:** Z dwóch stężeń i przepływu obliczysz uwalnianie netto w fikcyjnym modelu, a potem wyjaśnisz, dlaczego samo stężenie na wyjściu tego nie określa.

Uzupełnienie [modułu 1.3](../course.md). Wyobraź sobie pudełko z jedną rurką doprowadzającą i jedną odprowadzającą. To model bilansu, nie instrukcja pobierania próbek.

## Teoria

Załóżmy stan ustalony: do pudełka i z pudełka przepływa tyle samo płynu na minutę, strumienie są dobrze wymieszane, a substancja nie gromadzi się w pudełku. Różnica stężeń mówi, o ile więcej lub mniej substancji zawiera każdy mililitr wypływu niż każdy mililitr dopływu. Ilość **netto na minutę** uzyskasz, mnożąc tę różnicę przez liczbę mililitrów przepływających w minucie.

Zapis: **Q × (stężenie na wyjściu − stężenie na wejściu)**. Wynik dodatni oznacza oddawanie do przepływu netto, ujemny pobieranie netto. Wynik zero nie rozstrzyga, czy zachodziły oba procesy po równo, czy nie zachodził żaden.

## Przykład rozwiązany

Na wejściu jest 2 jednostki/ml, na wyjściu 5 jednostek/ml, a przepływ to 4 ml/min. Dopływa 8, wypływa 20 jednostek/min. Bilans to **+12 jednostek/min**, czyli 4 × (5 − 2). Przy takich samych stężeniach i dwukrotnym przepływie bilans wyniósłby **+24**.

## Zrób samodzielnie

W pudełku A stężenie wejściowe wynosi 3, wyjściowe 7 jednostek/ml, a przepływ to 2 ml/min. W B wejściowe wynosi 6, wyjściowe 7 jednostek/ml, a przepływ to 8 ml/min. W C wejściowe wynosi 9, wyjściowe 7 jednostek/ml, a przepływ to 2 ml/min.

1. Oblicz i podpisz znak bilansu każdego pudełka.
2. Czy wspólne stężenie na wyjściu oznacza wspólne tempo oddawania? Wskaż parę, w której taki sam bilans wynika z różnych różnic stężeń.
3. Dla czwartego pudełka znasz tylko oba stężenia. Czy można podać ilość netto na minutę?

## Odpowiedź i uzasadnienie

1. A: 2 × (7 − 3) = **+8**. B: 8 × (7 − 6) = **+8**. C: 2 × (7 − 9) = **−4 jednostki/min**.
2. **Nie.** Stężenie na wyjściu jest wspólne także dla C, które substancję netto pobiera. W A i B dodatni bilans jest ten sam, choć różnice to odpowiednio 4 i 1 jednostka/ml.
3. **Nie**, bez przepływu nie można przejść od różnicy stężeń do tempa w modelu. Poza stanem ustalonym proste zestawienie nie wystarcza do ustalenia wewnętrznego uwalniania lub pobierania. Takie obliczenie nie stanowi rozpoznania.

**Źródło:** [K. L. Zierler, analiza bilansu na podstawie różnic tętniczo-żylnych](https://pubmed.ncbi.nlm.nih.gov/16695873/).
