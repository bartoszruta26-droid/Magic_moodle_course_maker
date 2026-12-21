# 3.11. Kto wykonał czynność, a kto ją powierzył?

**Cel:** rozróżnisz wykonawcę czynności związanej z dokumentacją od podmiotu, który ją temu wykonawcy powierzył.

## Teoria

FHIR R5 pozwala w zasobie Provenance opisać pochodzenie wpisu. Pole `agent.who` wskazuje uczestnika danej czynności; w jednym opisie można uwzględnić kilku uczestników. Pole `agent.onBehalfOf` wskazuje podmiot, który delegował czynność konkretnemu uczestnikowi. Jest opcjonalne. Sama przynależność do pracowni albo zapis na jej komputerze nie dowodzą delegowania. W jednym elemencie `agent` nie można wskazać tej samej jednostki po obu stronach relacji.

## Przykład rozwiązany

Fikcyjna Pracownia A powierzyła osobie P1 sporządzenie elektronicznego wpisu z symulacji. Osoba P2 wcześniej wykonała symulowany pomiar i nie sporządzała wpisu. Jeżeli opisujemy **sporządzenie wpisu**, P1 należy do `agent.who`, a Pracownia A do `agent.onBehalfOf` tego uczestnika. Nie wpisujemy P2 zamiast P1: wykonanie pomiaru to inne zdarzenie. Zapis o pochodzeniu nie potwierdza sam z siebie poprawności pomiaru.

## Ćwiczenie samodzielne

Trzy fikcyjne karty opisują korektę literówki w dokumentacji ćwiczenia. W karcie A osoba K poprawiła wpis na zlecenie Pracowni B. W karcie B osoba L poprawiła wpis na komputerze Pracowni B, ale nie odnotowano delegowania. W karcie C w obu polach wskazano tę samą, jednoznacznie zidentyfikowaną Pracownię C. Dla każdej karty zapisz uczestnika, zdecyduj, czy należy wskazać delegującego, i wskaż, co trzeba sprawdzić w karcie C.

## Odpowiedź i uzasadnienie

- **A:** `who` = K, `onBehalfOf` = Pracownia B, bo delegowanie jest podane.
- **B:** `who` = L; nie dodajemy `onBehalfOf`. Urządzenie ani miejsce pracy nie mówią, kto powierzył czynność.
- **C:** relacja nie spełnia reguły `prov-1`. Sprawdzamy, kto faktycznie poprawił wpis i czy inny podmiot powierzył tę czynność. Nie zgadujemy innej organizacji ani nie zamieniamy odsyłaczy tak, by tylko przejść walidację.

Ćwiczenie obejmuje wyłącznie fragment dokumentacji technicznej, nie pełen zasób FHIR, diagnozę ani dane rzeczywiste. Źródło: [HL7 FHIR R5, Provenance.agent](https://hl7.org/fhir/R5/provenance-definitions.html#Provenance.agent).
