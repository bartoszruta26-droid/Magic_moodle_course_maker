# 3.10. Odsyłacz do zasobu zawartego a zasób usługi FHIR

**Cel:** rozpoznasz zakres identyfikatora lokalnego i odróżnisz go od identyfikatora samodzielnego zasobu, bez łączenia niezależnych rekordów na podstawie samego napisu.

## Teoria

W HL7 FHIR odsyłacz zaczynający się od znaku `#` wskazuje zasób zawarty w bieżącym zasobie nadrzędnym. Nie wyszukuje się go jako samodzielnego zasobu o tym identyfikatorze w usłudze. Dwie różne karty mogą zawierać obiekty o identycznym lokalnym id, lecz zakres każdego jest inny. Odsyłacz względny, np. `Device/d1`, wymaga ustalenia kontekstu bazy usługi, a nie przeszukania wszystkich kart z lokalnym id. Odczytanie odsyłacza nie dowodzi dostępności zasobu ani rzeczywistej tożsamości fizycznego urządzenia.

## Przykład rozwiązany

Fikcyjna karta obserwacji A zawiera zasób Device z lokalnym id d1. Jej pole odwołania ma wartość `#d1`. Z wyświetlonej pełnej karty można stwierdzić, do którego zawartego rekordu odwołuje się pole. Karta B również zawiera Device d1. Identyczny napis `#d1` w B wskazuje rekord osadzony w B, nie rekord zawarty w A.

## Zadanie

Ćwicz na papierze, nie otwieraj adresów ani nie pobieraj rekordów. Wszystkie karty i domena są fikcyjne.

| Karta | Zakres dostarczonego dokumentu | Zawarte Device | Odsyłacz |
|---|---|---|---|
| A | pełna karta | d1 | #d1 |
| B | pełna karta | d1 | #d1 |
| C | pełna karta, baza https://example.invalid/fhir/ | brak | Device/d1 |
| D | wyciąg nieweryfikowany co do kompletności | nie pokazano | #d1 |
| E | potwierdzona pełna karta | d2 | #d1 |

1. Określ, gdzie należy szukać celu każdego odsyłacza.
2. Czy A i B mogą być ujmowane jako jeden zawarty rekord wyłącznie dlatego, że oba id brzmią d1? Czy C potwierdza ich tożsamość?
3. Wyjaśnij różnicę między D i E. Co wolno zapisać jako wynik kontroli, a czego jeszcze nie wiadomo?

## Odpowiedź i uzasadnienie

A i B odnoszą się do swoich osobnych zawartych rekordów; zakresy są odmienne. C wskazuje adres samodzielnego zasobu https://example.invalid/fhir/Device/d1, ale nie potwierdza jego pobrania ani tożsamości urządzenia. D: nie można rozstrzygnąć, czy zasób zawarty istnieje w pełnym dokumencie, ponieważ widzimy niezweryfikowany wyciąg. E: w pełnej karcie brak wskazanego lokalnego celu, więc odsyłacz nie spełnia warunku lokalnej referencji. Dalsze wyjaśnienie należy oprzeć na kompletnym źródle; nie dopisujemy brakującego zasobu ani nie utożsamiamy urządzeń.

Źródło: [HL7 FHIR R5, References – Contained Resources](https://hl7.org/fhir/R5/references.html#contained). Lekcja nie dotyczy diagnozy ani wdrażania systemu medycznego.
