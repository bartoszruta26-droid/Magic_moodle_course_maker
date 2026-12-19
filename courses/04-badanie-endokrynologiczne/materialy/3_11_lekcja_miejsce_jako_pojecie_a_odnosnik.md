# 3.11. Miejsce obserwacji: pojęcie albo odnośnik

**Cel:** rozpoznasz dwie formy zapisu miejsca obserwacji w HL7 FHIR R5 i wychwycisz niedozwolone użycie obu w jednym rekordzie.

## Teoria

W `Observation.bodySite` można zapisać miejsce w postaci pojęcia, np. „prawa łydka”. W `Observation.bodyStructure` można odwołać się do osobnego rekordu `BodyStructure` opisującego miejsce dla danej osoby. W bazowym FHIR R5 oba pola są opcjonalne, ale reguła **obs-8** nie pozwala wypełniać ich jednocześnie. Reguła obowiązuje również wtedy, gdy oba pola opisują to samo. Jeżeli miejsce wynika już z kodu obserwacji, zwykle nie trzeba go przepisywać do dodatkowego pola. Brak obu pól sam nie mówi, czy miejsce wynika z kodu, czy jest nieznane.

## Przykład rozwiązany

Fikcyjna karta szkoleniowa podaje swój kod jako „obwód” bez miejsca. Wykonawca dopisał „prawa łydka” w `bodySite` i jednocześnie podał w `bodyStructure` odnośnik do osobnego rekordu opisującego tę samą prawą łydkę. W takiej postaci zapis nie spełnia obs-8. Gdy zastosowany profil dopuszcza pojęcie, można pozostawić samo `bodySite`. Jeśli celem jest odwołanie do osobnego, sprawdzonego rekordu, można zamiast niego zastosować samo `bodyStructure`. Wybór sposobu zapisu nie zmienia odnotowanej wartości obwodu.

## Ćwiczenie samodzielne

Poniżej opisano cztery fikcyjne wiersze. Oceń wyłącznie warunek obs-8 i wskaż, skąd wolno odczytać miejsce. Jeśli zapis jest sprzeczny, nie wybieraj miejsca na podstawie domysłu.

| Wiersz | Kod opisowo | `bodySite` | `bodyStructure` |
| --- | --- | --- | --- |
| A | Obwód bez wskazania miejsca | Lewa łydka | Brak |
| B | Obwód bez wskazania miejsca | Brak | Odnośnik do opisu prawej łydki |
| C | Obwód bez wskazania miejsca | Lewa łydka | Odnośnik do opisu prawej łydki |
| D | Kod wprost oznaczający obwód lewej łydki | Brak | Brak |

## Odpowiedź i uzasadnienie

- **A:** warunek spełniony. Miejsce pochodzi z pojęcia w `bodySite`.
- **B:** warunek spełniony. W przykładzie miejsce pochodzi z treści wskazanego rekordu. Sam nierozpoznany identyfikator nie wystarczyłby do odczytania miejsca.
- **C:** warunek naruszony. Oba pola istnieją, a tutaj dodatkowo różnią się stroną. Wróć do źródłowego zapisu, aby ustalić stronę; sam wybór pierwszego pola mógłby utrwalić błąd.
- **D:** warunek spełniony. Miejsce podaje kod, mimo że żadne z pól nie jest wypełnione.

To ćwiczenie z czytania struktury danych. Spełnienie jednej reguły bazowej nie gwarantuje zgodności z profilem wdrożeniowym ani poprawności wyniku.

- [Program kursu: moduł 3.11](../course.md)
- [HL7 FHIR R5: `Observation.bodySite`, `Observation.bodyStructure` i obs-8](https://hl7.org/fhir/R5/observation-definitions.html#Observation.bodySite)
