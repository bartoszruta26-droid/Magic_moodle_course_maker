# 1.6. Lekcja: więcej cyfr nie oznacza większej powtarzalności

**Cel:** odróżnić krok wyświetlanego wskazania od rozrzutu powtórzeń w tych samych warunkach.

## Teoria

Rozdzielczość wyświetlacza mówi, jak małą różnicę między wskazaniami można na nim sensownie odróżnić. Powtarzalność dotyczy zgodności wyników, gdy powtarzamy pomiar w takich samych warunkach. Ekran może wyświetlać drobne kroki, mimo że kolejne odczyty wyraźnie się różnią. Do szybkiego porównania w ćwiczeniu używamy rozstępu, czyli różnicy największego i najmniejszego wskazania. Nie jest to pełna ocena powtarzalności ani dokładności.

## Przykład rozwiązany

Fikcyjny wskaźnik wyświetla liczby z krokiem **0,01**. Trzy odczyty tego samego modelowego wzorca wynoszą **10,00; 10,04; 10,11**. Rozstęp to **0,11**, a nie 0,01. Dwie cyfry po przecinku to sposób pokazywania wskazania, nie gwarancja, że powtórzenia będą od siebie oddalone o najwyżej jeden krok.

## Zadanie do samodzielnego wykonania

Dwie papierowe karty przedstawiają powtórzenia w takich samych warunkach. Wszystkie wartości są umowne.

| Wskaźnik | Krok wyświetlacza | Trzy odczyty |
|---|---:|---|
| A | 0,01 | 4,80; 5,00; 5,20 |
| B | 0,10 | 5,0; 5,1; 5,0 |

1. Oblicz rozstęp dla A i B.
2. Który wskaźnik pokazuje drobniejszy krok, a który w tej próbie ma mniejszy rozstęp?
3. Trzeci wskaźnik pokazuje trzy razy 5,0. Czy to dowodzi, że nie ma żadnego błędu albo że odczyty przed zaokrągleniem były identyczne?

## Odpowiedź i uzasadnienie

1. **A: 0,40**; **B: 0,10**.
2. **A** pokazuje drobniejszy krok, ale **B** ma mniejszy rozstęp tych trzech odczytów. Te własności nie są zamienne.
3. **Nie.** Odczyty przed zaokrągleniem mogły się różnić, a wszystkie wskazania mogły być przesunięte względem wartości odniesienia. Można stwierdzić tylko, że trzy wyświetlone liczby są takie same.

To model numeryczny, nie instrukcja oceny urządzenia klinicznego.

**Źródła terminologiczne:** JCGM VIM, [4.15: rozdzielczość wyświetlacza](https://jcgm.bipm.org/vim/en/4.15.html), [2.21: powtarzalność pomiaru](https://jcgm.bipm.org/vim/en/2.21.html).
