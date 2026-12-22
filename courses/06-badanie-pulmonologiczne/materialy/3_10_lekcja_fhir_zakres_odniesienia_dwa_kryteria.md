# 3.10. Zakres odniesienia z dwoma kryteriami grupy

## Cel
Po tej lekcji rozpoznasz, kiedy fikcyjny zakres odniesienia w zapisie FHIR pasuje do opisywanej grupy, a kiedy informacji jest za mało, by go zastosować.

## Teoria
FHIR R5 pozwala przypisać do `Observation.referenceRange.appliesTo` kody opisujące grupę, dla której podano zakres odniesienia. Gdy **w tym samym zakresie** zapisano kilka kryteriów grupy, łączymy je przez „i”. Nie wystarczy spełnić jednego. Brak danych o kryterium nie jest równoznaczny z jego niespełnieniem ani spełnieniem. Dopasowanie grupy mówi o tym, który opis odniesienia rozważać; nie wyznacza rozpoznania ani nie rozstrzyga jakości samego pomiaru.

## Przykład rozwiązany
W ćwiczeniu zakres opisano dwoma fikcyjnymi kodami: „grupa A” i „podgrupa X”. Rekord 01 mówi „A, X” i pasuje do obu kryteriów. Rekord 02 mówi „A, Y” i nie pasuje, bo podgrupa jest inna. Rekord 03 mówi tylko „A”; nie można rozstrzygnąć, czy pasuje, bo informacja o podgrupie nie została podana. Taki zapis nie uzasadnia automatycznego podstawienia X.

## Zadanie
Inny fikcyjny zakres ma kryteria „grupa B” i „podgrupa Y”. Rozważ trzy rekordy: 04 — „A, Y”; 05 — „B, Y”; 06 — „B, brak danych o podgrupie”. Który pasuje, który nie pasuje, a dla którego nie da się rozstrzygnąć? Czy liczba mieszcząca się w tym zakresie u osoby z rekordu 06 wystarcza do potwierdzenia, że wybrano odpowiednią grupę?

## Odpowiedź i uzasadnienie
04 nie pasuje, bo kod grupy jest inny. 05 pasuje do obu warunków. Dla 06 brakuje jednego kryterium, więc dopasowanie jest nierozstrzygnięte. Sam odczyt liczbowy nie mówi, do jakiej podgrupy należy rekord 06. W zapisie należy zachować brak tej informacji, zamiast uzupełniać ją na podstawie wyniku.

Źródło: [HL7 FHIR R5: definicja Observation.referenceRange.appliesTo](https://hl7.org/fhir/R5/observation-definitions.html#Observation.referenceRange.appliesTo). Kody i rekordy w ćwiczeniu są fikcyjne; nie są klinicznymi zakresami odniesienia.
