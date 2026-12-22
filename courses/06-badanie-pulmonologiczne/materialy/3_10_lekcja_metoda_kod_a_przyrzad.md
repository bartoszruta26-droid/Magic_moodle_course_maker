# 3.10. Metoda pomiaru to nie nazwa przyrządu

**Cel:** sprawdź, czy metoda znajduje się już w kodzie obserwacji, i nie zastępuj jej identyfikatorem urządzenia.

## Teoria

W HL7 FHIR R5 pole `Observation.code` mówi, co zarejestrowano. Znaczenie niektórych kodów obejmuje też sposób wykonania. `Observation.method` opisuje metodę, gdy nie jest ona już częścią znaczenia kodu. `Observation.device` wskazuje urządzenie użyte do wytworzenia danych. Dwa przyrządy mogą stosować tę samą metodę, a sama nazwa przyrządu nie potwierdza, którego trybu użyto do konkretnego pomiaru.

## Rozwiązany przykład

W fikcyjnym formularzu dydaktycznym kod lokalny „liczba cykli oddechowych” nie określa metody. Notatka podaje „automatyczne zliczanie sygnału” oraz identyfikator symulatora A. Metoda opisuje zliczanie, a pole urządzenia odnosi się do symulatora A. Jeżeli inny, zdefiniowany kod lokalny oznacza już „liczba cykli oddechowych wyznaczona automatycznie z sygnału”, nie wpisujemy drugi raz tej samej metody; identyfikator urządzenia nadal jest osobną informacją.

## Samodzielna praktyka

W trzech fikcyjnych rekordach wartość to 16. Opisy kodów poniżej pochodzą z umownego słownika do ćwiczenia, nie z publicznego systemu kodowania.

| Rekord | Znaczenie kodu | Dane o wykonaniu |
|---|---|---|
| A | Liczba cykli w zadanym oknie | Ręczne zliczanie na dostarczonym zapisie syntetycznym |
| B | Liczba cykli w zadanym oknie, zliczona automatycznie z sygnału | Symulator B |
| C | Liczba cykli w zadanym oknie | Symulator B, bez określenia trybu |

1. Co wpiszesz lub odczytasz jako metodę w każdym wierszu?
2. Czy można skopiować metodę z B do C? Czy jednakowa liczba 16 dowodzi porównywalności odczytów?

## Odpowiedź i uzasadnienie

W A podana metoda to ręczne zliczanie i nie wynika z kodu, więc nadaje się do osobnego pola. W B metoda automatyczna jest częścią znaczenia kodu, zaś B to identyfikator przyrządu. W C tryb pozostaje nieznany: ani ten sam przyrząd, ani ten sam wynik nie uprawniają do kopiowania metody. Do oceny porównywalności trzeba znać warunki danego pomiaru; ta karta nie ustala żadnych progów ani wniosków klinicznych.

Źródło: [HL7 FHIR R5, Observation.method i Observation.device](https://hl7.org/fhir/R5/observation-definitions.html#Observation.method). Przykłady to opisy metadanych, nie kompletne zasoby do importu.
