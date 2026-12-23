# Zadanie oceniane 4.1 – wycofany wynik a liczność i średnia (8 pkt)

**Cel:** rozróżnisz historię wersji od aktualnego zestawu wyników oraz obliczysz zmianę średniej po wycofaniu błędnego rekordu. Dane są fikcyjnymi liczbami w jednostkach umownych, nie wynikami osoby badanej.

## Teoria

W jednym zestawieniu roboczym liczymy tylko aktualne, zatwierdzone odczyty pasujące do jego jawnych kryteriów. Korekta wartości dla tego samego identyfikatora nie zwiększa liczby odczytów. Wycofanie nie oznacza zera ani automatycznego przywrócenia starszej wersji. W FHIR R4B `entered-in-error` oznacza wycofanie zapisu, który nie powinien był powstać; `cancelled` dotyczy niewykonanego lub nieukończonego pomiaru. Sam status nie stanowi rozpoznania. Na potrzeby tej karty zawczasu ustalono zasadę: liczymy tylko aktualną wartość `final` albo `corrected`; wycofany rekord pozostaje w historii, lecz nie należy do obliczeń.

## Rozwiązany przykład

Trzy zatwierdzone odczyty A=5, B=7, C=12 tworzą średnią (5+7+12)/3=8. Potem C wycofano, ponieważ był zapisem omyłkowo utworzonym i nie powinien istnieć. Aktualna średnia to (5+7)/2=6. Wpisanie za C zera dawałoby (5+7+0)/3=4, co odpowiada innemu zestawowi. W historii nadal widać C, ale nie jest aktualną obserwacją.

## Wykonaj samodzielnie

W ćwiczeniu rejestr potwierdza poniższe stany. Wszystkie rzeczywiste w ramach fikcyjnej karty odczyty mają tę samą jednostkę i dotyczą jednego zestawu.

| ID i wersja | Wartość | Status w chwili T1 | Zmiana w T2 |
|---|---:|---|---|
| Q1 v1 | 4 | wcześniejsza wersja | brak |
| Q1 v2 | 8 | corrected (zastępuje v1) | brak |
| Q2 v1 | 10 | final | brak |
| Q3 v1 | 18 | final | Q3 v2: entered-in-error, zapis omyłkowo utworzony, bez aktualnej wartości |
| Q4 v1 | — | cancelled, pomiar nieukończony | brak |

1. Ustal aktualne identyfikatory, liczność i średnią w T1. Wyjaśnij, dlaczego Q1 v1 nie zwiększa liczności.
2. Ustal aktualne identyfikatory, liczność i średnią w T2. Oblicz zmianę średniej T2 minus T1.
3. Koleżanka w T2 wpisuje za Q3 zero, a Q4 nadal pomija. Oblicz jej średnią i wyjaśnij błąd.
4. Wyjaśnij różnicę między wycofaniem Q3 a nieukończeniem Q4. Napisz jedno zdanie, które poprawnie informuje o zmianie zestawu, nie sugerując zmiany stanu zdrowia.

Źródło terminologii: [HL7 FHIR R4B – ObservationStatus](https://hl7.org/fhir/R4B/codesystem-observation-status.html). Reguła włączania do średniej jest wyłącznie warunkiem ćwiczenia, nie zaleceniem klinicznym ani uniwersalną regułą FHIR.
