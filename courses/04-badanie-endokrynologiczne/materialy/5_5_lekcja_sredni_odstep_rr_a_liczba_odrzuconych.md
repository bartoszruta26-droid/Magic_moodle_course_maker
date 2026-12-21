# 5.5. MR: średni odstęp R–R a liczba odrzuconych odstępów

**Cel:** odróżnisz czas trwania odstępu od liczby odstępów w metadanych MR i nie pomylisz brakującego licznika z zerem.

## Teoria

W klasycznym module obrazu MR DICOM `Nominal Interval (0018,1062)` oznacza średni odstęp R–R użyty dla skanów, w milisekundach. `Intervals Rejected (0018,1084)` to liczba odrzuconych odstępów R–R; nie jest to czas. `Beat Rejection Flag (0018,1080)` informuje, czy stosowano sortowanie według długości cyklu, ale nie mówi samo w sobie, ile odstępów odrzucono. Te pola są typu 3, czyli opcjonalne. Identyczny średni odstęp nie dowodzi identycznego rozkładu czasów ani identycznej liczby odrzuceń.

## Rozwiązany przykład

W dwóch fikcyjnych rekordach A i B zapisano `Nominal Interval = 800 ms`. Dla A licznik odrzuceń wynosi 0, dla B wynosi 4. Średni odstęp jest ten sam, ale wynik licznika inny. Liczba 4 nie oznacza 4 ms i nie pozwala obliczyć całkowitego czasu odrzuconych odstępów, jeżeli nie znamy ich czasów trwania.

## Zadanie

W fikcyjnym rekordzie C średni odstęp wynosi 750 ms, flaga sortowania to `Y`, a pola `Intervals Rejected` nie ma. W rekordzie D wpisano ten sam średni odstęp oraz trzy odrzucenia. Jak opiszesz liczbę odrzuceń w C? Czy możesz uznać C i D za jednakowe pod względem jakości obrazu?

## Odpowiedź i uzasadnienie

W C wpisz **„nie podano liczby odrzuceń”**, nie „zero”; `Y` opisuje zastosowaną metodę, nie jej wynik liczbowy. W D podaj **trzy odrzucone odstępy**, nie trzy odrzucone obrazy. Te pola nie wystarczają do oceny jakości obrazów ani diagnozy. Ćwiczenie dotyczy wyłącznie czytania fikcyjnych metadanych.

Źródło: [DICOM PS3.3, tabela C.8-4, MR Image Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html#table_C.8-4).
