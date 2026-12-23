# 4.1. Wyniki laboratoryjne: nie przenoś zakresu głównego na składowe

**Cel:** uczestnik potrafi przypisać wynikowi właściwy przedział odniesienia i wskazać, gdy go nie dostarczono.

## Teoria
Jeden raport może zawierać wiele wartości. Każda opisuje określoną mierzoną wielkość, a jej interpretacja zależy m.in. od jednostki, metody i właściwej grupy odniesienia. W HL7 FHIR R5 składniki Observation.component nie dziedziczą przedziału odniesienia głównej wartości Observation. Jeżeli przedział jest odpowiedni dla składowej, powinien zostać przypisany tej składowej. Brak zakresu nie oznacza, że wartość mieści się w normie albo że jest poza nią.

## Rozwiązany przykład
Fikcyjna karta ćwiczenia pokazuje wartość główną G=8 j.u., przedział 6–10 j.u. Składowa X=8 j.u., przedział 2–5 j.u. G mieści się w przypisanym przedziale, a X go przekracza. Obie liczby są równe, ale porównanie wymaga własnego przedziału dla każdego wyniku. Nie oznacza to żadnego rozpoznania.

## Zadanie praktyczne
Na papierowej karcie przygotowano fikcyjne wartości, bez nazw rzeczywistych hormonów:
| Pozycja | Wartość j.u. | Przedział przypisany tej pozycji |
|---|---:|---|
| G | 7 | 5–9 |
| P | 7 | 1–4 |
| Q | 4 | 4–6 |
| R | 10 | nie dostarczono |
| S | 3 | 4–5 |

1. Dla każdej pozycji wskaż w granicach, powyżej, poniżej albo nierozstrzygnięte. W ćwiczeniu granice są włączone.
2. Ile z pięciu pozycji ma własny przedział i jaką część spośród tych pozycji stanowią wyniki w granicach?
3. Gdy ktoś zastosuje przedział G do wszystkich, które pozycje zostaną błędnie opisane lub nieuprawnienie rozstrzygnięte?
4. Napisz krótkie zdanie podsumowania bez wniosku o chorobie.

## Odpowiedź i uzasadnienie
G w granicach, P powyżej, Q w granicach (dolna granica=4), R nierozstrzygnięte, S poniżej. Cztery z pięciu mają przypisany zakres (80%); w granicach są 2/4, czyli 50% tych, które można porównać zgodnie z regułą zadania. Użycie G dla P dałoby błędnie „w granicach”, dla Q „poniżej”, dla R nieuprawnione „powyżej”. S pozostaje poniżej, ale to przypadkowa zgodność oceny po zastosowaniu niewłaściwego zakresu. „Dwie pozycje w granicach własnych fikcyjnych przedziałów; jedna powyżej i jedna poniżej; jedna wymaga uzupełnienia zakresu. Nie da się na tej podstawie rozpoznać choroby”.

W rzeczywistej dokumentacji właściwy przedział i warunki jego zastosowania trzeba zweryfikować u wykonawcy badania; ćwiczenie nie ustala rzeczywistych zakresów ani decyzji klinicznych.

Źródło: [HL7 FHIR R5 Observation – definitions, referenceRange i component](https://hl7.org/fhir/R5/observation-definitions.html) (w tym wymóg, aby składowa nie dziedziczyła głównego zakresu).
