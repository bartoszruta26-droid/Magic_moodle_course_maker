# 5.5. MR: wartość kąta odchylenia a flaga jego zmienności

[Wróć do programu](../course.md) · [Jasność a sekwencja](5_5_lekcja_jasnosc_a_sekwencja.md)

**Cel:** Z dwóch pól metadanych klasycznego obrazu MR oddzielisz zapisaną wartość kąta od informacji, czy zmieniano kąt podczas akwizycji.

## Teoria

W module **MR Image** standardu DICOM `Flip Angle` (0018,1314) opisuje kąt odchylenia wektora magnetyzacji w stopniach w stanie ustalonym. `Variable Flip Angle Flag` (0018,1315) informuje osobno, czy podczas akwizycji stosowano zmienność kąta: `Y` oznacza tak, a `N` nie. Oba pola mają tu typ 3, czyli są opcjonalne. Brak flagi nie jest równoważny `N`. Flaga `Y` nie podaje kolejności ani wartości poszczególnych kątów.

## Rozwiązany przykład

| Fikcyjny obraz | Flip Angle | Variable Flip Angle Flag |
|---|---:|---|
| A | 15° | Y |
| B | 15° | N |

W obu zapisano **15°**, ale tylko w A flaga mówi, że stosowano zmienność. Dla B zapisano brak zmienności. Nie opisuj A jako „wszystkie kąty miały 15°” i nie uznawaj akwizycji za jednakowe tylko dlatego, że oba pola liczbowe są równe.

## Ćwiczenie samodzielne

W obrazie C zapisano 20°, a flagi nie ma. W obrazie D jest `Y`, ale nie ma wartości kąta. W obrazie E jest `N`, lecz także bez wartości kąta. Dla każdego obrazu zapisz oddzielnie: co wiadomo o wartości i co wiadomo o zmienności.

## Odpowiedź i uzasadnienie

- **C:** wpisano 20°. Brak informacji o zmienności w tym polu, więc nie dopisujemy `N`.
- **D:** liczba nie jest podana. Flaga informuje, że stosowano zmienność, ale nie mówi, jakie były kąty.
- **E:** liczba nie jest podana. Flaga informuje, że nie stosowano zmienności, lecz z tego nie da się wyliczyć kąta.

To ćwiczenie dotyczy klasycznego modułu MR Image, nie odrębnych wymagań Enhanced MR. Nie służy do ustawiania aparatu ani do oceny klinicznej obrazu.

**Źródło:** [DICOM PS3.3, C.8.3.1, tabela C.8-4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html#table_C.8-4).
