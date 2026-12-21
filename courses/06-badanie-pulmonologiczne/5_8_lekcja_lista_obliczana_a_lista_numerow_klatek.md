# 5.8. Lista obliczana klatek: trójka liczb nie jest listą trzech obrazów

**Cel:** rozwiniesz fikcyjne zakresy DICOM do numerów klatek źródłowych i wyjaśnisz, dlaczego górna granica nie zawsze jest ostatnią wybraną klatką.

## Teoria

`Simple Frame List (0008,1161)` podaje numery klatek wprost. `Calculated Frame List (0008,1162)` podaje trójki: **pierwsza klatka, górna granica, krok**. Liczymy klatki źródłowe od 1. Zaczynamy od pierwszej liczby i dodajemy dodatni krok tak długo, jak następna liczba nie przekracza granicy. Wybrane numery z kolejnych trójek mają rosnąć i się nie powtarzać.

## Przykład rozwiązany

W syntetycznym materiale z 20 klatkami trójka **(3, 14, 4)** daje klatki **3, 7, 11**. Następna byłaby 15, więc ją pomijamy. Nie ma klatki 14 w wyniku. Te same trzy klatki można zapisać jako bezpośrednią listę **[3, 7, 11]**. Błędne odczytanie trójki jako listy dosłownej dałoby inny zestaw.

## Zadanie samodzielne

Materiał źródłowy ma 25 syntetycznych klatek. Zapis obliczany zawiera trójki **(2, 8, 2)** i **(11, 17, 4)**.

1. Zapisz rozwinięcie każdej trójki i wspólną listę.
2. Która z górnych granic znajduje się na liście i dlaczego?
3. Czy z pominięcia klatki 17 wolno wnioskować, że brakowało jej w zapisie źródłowym?

## Odpowiedź i uzasadnienie

Pierwsza trójka daje **2, 4, 6, 8**, druga **11, 15**; wspólna lista to **[2, 4, 6, 8, 11, 15]**. Granica 8 występuje, bo 8−2 dzieli się przez 2. Granica 17 nie występuje, bo 17−11 nie dzieli się przez 4. To wybór podzbioru z istniejącego zapisu, nie dowód braku klatek ani zmiany w obrazie. W ćwiczeniu nie odczytujemy rzeczywistych materiałów klinicznych.

Źródła: [DICOM PS3.3, Frame Extraction Module](https://dicom.nema.org/medical/Dicom/current/output/chtml/part03/sect_C.12.3.html) i [DICOM PS3.4, Y.3.2 — zasady konstruowania zakresów](https://dicom.nema.org/medical/dicom/current/output/chtml/part04/sect_Y.3.2.html).
