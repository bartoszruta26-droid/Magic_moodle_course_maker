# 2.11. Data walidacji kodu a data edycji rekordu

**Cel:** Dobierz datę sprawdzenia kodu do pytania i odróżnij wynik negatywny od braku możliwości walidacji historycznej.

## Teoria
FHIR R5 przewiduje opcjonalny parametr `date` w operacji ValueSet `$validate-code`: określa dzień lub moment, na który sprawdzamy reguły. Bez tego parametru punktem odniesienia są zwykle warunki bieżące. Chwila edycji notatki nie zmienia automatycznie daty pierwotnego wywiadu. Parametr daty nie gwarantuje, że usługa ma historyczne dane, i nie zastępuje informacji o wersji formularza lub zbioru kodów.

## Przykład rozwiązany
Fikcyjne ćwiczenie z 8 marca zapisano z kodem `SYM-A`. W maju poprawiono literówkę w notatce. W symulatorze kod należy do właściwego zbioru w marcu, ale nie w maju. Na pytanie „Czy pasował w dniu ćwiczenia?” odpowiedź brzmi „tak, według reguł z 8 marca”. Na pytanie „Czy wolno go wybrać w nowym formularzu dzisiaj?” brzmi „nie, według bieżących reguł symulatora”. Nie zmieniaj starego wpisu tylko z powodu różnicy.

## Ćwiczenie samodzielne
Fikcyjny wywiad odbył się 3 kwietnia; 9 maja poprawiono komentarz. Szkolna tabela mówi, że `SYM-B` nie było w zbiorze 3 kwietnia, a jest w bieżącym zbiorze 9 maja. Dla `SYM-C` wynik bieżący jest negatywny, a usługa zgłasza brak danych dla 3 kwietnia. Zapisz dwa krótkie wnioski do dokumentacji i podaj, czego nie wolno wywnioskować o `SYM-C`.

## Odpowiedź i uzasadnienie
- **SYM-B:** „Niedopuszczony według reguł z 3 kwietnia; dopuszczony 9 maja”. Późniejsze dopuszczenie nie uzasadnia wstecznej zmiany dokumentacji.
- **SYM-C:** „Niedopuszczony 9 maja; poprawność 3 kwietnia nieustalona, brak danych historycznych”. Nie wpisuj „niepoprawny w dniu wywiadu” bez wyniku z tamtego kontekstu.

Źródło: [HL7 FHIR R5, ValueSet $validate-code, parametr date](https://hl7.org/fhir/R5/valueset-operation-validate-code.html). Kody są fikcyjne. Walidacja terminologiczna nie potwierdza rozpoznania ani treści wypowiedzi.
