# Lekcja 2.7. Stan wpisu a zgłaszane stosowanie preparatu

**Cel:** W fikcyjnym wywiadzie odróżnisz informację o stanie wpisu od tego, co rozmówca powiedział o stosowaniu preparatu.

Uzupełnienie [lekcji o czasie stosowania i dacie relacji](2_7_lekcja_czas_stosowania_a_data_relacji.md). Nie oceniamy decyzji pacjenta i nie podajemy zaleceń dotyczących leków.

## Teoria

„Zapisano relację” nie znaczy „osoba przyjmuje preparat”. Zapisana relacja może mówić o stosowaniu, o niestosowaniu albo nie zawierać informacji pozwalających to ustalić.

W HL7 FHIR R5 pole `MedicationStatement.status` opisuje stan zapisu relacji: np. `recorded` dla zapisanego wpisu albo `entered-in-error` dla wpisu wprowadzonego omyłkowo, którego nie należy traktować jako ważnego. Pole `adherence` dotyczy informacji o stosowaniu. Wpis wycofany jako błędny nie jest prawidłowym zapisem o niestosowaniu.

## Przykład rozwiązany

W fikcyjnym wywiadzie osoba powiedziała: „W tym tygodniu nie stosowałam preparatu X”. Wpis jest zapisany (`recorded`), a treść mówi o **zgłaszanym niestosowaniu w tym tygodniu**. Gdyby ten zapis powstał w niewłaściwej kartotece i został oznaczony jako `entered-in-error`, nie wolno przenosić tej treści jako ważnej informacji o osobie.

## Zrób samodzielnie

| Karta | Stan wpisu | Treść |
| --- | --- | --- |
| A | `recorded` | „Stosuję preparat Y”. |
| B | `recorded` | „Nie stosowałam preparatu Y w podanym tygodniu”. |
| C | `recorded` | Tematu stosowania nie omówiono. |
| D | `entered-in-error` | Wpis z treścią „nie stosuje” znalazł się w niewłaściwej kartotece. |

1. Co w każdej karcie można zapisać jako **relację o stosowaniu**: zgłaszane stosowanie, zgłaszane niestosowanie, brak informacji albo wpis nieważny?
2. Które karty mają ten sam stan wpisu, ale nie pozwalają wyciągnąć tego samego wniosku?
3. Czy A pozwala potwierdzić przyjęcie każdej dawki? Uzasadnij.

## Odpowiedź i uzasadnienie

1. **A:** zgłaszane stosowanie. **B:** zgłaszane niestosowanie we wskazanym tygodniu. **C:** brak informacji, nie negatywna odpowiedź. **D:** wpis nieważny; nie używamy go ani jako potwierdzenia, ani jako zaprzeczenia stosowania.
2. A, B i C są zapisane (`recorded`), lecz różnią się treścią. Sam status nie zastępuje relacji.
3. Nie. A jest ogólną informacją z wywiadu, bez odrębnych potwierdzeń kolejnych dawek.

**Źródło:** [HL7 FHIR R5: MedicationStatement.status](https://hl7.org/fhir/R5/medicationstatement-definitions.html#MedicationStatement.status) i [adherence](https://hl7.org/fhir/R5/medicationstatement-definitions.html#MedicationStatement.adherence).
