# 3.11. Poprzednia wersja zapisu to nie dodatkowe źródło

**Cel:** W fikcyjnym przykładzie FHIR wskazujesz nową wersję obserwacji, poprzednią wersję oraz dokument użyty jako źródło.

## Teoria

Zasób `Provenance` opisuje pochodzenie zapisu: co powstało lub zostało zmienione i jakich danych użyto w tej czynności. W opisie zmiany `target` wskazuje wynik działania. `entity.what` wskazuje użyty obiekt, a `entity.role` wyjaśnia jego rolę. Rola `revision` oznacza obiekt użyty do utworzenia jego nowej wersji. Rola `source` oznacza obiekt użyty jako źródło danych dla wyniku. Nie oznacza, że źródło samo stało się nową wersją obserwacji.

## Rozwiązany przykład

W fikcyjnym arkuszu szkoleniowym poprawiono zapis długości odcinka z 31 na 13 umownych jednostek po sprawdzeniu karty pomiarowej. Zmieniona obserwacja w wersji 2 to `target`. Obserwacja w wersji 1 ma rolę `revision`, a karta pomiarowa rolę `source`. Na podstawie takiego opisu nie należy dopisywać, że wykonano nowy pomiar: karta mogła powstać podczas tej samej, wcześniejszej próby.

## Zadanie samodzielne

Pierwszy zapis z ćwiczenia mówi jedynie „pozycja nieznana”. Prowadząca dopisuje informację „pozycja siedząca” na podstawie zachowanej karty przebiegu ćwiczenia i tworzy wersję 2 tej samej obserwacji. Wskaż `target` oraz po jednym obiekcie w rolach `revision` i `source`. Czy opis mówi, że powtórzono ćwiczenie?

### Odpowiedź i uzasadnienie

Nowa wersja obserwacji to **target**. Jej poprzednia wersja to **revision**, bo została poprawiona. Zachowana karta to **source**, bo dostarczyła informacji do poprawki. Opis pochodzenia dokumentuje zmianę zapisu, ale sam nie potwierdza ponownego ćwiczenia. Do potwierdzenia nowego zdarzenia potrzebny byłby odrębny zapis.

Źródła: [HL7 FHIR R5: definicje Provenance](https://hl7.org/fhir/R5/provenance-definitions.html) i [role użytych obiektów](https://hl7.org/fhir/R5/codesystem-provenance-entity-role.html). Dane są fikcyjne; nie opisują badania pacjenta.
