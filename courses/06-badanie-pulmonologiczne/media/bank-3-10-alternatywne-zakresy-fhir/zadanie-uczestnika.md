# Zadanie oceniane 3.10. Nie wybieraj zakresu na podstawie wyniku

**Cel:** rozpoznasz, który zakres referencyjny jest właściwy dla opisanej grupy, i odróżnisz brak kontekstu od rozpoznania klinicznego.

## Teoria i rozwiązany przykład

W FHIR R5 kilka wpisów `Observation.referenceRange` można zapisać dla różnych kontekstów. Są alternatywami, nie wymagają spełnienia wszystkich zakresów naraz. Przykład: zakres dla grupy mini A to 1–3, a dla mini B 6–8. Wartość 2 dla znanej grupy mini A porównujesz z 1–3, nawet jeśli nie mieści się w zakresie grupy mini B. Szukanie zakresu pasującego do wyniku odwraca kierunek tego rozumowania.

## Zadanie

Dwa fikcyjne zakresy dla jednego pomiaru szkoleniowego, w tej samej jednostce: grupa A 30–40, grupa B 50–60. W rekordzie R wartość wynosi 54, przynależność do grupy A jest podana. W S wartość wynosi 54, ale grupy nie podano. W T wartość wynosi 45 i grupy także nie podano.

1. Porównaj R z właściwym zakresem. Czy wolno użyć B tylko dlatego, że wynik do niego pasuje? (3 pkt)
2. Co zapiszesz dla S i jakich danych potrzebujesz? (2 pkt)
3. Czy można scalić zakresy w 30–60 i na tej podstawie opisać T jako mieszczący się w zakresie? Podaj, co rzeczywiście wynika z porównania. (3 pkt)

[Źródło: HL7 FHIR R5, Observation.referenceRange](https://hl7.org/fhir/R5/observation-definitions.html#Observation.referenceRange). Liczby i grupy nie mają zastosowania klinicznego.
