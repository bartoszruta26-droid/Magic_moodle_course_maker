# Lekcja 4.1. Mały rozrzut jednego dnia nie opisuje różnic między dniami

**Cel:** Z fikcyjnych danych kontrolnych oddzielisz rozrzut odczytów w obrębie dnia od różnicy średnich między dniami.

## Teoria

Pomiary powtórzone w tych samych warunkach w krótkim odstępie pomagają ocenić powtarzalność. Aby zbadać zachowanie pomiarów w tej samej placówce na przestrzeni dni, trzeba uwzględnić również zmienność między dniami. W małym modelu używamy dwóch prostych opisów: rozstępu odczytów w danym dniu (maksimum minus minimum) i różnicy między średnimi dni. Żaden z nich sam nie jest pełnym oszacowaniem precyzji ani dowodem, dlaczego wyniki się zmieniły.

## Przykład rozwiązany

W fikcyjnym przykładzie badano ten sam stabilny materiał kontrolny. Dzień 1: 99, 100, 101; dzień 2: 103, 104, 105 jednostek. Rozstęp każdego dnia to **2**. Średnie dni to **100 i 104**, więc różnica dzień 2 minus dzień 1 wynosi **+4**. Odczyty bliskie sobie w każdym dniu nie oznaczają zgodności między dniami.

## Ćwiczenie samodzielne

| Dzień | Odczyty tej samej fikcyjnej kontroli |
|---|---|
| A | 48, 49, 50 |
| B | 48, 49, 50 |
| C | 53, 54, 55 |

1. Oblicz rozstęp i średnią każdego dnia.
2. Oblicz różnice B minus A oraz C minus A dla średnich. Czy stwierdzenie „we wszystkich dniach zaobserwowano taki sam rozstęp” jest wystarczającym opisem?
3. Czy z tabeli da się ustalić, czy zmienił się przyrząd, sposób pracy czy coś innego? Zapisz krótki wniosek bez wskazywania niepotwierdzonej przyczyny.

## Odpowiedź i uzasadnienie

1. Rozstępy **2, 2 i 2**, średnie **49, 49 i 54**.
2. B − A = **0**, C − A = **+5** jednostek. Stwierdzenie o rozstępie jest prawdziwe, ale pomija różnicę średnich.
3. Nie. Przykład opisu: „Rozstęp wynosił po 2 jednostki w każdym dniu, ale średnia dnia C była o 5 jednostek wyższa niż dnia A. Z tabeli nie wynika, dlaczego”. Trzy dni i po trzy fikcyjne odczyty służą tylko praktyce odczytu tabeli, nie ocenie gotowości metody.

[Program kursu](../course.md) · [NIST SP 260-136, powtarzalność i precyzja pośrednia](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.260-136-2020.pdf#page=17). Dane nie opisują pacjentów ani progów klinicznych.
