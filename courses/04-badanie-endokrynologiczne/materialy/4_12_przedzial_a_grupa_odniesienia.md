# 4.12. Przedział referencyjny: dla której grupy?

**Cel:** rozróżnić wynik liczbowy od zakresu, który dotyczy określonej grupy odniesienia. Wszystkie wartości, jednostki i grupy są wymyślone. Nie są normami ani progami klinicznymi.

W fikcyjnym formularzu dla analitu X podano dwa przedziały: **grupa A: 5–10 U/L**, **grupa B: 10–15 U/L**. W każdym raporcie odczyt to 9 U/L, przy tym samym analicie, materiale i umownej metodzie.

| Raport | Co wiadomo o grupie odniesienia? | Co wolno odnotować w ćwiczeniu? |
| --- | --- | --- |
| 1 | Potwierdzono grupę A | 9 mieści się w przedziale A |
| 2 | Potwierdzono grupę B | 9 jest poniżej dolnej granicy przedziału B |
| 3 | Grupy nie ustalono | Nie ustalono właściwego porównania, mimo że liczba jest znana |

**Zadanie:** zapisz wynik, właściwy przedział i podstawę wyboru w osobnych polach. Nie wybieraj grupy dlatego, że wynik w niej się mieści. Nie łącz zakresów do 5–15. W rzeczywistej dokumentacji właściwy zakres ustala się z laboratorium lub uprawnioną osobą, nie przez zgadywanie.

**Ocena (3 punkty):** po 1 punkcie za poprawną relację do granic w pierwszych dwóch wierszach i zachowanie braku w trzecim. Wynik w zakresie lub poza nim nie jest rozpoznaniem.

**Źródło techniczne:** [HL7 FHIR R4: Observation.referenceRange](https://hl7.org/fhir/R4/observation-definitions.html#Observation.referenceRange), w tym pola grupy, do której zakres ma zastosowanie, i wieku. Tabela ilustruje obowiązek rozróżnienia kontekstu w zadaniu; nie jest instrukcją wdrożenia FHIR.
