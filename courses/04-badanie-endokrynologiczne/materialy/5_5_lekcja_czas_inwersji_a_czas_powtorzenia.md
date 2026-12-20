# 5.5. Czas inwersji a czas powtórzenia w metadanych MRI

**Cel:** przypiszesz dwa odcinki czasu na fikcyjnej osi i rozpoznasz, kiedy brak pola czasu inwersji wymaga wyjaśnienia.

## Teoria

W Enhanced MR DICOM **Inversion Times** (0018,9079) opisuje odstęp od środka impulsu odwracającego do środka impulsu wzbudzającego. **Repetition Time** (0018,0080) opisuje odstęp między kolejnymi wzbudzeniami tego samego obszaru objętości. Oba pola używają milisekund, ale liczą czas od innych zdarzeń. W makrze MR Modifier pole Inversion Times jest wymagane, gdy pierwsza wartość Frame Type to ORIGINAL, a Inversion Recovery ma wartość YES. Przy DERIVED i YES standard dopuszcza obecność tego pola, lecz ten warunek go nie wymaga. Sprawdzając brak, ustal najpierw, czy masz pełne metadane klatki wraz z właściwymi grupami funkcjonalnymi.

## Rozwiązany przykład

Na fikcyjnej osi środek impulsu odwracającego jest w chwili **0 ms**, środek wzbudzenia w **300 ms**, a następnego wzbudzenia tej samej objętości w **1 500 ms**. Czas inwersji to **300 − 0 = 300 ms**. Czas powtórzenia to **1 500 − 300 = 1 200 ms**. Liczba 1 500 to współrzędna na osi, nie odstęp między wzbudzeniami.

## Zrób samodzielnie

W drugim schemacie impulsy zaznaczono w chwili 100 ms (odwracający), 500 ms (wzbudzenie) i 2 000 ms (kolejne wzbudzenie tej samej objętości).

1. Oblicz czas inwersji i czas powtórzenia.
2. Masz dwa fikcyjne, kompletne wyciągi uwzględniające właściwe grupy funkcjonalne. W A: ORIGINAL i Inversion Recovery = YES. W B: DERIVED i Inversion Recovery = YES. W żadnym nie zapisano Inversion Times. W którym przypadku brak narusza opisany warunek? Czy brak oznacza 0 ms?

### Odpowiedź i uzasadnienie

1. **400 ms** czasu inwersji: 500 − 100. **1 500 ms** czasu powtórzenia: 2 000 − 500.
2. **W A.** Połączenie ORIGINAL i YES czyni pole wymaganym. W B nie jest ono wymagane przez ten warunek. W obu przypadkach brak wartości nie oznacza zera. Same czasy nie pozwalają rozpoznać tkanki ani choroby.

To ćwiczenie z czytania metadanych, bez ustawiania aparatu i bez prawdziwych obrazów. Źródła: DICOM PS3.3, [MR Timing and Related Parameters Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.2.html) i [MR Modifier Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.5.html).
