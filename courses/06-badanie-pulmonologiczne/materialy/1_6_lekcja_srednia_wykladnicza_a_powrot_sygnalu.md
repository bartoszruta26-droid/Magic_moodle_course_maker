# 1.6. Sygnał wrócił do poziomu wyjściowego, a wykres jeszcze nie

**Cel:** obliczyć wygładzoną wartość po pojedynczym skoku i odróżnić pamięć filtru od utrzymującej się zmiany surowego sygnału.

## Teoria

Oprogramowanie pomiarowe może podawać jednocześnie próbkę surową i linię wygładzoną. W przykładowej średniej wykładniczej (EWMA) nowy punkt linii to **α × nowa próbka + (1 − α) × poprzednia wartość linii**, gdzie 0 < α ≤ 1. Starsze próbki nadal wpływają na wynik poprzez poprzednią wartość, lecz ich udział maleje. Przy α = 1 linia po prostu powtarza próbkę. Mniejsze α oznacza w tym modelu dłuższy ślad pojedynczego skoku.

## Przykład rozwiązany

Fikcyjna linia zaczyna się na 2. Kolejne próbki surowe to 10, 2 i 2. Dla α = 0,5 linia daje kolejno:

1. 0,5 × 10 + 0,5 × 2 = **6**;
2. 0,5 × 2 + 0,5 × 6 = **4**;
3. 0,5 × 2 + 0,5 × 4 = **3**.

Sygnał surowy wrócił do 2 już w drugim kroku, ale linia 4, a następnie 3 nadal nosi ślad wcześniejszego skoku. Nie są to dwa dodatkowe skoki.

## Zadanie samodzielne

W drugim modelu linia zaczyna się na 4, próbki surowe to 12, 4 i 4, a α = 0,25. Oblicz trzy punkty wygładzonej linii. W którym kroku wróciła próbka surowa? Czy na podstawie samego wykresu wygładzonego wolno opisać trzy kolejne podwyższone próbki surowe?

### Odpowiedź i uzasadnienie

Linia wynosi **6; 5,5; 5,125**. Najpierw 0,25 × 12 + 0,75 × 4 = 6, potem 0,25 × 4 + 0,75 × 6 = 5,5, wreszcie 0,25 × 4 + 0,75 × 5,5 = 5,125. Próbka surowa wróciła do 4 w drugim kroku. W tym modelu trzy podwyższone punkty linii wynikają z **jednego** podwyższonego pomiaru. Przed wnioskowaniem o czasie trwania zmiany trzeba sprawdzić, który kanał oglądamy, i porównać go z zapisem surowym, jeśli jest dostępny.

Ćwiczenie używa fikcyjnych jednostek i równoodległych próbek. Nie wskazuje ustawień filtru dla urządzeń medycznych ani progów klinicznych.

**Źródło:** [NIST/SEMATECH, wzór i interpretacja EWMA](https://itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm).
