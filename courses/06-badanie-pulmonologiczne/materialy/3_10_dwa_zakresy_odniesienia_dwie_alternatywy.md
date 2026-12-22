# 3.10 · Dwa zakresy odniesienia nie tworzą jednego szerokiego zakresu

**Cel:** w fikcyjnej karcie pomiaru wybierzesz zakres pasujący do udokumentowanego kontekstu i nie połączysz dwóch alternatyw w jedną.

## Teoria

FHIR R5 dopuszcza kilka wpisów `Observation.referenceRange` w jednej obserwacji. Definicja opisuje je jako alternatywy: można w ten sposób opisać dwa różne konteksty odniesienia. Nie oznacza to, że wolno wybrać ten zakres, w którym dana liczba akurat się mieści. Najpierw ustal, który zakres dotyczy rekordu, np. na podstawie pola `appliesTo`. Nie zastępuj dwóch zakresów przedziałem od najniższej wartości do najwyższej. W tej makiecie obowiązują fikcyjne jednostki i warunki A/B.

## Przykład rozwiązany

Reguła A ma zakres 10–14, a reguła B 20–24. Rekord z warunku A ma wartość 12: porównaj ją z 10–14. Rekord z warunku B o tej samej wartości jest poniżej przypisanego mu zakresu. Nie wybieraj A tylko dlatego, że 12 do niego pasuje.

## Ćwiczenie samodzielne

- K: wynik 22, udokumentowany warunek B.
- L: wynik 22, nieudokumentowany warunek.
- M: wynik 17, udokumentowany warunek A.

Dla każdego zapisz użyty zakres lub powód, dla którego nie możesz go przypisać. Czy przedział 10–24 pozwala prawidłowo opisać wszystkie trzy zapisy?

## Odpowiedź i uzasadnienie

K: zakres 20–24; 22 do niego należy. L: 22 pasuje liczbowo do B, ale nie wiadomo, czy B dotyczy rekordu. Zapisz wynik i brak kontekstu, zamiast przyjmować zakres po wyniku. M: zakres 10–14; 17 go przekracza. Przedział 10–24 nie jest żadną z zapisanych alternatyw i ukryłby m.in. różnicę w M. To ćwiczenie dokumentacyjne, nie rozpoznanie ani porada o rzeczywistym badaniu.

Źródło: [HL7 FHIR R5, Observation.referenceRange](https://hl7.org/fhir/R5/observation-definitions.html#Observation.referenceRange).
