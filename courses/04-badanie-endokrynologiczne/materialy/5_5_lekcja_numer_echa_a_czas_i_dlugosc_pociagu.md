# 5.5. Numer echa nie jest czasem echa ani długością pociągu

**Cel:** w uproszczonych metadanych klasycznego obrazu MR odróżnisz numer echa, czas w milisekundach i liczbę linii k-space. Porównujemy fikcyjne opisy obrazów, bez wniosków diagnostycznych ani doboru protokołu.

## Teoria

W DICOM MR Image Module te trzy atrybuty odpowiadają na różne pytania:

| Atrybut | Co opisuje | Jednostka lub typ informacji |
|---|---|---|
| Echo Number(s) (0018,0086) | Numer echa użytego do wygenerowania obrazu; w segmentowanym k-space numer efektywny | numer, nie czas |
| Echo Time (0018,0081) | Czas od środka impulsu wzbudzenia do szczytu właściwego echa; w segmentowanym k-space do szczytu echa pokrywającego środek k-space | ms |
| Echo Train Length (0018,0091) | Liczba linii k-space uzyskanych na jedno wzbudzenie dla obrazu | liczba linii |

Echo Number(s) jest opcjonalny (typ 3). Jeśli go brakuje, sam Echo Time nie zastąpi numeru. Nie da się także wyliczyć odstępu między echami przez podzielenie czasu przez liczbę linii.

## Rozwiązany przykład

W dwóch fikcyjnych zapisach Echo Number(s) = 3. W A Echo Time = 36 ms i Echo Train Length = 12. W B Echo Time = 48 ms i Echo Train Length = 8. Numer echa jest taki sam; czas różni się o 12 ms, a liczba linii na wzbudzenie o 4. To nie daje odstępu między kolejnymi echami ani liczby obrazów. Nie uzasadnia też traktowania zapisów jako obrazów o identycznych warunkach.

## Zadanie

Porównaj trzy opisy. Które zapisy mają ten sam czas echa? W których możesz porównać numer echa? Czy możesz obliczyć odstęp między echami albo liczbę obrazów?

| Zapis | Echo Number(s) | Echo Time | Echo Train Length |
|---|---:|---:|---:|
| P | 2 | 40 ms | 10 |
| Q | 4 | 40 ms | 10 |
| R | brak pola | 60 ms | 10 |

## Odpowiedź i uzasadnienie

P i Q mają ten sam czas echa, ale inne jego numery: 2 i 4. Numer R pozostaje nieznany na podstawie tych pól. Wszystkie trzy wpisy podają po 10 linii k-space na wzbudzenie dla obrazu. Nie wynika z tego liczba obrazów ani odstęp między echami: nie podano położenia szczytów kolejnych ech w jednej serii. Porównanie dotyczy tylko przepisanych pól, nie pełnej zgodności obiektu.

Źródło: [DICOM PS3.3, C.8.3.1 MR Image Module, tabela C.8-4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html#table_C.8-4).
