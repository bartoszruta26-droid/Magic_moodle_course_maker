# 12.7. Udostępnienie wyniku a techniczna aktualizacja rekordu

**Cel:** w fikcyjnym rejestrze zdalnych obserwacji odróżnisz czas udostępnienia wyniku od czasu ostatniej zmiany zasobu.

## Teoria

W HL7 FHIR R5 pole `Observation.issued` wskazuje, kiedy daną wersję wyniku udostępniono osobom udzielającym opieki. Pole `meta.lastUpdated` mówi, kiedy ostatnio zmienił się zasób. Czasem te wartości są takie same. Mogą być różne, np. po technicznej zmianie niewymagającej ponownego przeglądu wyniku. Żaden z tych znaczników sam nie mówi, kiedy wykonano pomiar ani kiedy konkretna osoba przeczytała wynik.

## Przykład rozwiązany

W fikcyjnym rejestrze odczyt wykonano o **08:20**, wynik udostępniono o **08:45**, a o **09:10** zmieniono etykietę organizacyjną w metadanych. Wpis nadal podaje `issued` **08:45**, a `meta.lastUpdated` **09:10**. Na pytanie „od której godziny wynik był dostępny?” odpowiadamy **08:45**. Nie mówimy, że pomiar wykonano ponownie o 09:10 ani że ktoś wtedy wynik przeczytał.

## Ćwiczenie samodzielne

Wszystkie wpisy i godziny są fikcyjne. W każdym wierszu chodzi o pojedynczy rekord.

| Wpis | `issued` | `meta.lastUpdated` |
| --- | --- | --- |
| A | 11:15 | 11:40 |
| B | 12:05 | 12:05 |
| C | Brak | 12:30 |

1. Co w każdym wierszu można powiedzieć o udostępnieniu, a co o zmianie zasobu?
2. Czy w B zbieżność godzin dowodzi, że wynik został przeczytany?
3. Napisz jedno zdanie do zespołu o wpisie C, nie podstawiając jednej godziny za drugą.

## Odpowiedź i uzasadnienie

1. **A:** udostępnienie 11:15, ostatnia zmiana zasobu 11:40. **B:** oba zapisane zdarzenia mają czas 12:05. **C:** ostatnia zmiana 12:30; czas udostępnienia nie jest udokumentowany w podanych danych.
2. **Nie.** Udostępnienie to nie odczyt przez odbiorcę, nawet gdy oba dostępne znaczniki są identyczne.
3. „Rekord C zmienił się o 12:30, ale z tego wpisu nie da się ustalić, o której udostępniono wynik”.

Ćwiczenie dotyczy czytania fikcyjnych rekordów, nie interpretacji pomiarów ani decyzji o opiece.

- [Program kursu: moduł 12.7](../course.md)
- [HL7 FHIR R5: `Observation.issued` i uwaga o `lastUpdated`](https://hl7.org/fhir/R5/observation-definitions.html#Observation.issued)
