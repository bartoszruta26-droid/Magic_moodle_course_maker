# 4.12. Dwa identyfikatory nie zawsze oznaczają dwa pobrania

**Cel:** z fikcyjnego rejestru odróżnić liczbę zapisów, liczbę części próbki i liczbę niezależnych pobrań.

## Teoria

Podpróbka to część materiału pochodząca z próbki źródłowej. Może dostać osobny identyfikator, choć nie było nowego pobrania. Dwa pomiary z podpróbek mogą pomóc ocenić różnicę między odczytami tego samego materiału; nie opisują zmiany u osoby między dwoma pobraniami. Z kolei brak zapisanego powiązania nie dowodzi, że podpróbka pochodzi z nowego pobrania. W modelu każdy znany kod P oznacza jeden udokumentowany materiał pochodzący z osobnego pobrania.

## Rozwiązany przykład

Z pobrania P1 zarejestrowano części A i B, z wynikami 18 i 20 umownych jednostek. To dwa wpisy, dwie części i jedno pobranie. Dodatkowy raport A-korekta dotyczy nadal części A. Daje trzeci wpis w rejestrze, ale nie trzecią próbkę ani nowe pobranie.

## Ćwiczenie samodzielne

| Pozycja rejestru | Część | Materiał źródłowy | Rodzaj wpisu |
|---|---|---|---|
| R1 | K1 | P8 | wynik |
| R2 | K2 | P8 | wynik |
| R3 | K1 | P8 | korekta R1 |
| R4 | K3 | P9 | wynik |
| R5 | K4 | brak odnośnika | wynik |

1. Podaj liczbę wpisów, różnych identyfikatorów części i udokumentowanych pobrań.
2. Czy R2 i R3 są dowodem dwóch pobrań? Czy R2 i R4 pochodzą z jednego pobrania?
3. Czy do liczby pobrań trzeba doliczyć R5? Co dopiszesz do notatki?

## Odpowiedź i uzasadnienie

1. **Pięć wpisów, cztery różne identyfikatory części, dwa udokumentowane pobrania** (P8 i P9). Korekta R3 nie zwiększa liczby części.
2. R2 i R3 wskazują ten sam materiał źródłowy P8, mimo różnych części. R2 i R4 mają różne udokumentowane źródła, P8 i P9. Samo rozróżnienie źródła nie rozstrzyga, czy różnica odczytów jest klinicznie istotna.
3. Nie doliczaj go jako potwierdzonego pobrania. „K4: pochodzenie nieznane, potrzebne powiązanie z próbką źródłową”. Bez tego nie wiadomo, czy przedstawia kolejną część któregoś znanego pobrania, czy osobny materiał.

**Źródło kontekstu dokumentacji:** [HL7 FHIR R5, Specimen.parent](https://hl7.org/fhir/specimen-definitions.html#Specimen.parent). To model odczytu metadanych, bez rzeczywistych próbek i zaleceń klinicznych.
