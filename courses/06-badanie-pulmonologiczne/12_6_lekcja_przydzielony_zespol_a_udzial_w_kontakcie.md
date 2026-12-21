# 12.6. Przydzielony zespół a udział w konkretnym kontakcie

**Cel:** rozróżnisz zespół przydzielony do kontaktu od osób, których udział został odnotowany, i napiszesz zwięzłe podsumowanie bez dopowiadania obecności.

## Teoria

W HL7 FHIR R5 pole `Encounter.careTeam` wskazuje grupę przydzieloną do udziału w kontakcie. `Encounter.participant` rejestruje uczestników kontaktu; `participant.period` może podać okres ich indywidualnego udziału. Lista przydziałów nie jest listą osób, których udział udało się potwierdzić. Brak wpisu uczestnika oznacza, że w badanym zapisie nie ma potwierdzenia jego udziału, a nie że ta osoba na pewno była nieobecna.

## Przykład rozwiązany

Fikcyjna karta kontaktu od 09:00 do 09:30 wskazuje zespół A o dwóch członkach: R1 i R2. Rejestr uczestników zawiera tylko R1 od 09:05 do 09:17. Odpowiednie podsumowanie: „Zespół A przydzielony; udokumentowany udział R1 przez 12 min. Brak wpisu o udziale R2”. Nie dopisujemy R2 trzydziestu minut ani nie zamieniamy braku wpisu na stwierdzenie o nieobecności.

## Zadanie samodzielne

W fikcyjnym kontakcie od 10:00 do 10:35 przydzielono zespół B z członkami R3 i R4. Zapis udziału wskazuje R4 od 10:15 do 10:24 oraz konsultanta R5 bez godzin. Dla R3 nie ma wpisu w rejestrze udziału.

1. Gdzie zapiszesz przydzielony zespół, a gdzie uczestników?
2. Czy można policzyć udokumentowany czas udziału R4 i R5? Podaj wynik albo brak informacji.
3. Napisz jedno zdanie, które rozróżnia status R3 i R5.

## Odpowiedź i uzasadnienie

Zespół B należy do `careTeam`; R4 i R5 znajdują się w `participant`. Udział R4 wynosi **9 min** według podanego okresu, natomiast czas R5 jest **nieokreślony**. Przykładowe zdanie: „R3 figuruje w przydzielonym zespole bez indywidualnego potwierdzenia udziału; R5 odnotowano jako uczestnika, ale bez okresu udziału”. Nie uzupełniamy brakujących godzin czasem całego kontaktu. To fikcyjna dokumentacja organizacyjna, nie scenariusz postępowania klinicznego.

Źródło: [HL7 FHIR R5, Encounter – definicje pól zespołu i uczestników](https://hl7.org/fhir/R5/encounter-definitions.html#Encounter.careTeam).
