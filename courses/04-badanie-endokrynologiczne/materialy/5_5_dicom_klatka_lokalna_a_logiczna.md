# 5.5. Numer klatki w pliku a numer w połączonym obrazie MR

**Cel:** wyznaczysz numer logiczny klatki w syntetycznym Enhanced MR i rozpoznasz lukę w niepełnym eksporcie.

## Teoria

DICOM może podzielić wieloklatkowy obraz na kilka instancji należących do jednej `Concatenation UID`. Każda instancja ma własne klatki liczone tu od 1. `Concatenation Frame Offset Number` (0020,9228) określa przesunięcie liczone od zera. W tej numeracji **numer logiczny = przesunięcie + numer lokalny**. `In-concatenation Number` wskazuje część, nie klatkę. Porównuj przesunięcia tylko pomiędzy częściami o tym samym identyfikatorze połączenia.

## Rozwiązany przykład

Część 1 ma przesunięcie 0 i cztery klatki, czyli numery logiczne 1–4. Część 2 ma przesunięcie 4 i trzy klatki, czyli numery 5–7. Lokalna klatka 2 w części 2 to klatka logiczna 4 + 2 = **6**. Sam napis „część 2” nie pozwoliłby uzyskać tej liczby.

## Ćwiczenie samodzielne

W ćwiczebnym eksporcie o wspólnym identyfikatorze widzisz część 1 (przesunięcie 0, pięć klatek) i część 3 (przesunięcie 9, cztery klatki). Części 2 nie ma w folderze.

1. Podaj numer logiczny lokalnej klatki 3 w części 3.
2. Wskaż przedział numerów, których ten folder nie zawiera pomiędzy widocznymi częściami.
3. Czy można z tego ustalić, czy brakujące klatki nigdy nie istniały lub jaki był ich obraz?

## Odpowiedź i uzasadnienie

1. Numer logiczny to **12**: 9 + 3.
2. Część 1 ma klatki **1–5**, a część 3 ma **10–13**; w tym zestawie nie ma numerów **6–9**. Nie ścieśniaj numeracji, żeby usunąć lukę.
3. Nie. Eksport może być niepełny, a przesunięcie nie opisuje treści klatek. Trzeba sprawdzić pełny zestaw i zgodność identyfikatora grupy. Żaden numer nie wystarcza do wyznaczenia czasu akwizycji ani rozpoznania.

**Źródło:** [DICOM PS3.3: Multi-frame Functional Groups Module, tabela C.7.6.16-1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html). Przykłady nie pochodzą z rzeczywistych badań.
