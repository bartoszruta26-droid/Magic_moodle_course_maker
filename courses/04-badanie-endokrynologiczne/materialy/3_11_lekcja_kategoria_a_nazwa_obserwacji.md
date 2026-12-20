# 3.11. Lekcja: kategoria zapisu a to, co zmierzono

**Cel:** rozdzielić kategorię używaną do grupowania obserwacji od nazwy pomiaru, a potem dobrać filtr do pytania.

## Teoria

W FHIR R5 pole `Observation.category` klasyfikuje ogólny rodzaj obserwacji i pomaga grupować zapisy. Pole `Observation.code` opisuje, **co** zaobserwowano. Dwa różne pomiary mogą należeć do tej samej kategorii. Z kolei brak wypełnienia kategorii nie zamienia obserwacji o znanej nazwie w inną obserwację. Kategoria służąca do filtrowania nie jest ani nazwą pomiaru, ani oceną jego wyniku.

## Przykład rozwiązany

Fikcyjna karta „pomiar wzrostu” należy do grupy „parametry życiowe”. Jeżeli szukamy wyłącznie wzrostu, wybieramy nazwę pomiaru. Wybranie samej grupy może zwrócić także inne obserwacje. Aby znaleźć wszystkie karty wzrostu w tym zestawie, nie wymuszamy dodatkowo wypełnionej kategorii, jeżeli nie jest to częścią pytania.

## Ćwiczenie samodzielne

Poniżej użyto etykiet dydaktycznych, nie gotowych kodów interoperacyjnych.

| Karta | Kategoria podana w rekordzie | Nazwa pomiaru |
| --- | --- | --- |
| A | parametry życiowe | wzrost |
| B | parametry życiowe | masa ciała |
| C | brak wpisu | wzrost |

1. Co w A należy do `category`, a co do `code`?
2. Które karty wybierze filtr „kategoria: parametry życiowe”? A filtr „nazwa pomiaru: wzrost”?
3. Czy z braku kategorii C można wnioskować, że pomiaru wzrostu nie wykonano albo że wynik był prawidłowy?

## Odpowiedź i uzasadnienie

1. **Category:** parametry życiowe. **Code:** wzrost.
2. Pierwszy filtr daje **A i B**, drugi **A i C**. Pierwszy odpowiada na pytanie o klasyfikację zadeklarowaną w rejestrze, drugi o to, czego dotyczy zapis.
3. Nie. Brak kategorii ogranicza filtrowanie według tej rubryki. Nie wyjaśnia, czy pomiar wykonano, jaką miał wartość ani jak go oceniono. To trzeba sprawdzić w odpowiednich polach i w źródle zapisu.

Ćwiczenie dotyczy dokumentacji, nie interpretacji klinicznej.

[Program kursu](../course.md) · HL7 FHIR R5: [Observation.category](https://hl7.org/fhir/R5/observation-definitions.html#Observation.category) i [Observation.code](https://hl7.org/fhir/R5/observation-definitions.html#Observation.code).
