# 4.12 · Brak wyniku: w panelu czy w jego składniku?

**Cel:** rozpoznaj, gdzie zapisać powód braku wyniku i kiedy nie należy wpisywać zera. Zadanie na fikcyjnych danych, 8 pkt.

## Teoria

Obserwacja FHIR może zawierać kilka składników. Kod składnika określa, którego pomiaru dotyczy związana z nim wartość. Jeżeli oczekiwanej wartości nie ma i znasz powód, pole `dataAbsentReason` opisuje brak na tym samym poziomie: przy składniku albo przy głównej wartości. Nie wpisuj obok siebie wartości i powodu jej braku dla tego samego wyniku. Panel bez własnego wyniku łącznego nie ma z tego powodu brakującej wartości.

## Rozwiązany przykład

W fikcyjnym panelu demonstracyjnym składnik P ma odczyt 8, a dla składnika Q urządzenie zgłosiło błąd i nie podało wyniku. Przy P zapisujesz 8, przy Q powód „błąd” bez liczby. Nie oznaczasz całego panelu jako „brak wartości”, jeśli panel nie miał mieć wyniku łącznego.

## Zadanie

Kolejny panel ćwiczeniowy nie przewiduje wartości łącznej. Karta źródłowa zawiera:

| Składnik | Stan na karcie źródłowej |
| --- | --- |
| A | pomiar zapisany: 0 j.u. |
| B | pomiar przerwany przez udokumentowany błąd urządzenia; brak odczytu |
| C | odczytu nie podano; karta nie mówi dlaczego |

1. Dla A, B i C zaproponuj zapis, który nie dodaje informacji nieobecnej na karcie. Nie trzeba pisać JSON. **3 pkt.**
2. W eksporcie B ma jednocześnie wartość `0` i powód „błąd”. Powód „błąd” został też wpisany na poziomie panelu. Co usuniesz, co zostawisz i na jakim poziomie? **3 pkt.**
3. Wyjaśnij różnicę między B i C oraz podaj jeden skutek zastąpienia obu braków zerami, np. przy zliczaniu odczytów. **2 pkt.**

Źródło: [HL7 FHIR R4: Observation, szczegółowe definicje](https://hl7.org/fhir/R4/observation-definitions.html).
