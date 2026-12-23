# 2.11. Znany czas UTC a nieznane przesunięcie lokalne

**Cel:** rozpoznasz różnicę między znaną chwilą w UTC, zapisem z nieznanym przesunięciem lokalnym oraz godziną lokalną bez kontekstu. Sporządzisz uporządkowany fikcyjny wywiad bez dopisywania danych.

## Teoria

Godzinę z liczbowym przesunięciem można przeliczyć na UTC przez odjęcie przesunięcia. W RFC 3339 §4.3 pierwotnie zapis `-00:00` oznaczał znaną chwilę UTC przy nieznanym lokalnym przesunięciu. Aktualizacja RFC 9557 §2 wskazuje dla tego znaczenia `Z`, zachowując możliwość interpretacji wcześniejszego `-00:00`; `+00:00` oznacza UTC jako preferowany punkt odniesienia. Każdy z tych trzech zapisów pozwala ustalić chwilę UTC. Żaden sam w sobie nie dowodzi miejsca zdarzenia. Natomiast goła godzina lokalna, bez przesunięcia i bez wiarygodnego kontekstu strefy, nie pozwala obliczyć jednoznacznej chwili UTC.

## Przykład

Notatka A: 2026-03-10T09:00:00Z (znana chwila UTC), notatka B: 2026-03-10T10:00:00+01:00. Po przeliczeniu B to 09:00 UTC, więc zapisano tę samą chwilę. Nie dowodzi to jednak, że obie notatki opisują tę samą czynność.

## Zadanie

Poniższe wpisy są fikcyjnymi zapisami czasu rozmowy, nie danymi medycznymi.

| Wpis | Zapis czasu |
|---|---|
| A | 2026-03-10T08:40:00-00:00 |
| B | 2026-03-10T08:40:00+00:00 |
| C | 2026-03-10T09:55:00+01:00 |
| D | 2026-03-10T08:40:00 (wyłącznie godzina lokalna, strefy nie znamy) |
| E | 2026-03-10T08:40:00Z |

1. Ustal czas UTC dla tych wpisów, dla których jest to możliwe.
2. Wskaż wszystkie wpisy o tej samej znanej chwili oraz odstęp między nimi a C.
3. Czy można przypisać D do tej samej grupy tylko na podstawie identycznego napisu 08:40? Wyjaśnij.
4. Który zapis preferuje UTC jako punkt odniesienia? Czy pozwala to ustalić, gdzie fizycznie odbyła się rozmowa?

## Odpowiedź i uzasadnienie

A, B i E oznaczają 08:40 UTC. C oznacza 08:55 UTC, czyli chwilę 15 minut późniejszą. D pozostaje nieustalone w skali UTC; jednakowy zapis godziny nie jest wystarczający. B z +00:00 preferuje UTC jako punkt odniesienia, nie ustanawia miejsca. D w uzupełnieniu wywiadu wymaga objaśnienia kontekstu zapisu; do tego czasu zachowujemy źródłową godzinę, bez dopisywania UTC. Zachowujemy również oryginalną notację A, aby nie zatracić informacji o nieznanym przesunięciu lokalnym.

Źródła: [RFC 3339 §4.2–4.4](https://www.rfc-editor.org/rfc/rfc3339#section-4.3) oraz aktualizacja [RFC 9557 §2](https://www.rfc-editor.org/rfc/rfc9557.html#section-2). Ćwiczenie dotyczy jakości dokumentacji, nie interpretacji klinicznej.
