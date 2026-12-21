# 3.10. Zakres zanotowanego wyniku to nie zakres odniesienia

**Cel:** w fikcyjnej karcie pomiaru rozróżnisz zgłoszoną wartość w postaci zakresu od zakresu służącego do porównań.

## Teoria

W FHIR R5 pole wynikowe `Observation.value[x]` może przyjąć typ Range; w JSON taki wynik nosi nazwę `valueRange`. Co zakres oznacza, zależy od definicji obserwacji. W tym ćwiczeniu kod obserwacji oznacza „najmniejszy i największy odczyt z okna symulatora”. `Observation.referenceRange` jest osobnym polem: pomaga zinterpretować wynik, podając właściwy zakres odniesienia. Zakres min–max nie jest średnią, przedziałem niepewności ani listą odczytów.

## Przykład rozwiązany

Papierowa makieta wskaźnika przepływu pokazuje kolejno 12, 14 i 17 punktów. W sprawozdaniu z ćwiczenia zgłoszono przedział od 12 do 17 punktów jako `valueRange`, a instruktor podał do porównania zakres od 10 do 15 jako `referenceRange`. Liczba 17 przekracza górne odniesienie o 2 punkty. Z samego zgłoszonego min–max nie wynika, ile odczytów było powyżej 15. Znając wszystkie trzy zapisane liczby, możemy powiedzieć, że w tej serii był to jeden odczyt.

## Ćwiczenie samodzielne

Dwa fikcyjne okna symulacji mają ten sam min–max: 8–16 punktów. Zakres odniesienia jest ten sam: 9–13. W oknie A zapisano 8, 10, 12, 16; w oknie B zapisano 8, 14, 15, 16. Wskaż wartość i odniesienie dla obu oraz policz odczyty powyżej 13. Napisz, które informacje zachowasz, jeśli dostaniesz tylko min–max bez listy.

## Odpowiedź i uzasadnienie

Oba zapisy mają **wartość 8–16** i **odniesienie 9–13**. Powyżej 13 jest **jeden odczyt** w A i **trzy** w B. Z samych zakresów nadal wiemy, że najniższy zanotowany odczyt był poniżej 9, a najwyższy powyżej 13. Nie da się jednak ustalić liczby takich odczytów ani czasu poza zakresem. Brak podanych indywidualnych odczytów nie oznacza zera. Punkty są umowne i nie stanowią progu klinicznego.

Źródło: [HL7 FHIR R5, Observation.value[x] i Observation.referenceRange](https://hl7.org/fhir/R5/observation-definitions.html).
