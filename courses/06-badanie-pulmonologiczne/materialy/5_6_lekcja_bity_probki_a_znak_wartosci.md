# 5.6. Lekcja: te same bity próbki, inny znak wartości

**Cel:** odczytać umowną próbkę z bitów z zapisem bez znaku i ze znakiem oraz oddzielić to od przeliczenia na skalę TK.

## Teoria

DICOM rozróżnia miejsce zarezerwowane dla próbki (*Bits Allocated*), liczbę bitów zawierających jej wartość (*Bits Stored*) i sposób interpretacji (*Pixel Representation*). W zapisie bez znaku bity opisują liczbę nieujemną. W zapisie uzupełnieniowym do dwóch znak zależy od najwyższego bitu **wśród bitów próbki**, nie od końca całego pola. W tym papierowym modelu używamy 12 bitów wartości, niezależnie od 16-bitowego pola. Jeśli najwyższy z 12 bitów jest ustawiony, od liczby odczytanej bez znaku odejmujemy `2¹² = 4096`, aby uzyskać wartość ze znakiem.

## Przykład rozwiązany

Próbka `1111 1111 1111` oznacza **4095** bez znaku i **−1** ze znakiem. Te same bity nie oznaczają więc automatycznie tych samych liczb. Dopiero po ich poprawnym odczycie można zastosować oddzielne metadane przeliczenia wartości zapisanej na wybraną skalę obrazu.

## Ćwiczenie samodzielne

W każdej karcie zapisano po 12 bitów wartości:

| Karta | Bity próbki |
| --- | --- |
| A | `1000 0000 0000` |
| B | `0000 0000 0101` |

1. Podaj wartość każdej próbki w zapisie bez znaku i ze znakiem.
2. W karcie C podano te same bity co w A, ale brak informacji o reprezentacji. Czy można wybrać jedną wartość? Czy z samego odczytu bitów można podać wartość w HU?

## Odpowiedź i uzasadnienie

1. **A: 2048 bez znaku, −2048 ze znakiem**, bo `2048 − 4096 = −2048`. **B: 5 w obu zapisach**, bo bit znaku ma wartość zero.
2. Nie można wybrać reprezentacji na podstawie samych bitów. Nie można też podać HU bez informacji o odpowiednim przeliczeniu. To odrębne kroki: najpierw liczba zapisana, potem skala.

To zadanie dotyczy metadanych i arytmetyki. Nie wczytuje rzeczywistych badań ani nie służy do ich interpretacji.

[Program kursu](../course.md) · [DICOM PS3.5, załącznik D: reprezentacja danych pikselowych](https://dicom.nema.org/Medical/dicom/current/output/chtml/part05/chapter_D.html).
