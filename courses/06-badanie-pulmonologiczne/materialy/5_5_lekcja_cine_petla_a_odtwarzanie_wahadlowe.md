# 5.5. Pętla a odtwarzanie wahadłowe Cine

**Cel:** na podstawie metadanych i pozycji w odtwarzaniu rozpoznasz moment, w którym zmienia się kierunek prezentacji, a nie kierunek zmian w materiale źródłowym. Przykład dotyczy fikcyjnych ponumerowanych klatek, nie rzeczywistego USG ani diagnozy.

## Teoria

DICOM Cine Module opisuje preferowaną kolejność wyświetlania za pomocą pola Preferred Playback Sequencing (0018,1244). Wartość **0** oznacza pętlę (po ostatniej klatce program wraca do pierwszej). Wartość **1** oznacza odtwarzanie wahadłowe: po dojściu do końca program prezentuje zapisane klatki w odwrotnej kolejności, a potem znów do przodu. Na zwrocie nie dodajemy kopii klatki krańcowej. Pole jest opcjonalne i opisuje preferencję; nie dowodzi, jakie ustawienie zastosował konkretny odtwarzacz. Nie zmienia liczby zapisanych klatek ani ich numeracji w pliku.

## Rozwiązany przykład

Dla czterech klatek, od początku zapisu, pierwsze osiem wyświetleń to:

| Tryb | Numery źródłowe w kolejności wyświetlania |
|---|---|
| 0, pętla | 1, 2, 3, 4, 1, 2, 3, 4 |
| 1, wahadło | 1, 2, 3, 4, 3, 2, 1, 2 |

Piąte wyświetlenie przedstawia klatkę 1 albo 3, zależnie od trybu. W wahadle powrót z 4 do 3 nie znaczy, że w trakcie pozyskiwania danych po klatce 4 zarejestrowano nową klatkę 3.

## Zadanie

Plik ma pięć klatek. W ćwiczeniu odtwarzacz zaczyna od klatki 1, przestrzega wybranego trybu i pokazuje kolejne obrazy co 0,20 s; pierwszy obraz pojawia się w chwili 0 s. Dla obu trybów podaj numer źródłowy szóstego i jedenastego wyświetlenia. Podaj czas jedenastego wyświetlenia. Czy to czas pozyskania tej klatki?

## Odpowiedź i uzasadnienie

- Pętla: szóste wyświetlenie to klatka **1**, jedenaste to również **1**.
- Wahadło: kolejność to 1, 2, 3, 4, 5, **4**, 3, 2, 1, 2, **3**. Szóste wyświetlenie to 4, jedenaste to 3.
- Przed jedenastym obrazem jest dziesięć odstępów, więc czas w obu wariantach wynosi **2,00 s od startu odtwarzania**. To nie czas pozyskania obrazu. Do czasu w sekwencji źródłowej potrzebne są metadane czasowe, niezależne od użytego trybu odtwarzania.

Źródło: [DICOM PS3.3, C.7.6.5 Cine Module, tabela C.7-13](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.5.html).
