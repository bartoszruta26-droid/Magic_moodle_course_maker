# 12.6. Aktywny cel nie oznacza osiągniętego wyniku

**Cel:** rozdziel status prowadzenia celu od udokumentowanego postępu na fikcyjnej tablicy zadań edukacyjnych.

## Teoria

W HL7 FHIR R5 `Goal.lifecycleStatus` opisuje etap cyklu życia celu, np. aktywny lub czasowo wstrzymany. `Goal.achievementStatus` opisuje postęp w stosunku do wartości docelowej, np. „w toku” lub „osiągnięty”. Nie są to dwa tłumaczenia tej samej rubryki. Cel może być aktywnie realizowany i jeszcze niespełniony. Dla celu, którego rezultat trzeba utrzymać, można też odnotować osiągnięcie bez automatycznego zamykania dalszej pracy. Brak rubryki o postępie nie oznacza automatycznie braku postępu.

## Rozwiązany przykład

W fikcyjnej pracowni celem jest dostarczenie 10 kart z poprawnie opisaną jednostką. Dostarczono 7, praca trwa. W zapisie cykl życia jest aktywny, a postęp wskazuje realizację bez osiągnięcia wartości. Gdy odebrano 10 kart, można udokumentować osiągnięcie celu na podstawie odbioru. Decyzję o dalszym utrzymaniu kart lub zamknięciu pracy odnotowuje się oddzielnie.

## Ćwiczenie samodzielne

- A: cel 12 kart jest aktywny, odbiór potwierdził 8.
- B: cel 12 kart czasowo wstrzymano na okres niedostępności pracowni; ostatni odczyt przed przerwą potwierdzał 8.
- C: cel jest aktywny, ale w dostępnym wyciągu brak odczytu i rubryki o postępie.

Wskaż, co się różni między A i B, mimo tej samej liczby odebranych kart. Jak opiszesz C, aby nie pomylić braku danych z zerem kart?

## Odpowiedź i uzasadnienie

A i B mają ten sam ostatni udokumentowany wynik **8/12**, ale inny status prowadzenia: A jest aktywny, B czasowo wstrzymany. Wstrzymanie samo nie usuwa ośmiu potwierdzonych kart, ani nie dowodzi dalszej zmiany. W C status prowadzenia jest znany, ale stopnia osiągnięcia nie potwierdzono w udostępnionym zapisie. Przykład dotyczy celu edukacyjnego, nie postępu pacjenta ani zaleceń opieki.

Źródła: [HL7 FHIR R5, Goal](https://hl7.org/fhir/R5/goal-definitions.html), [status cyklu życia](https://hl7.org/fhir/R5/valueset-goal-status.html) i [status osiągnięcia](https://hl7.org/fhir/R5/valueset-goal-achievement.html).
