# Zadanie oceniane 5.6. Jednakowe przesunięcie, różna szybkość stołu TK

**Cel:** sprawdzisz dwie kolumny ruchu w fikcyjnym eksporcie Enhanced CT i rozpoznasz błąd połączenia danych z różnych ramek.

## Teoria i przykładowe rozwiązanie

DICOM **Table Speed** opisuje drogę na sekundę, a **Table Feed per Rotation** drogę na pełny obrót. W modelu jednostajnym z danymi z tej samej ramki szybkość 30 mm/s i obrót 0,40 s dają 12 mm na obrót. Nie można kopiować 30 do obu kolumn: jednostki i znaczenia są różne.

## Zadanie

| Fikcyjna karta | Typ oryginalnej ramki | Szybkość stołu | Czas pełnego obrotu z tej ramki | Przesunięcie na obrót |
| --- | --- | --- | --- | --- |
| A | SPIRAL | 20 mm/s | 0,50 s | 10 mm |
| B | SPIRAL | 40 mm/s | 0,25 s | 10 mm |
| C | CONSTANT_ANGLE | 20 mm/s | Nie podano | Nie podano |

1. Sprawdź spójność A i B w modelu jednostajnym. Czy równe przesunięcie na obrót oznacza równą szybkość? (3 pkt)
2. Arkusz audytu połączył szybkość A z czasem B i oznaczył dla A „niezgodność, bo wynik to 5 mm”. Wyjaśnij błąd i podaj weryfikację, którą trzeba wykonać. (3 pkt)
3. Czy w C należy dopisać 0 mm albo skopiować 10 mm? Uzasadnij na podstawie typu ramki. (2 pkt)

[Źródło: DICOM PS3.3 C.8.15.3.4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.4.html). To fikcyjne metadane do ćwiczenia, nie nastawy urządzenia.
