# 4.1. Chwila pomiaru zmienia niepewność interpolowanej poprawki

[Wróć do programu](../course.md) · [Średnia dwóch kontroli a chwila odczytu](4_1_lekcja_srednia_kontroli_a_chwila_odczytu.md)

**Cel:** Obliczysz niepewność standardową poprawki z dwóch kontroli i odróżnisz ją od samej wartości poprawki.

## Teoria

Niech d₀ i d₁ będą odchyleniami zmierzonymi na początku i końcu przedziału. W modelu liniowym poprawka odejmowana od odczytu wynosi d = (1 − f)d₀ + f d₁, gdzie f to część przedziału czasu, która upłynęła. Jeśli odchylenia mają nieskorelowane niepewności standardowe u₀ i u₁, a f w zadaniu jest dokładne, to **u(d) = √[((1 − f)u₀)² + (f u₁)²]**. Najpierw ważymy każdą składową, potem dodajemy kwadraty. Wynik nie obejmuje możliwego błędu modelu, np. nieliniowego dryfu.

## Rozwiązany przykład

W fikcyjnym symulatorze d₀ = 4 j., d₁ = 8 j., a obie niepewności wynoszą 2 j. W połowie odstępu odejmiemy poprawkę **6 j.**, której niepewność wynosi **√(1² + 1²) ≈ 1,41 j.** Na samym końcu odejmiemy **8 j.** z niepewnością **2 j.**, bo całą wagę ma drugi punkt. Niepewność 1,41 j. nie jest kolejną poprawką do odjęcia.

## Ćwiczenie samodzielne

Zachowaj d₀ = 4 j. i d₁ = 8 j., ale przyjmij u₀ = 2 j. oraz u₁ = 4 j. Oblicz poprawkę i jej niepewność dla f = 0,25 i f = 0,75. Czy większa niepewność przy późniejszej próbce dowodzi, że surowy odczyt był błędny?

## Odpowiedź i uzasadnienie

Po jednej czwartej odstępu poprawka to **5 j.**, a niepewność **√(1,5² + 1²) ≈ 1,80 j.** Po trzech czwartych poprawka to **7 j.**, a niepewność **√(0,5² + 3²) ≈ 3,04 j.** W późniejszej chwili większą wagę ma mniej pewna kontrola końcowa. Sama niepewność nie rozstrzyga, czy surowy odczyt zawiera konkretny błąd. Jeśli obie kontrole mają wspólne źródło niepewności, nie wolno bez sprawdzenia przyjmować braku korelacji.

**Źródło:** [JCGM 100:2008, §5.1–5.2: przenoszenie niepewności](https://www.bipm.org/en/doi/10.59161/jcgm100-2008e). Fikcyjny przykład rachunkowy, nie procedura dopuszczenia wyniku z laboratorium.
