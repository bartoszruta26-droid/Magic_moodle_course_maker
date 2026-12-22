# 5.5. Oś kodowania fazy nie jest kierunkiem na ekranie

**Cel:** odczytaj metadaną określającą oś kodowania fazy w klasycznym obrazie MR, nie myląc jej z wymiarami obrazu, zwrotem ani orientacją wyświetlania.

## Teoria

W klasycznym module MR atrybut *In-plane Phase Encoding Direction* `(0018,1312)` wskazuje oś względem obrazu: `ROW` oznacza kodowanie fazy w wierszach, `COL` w kolumnach. To etykieta osi, a nie liczba elementów i nie znak kierunku. Nie mówi sama, czy zwrot był np. od przodu do tyłu, czy przeciwnie. Należy odróżnić układ zapisanej macierzy od obrazu obróconego w przeglądarce. Do odniesienia osi obrazu do układu anatomicznego potrzeba orientacji obrazu; sam wymiar matrycy jej nie podaje.

## Rozwiązany przykład

Dwa fikcyjne nagłówki obrazów mają po 192 wiersze i 256 kolumn oraz ten sam *Percent Phase Field of View* równy 80%. Pierwszy ma `ROW`, drugi `COL`. Można stwierdzić, że różnią się osią kodowania w układzie zapisanych obrazów, mimo zgodności wymiarów i odsetka. Nie można z tych liczb ustalić anatomicznego zwrotu kodowania ani liczby zebranych linii.

## Samodzielna praktyka

| Fikcyjna karta | Wiersze × kolumny | (0018,1312) | Co pokazuje przeglądarka |
|---|---:|---|---|
| A | 192 × 256 | COL | Bez obrotu |
| B | 192 × 256 | COL | Ten sam zapisany obraz, podgląd obrócony o 90° |
| C | 192 × 256 | Brak | Inny obraz, bez obrotu |

1. Czy obrót zmienia treść zapisanego pola w B? Czy do ustalenia tego potrzebna jest diagnoza lub ocena obrazu?
2. Czy można przepisać `COL` do karty C na podstawie zgodnych wymiarów?
3. Czy samo `COL` odróżnia przeciwne zwroty na tej samej osi?

## Odpowiedź i uzasadnienie

A i B zachowują `COL`; różni je jedynie prezentacja. Do rozstrzygnięcia wystarczy wiedza, że obrót dotyczy widoku, a nie zmiany zapisanego obrazu. W C pole jest niepodane; nie kopiujemy wartości z A. Pole klasycznego modułu jest opcjonalne, więc brak nie dowodzi też, że nie stosowano kodowania fazy. Samo `COL` nie odróżnia przeciwnych zwrotów.

Źródła: [DICOM PS3.3, C.8.3.1, MR Image Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html) i [C.7.6.2, orientacja zapisanego obrazu](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.2.html). Przykłady to fikcyjne nagłówki bez obrazów i danych pacjentów; nie służą do ustawiania skanera ani rozpoznania.
