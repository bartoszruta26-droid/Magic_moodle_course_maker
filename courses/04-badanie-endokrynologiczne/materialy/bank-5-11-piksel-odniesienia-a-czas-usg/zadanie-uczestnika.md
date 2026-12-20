# Zadanie oceniane: Początek regionu, piksel odniesienia i czas

Moduł 5.11 · Zasady interpretacji badań obrazowych · 8 pkt · ok. 15 minut  
[Wróć do programu](../../course.md)

## Teoria i przykład

W module kalibracji regionu USG DICOM pozycja `Reference Pixel X0` jest liczona względem lewego krańca regionu `Region Location Min X0`, a nie względem początku całego obrazu. Jeżeli ten kraniec ma współrzędną 100, a piksel odniesienia ma offset 20, w całym obrazie odniesienie wypada przy **x = 120**. Gdy wartość odniesienia to **0 s**, a `Physical Delta X` wynosi **0,010 s/piksel**, punkt o x = 130 ma wartość **+0,100 s**, bo leży 10 pikseli na prawo od odniesienia. Jednostkę trzeba odczytać z kalibracji tego regionu.

## Zadanie

W tabeli są dwa fikcyjne regiony. Krawędzie są w pikselach całego obrazu, offsety odnoszą się do początku danego regionu. Punkt P ma **x = 245** i należy do **regionu B**; w tym ćwiczeniu nie nakłada się na region A.

| Pole | Region A | Region B |
|---|---:|---:|
| Region Location Min X0 | 30 | 200 |
| Reference Pixel X0 | 10 | 40 |
| Reference Pixel Physical Value X | 0 s | 0,10 s |
| Physical Delta X | 0,020 s/piksel | 0,005 s/piksel |

1. Podaj współrzędne globalne obu pikseli odniesienia. **2 pkt**
2. Oblicz offset P od piksela odniesienia B, następnie wartość czasu w P. Pokaż rachunek. **3 pkt**
3. Wyjaśnij, dlaczego nie wolno użyć kroku z A, chociaż obie osie są w sekundach. **1 pkt**
4. Jeżeli w wyciągu dla B brakuje wartości fizycznej przy pikselu odniesienia, co nadal można policzyć, a czego nie można wpisać zgodnie z danymi? **2 pkt**

Źródło: [DICOM PS3.3, C.8.5.5: US Region Calibration Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.5.5.html). Obraz i liczby są fikcyjne; nie służą ocenie klinicznej.
