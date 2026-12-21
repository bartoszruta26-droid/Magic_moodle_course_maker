# 5.6. Średnica obszaru akwizycji nie jest skalą gotowego obrazu

**Cel:** rozpoznaj, z której średnicy wolno obliczyć rozstaw pikseli w określonym przypadku i kiedy trzeba odczytać geometrię bezpośrednio.

## Teoria

W module CT Image standard DICOM rozróżnia `Data Collection Diameter`, średnicę obszaru zebrania danych, oraz `Reconstruction Diameter`, średnicę obszaru użytego do rekonstrukcji. Dla kwadratowego obrazu z kwadratowymi pikselami, bez kadrowania i bez dopełnienia, standard wskazuje zależność: rozstaw = średnica rekonstrukcji podzielona przez liczbę wierszy (tu równą liczbie kolumn). Jeżeli obraz przycięto, dopełniono albo warunki są nieznane, nie zastępuj rzeczywistych metadanych `Pixel Spacing` tym skrótem. Rozstaw pikseli nie mierzy sam z siebie zdolności rozróżniania szczegółów.

## Rozwiązany przykład

W fikcyjnym obrazie A zebrano dane z obszaru o średnicy 420 mm, użyto średnicy rekonstrukcji 320 mm, a macierz bez kadrowania ma 400 × 400 pikseli. Rozstaw to 320/400 = **0,8 mm**, nie 420/400 = 1,05 mm. Obie średnice odpowiadają na różne pytania.

## Ćwiczenie samodzielne

- B: średnica akwizycji 420 mm, średnica rekonstrukcji 240 mm, kwadratowe piksele, 400 × 400, bez przycięcia i dopełnienia.
- C: jak B, ale po rekonstrukcji przycięto obraz do 300 × 300, bez przeskalowania.

Oblicz rozstaw dla B. Czy dla C należy użyć 240/300? Jeżeli metadane C podają nadal 0,6 mm, jak wyjaśnisz wynik bez zakładania, że zmieniła się szczegółowość danych?

## Odpowiedź i uzasadnienie

B ma **0,6 mm**. W C skrót 240/300 nie obowiązuje: przycięcie usuwa piksele, nie wprowadza samoczynnie nowego odstępu między sąsiednimi zachowanymi pikselami. Przy zadanym braku przeskalowania pozostające 0,6 mm jest spójne z metadanymi. Gdy brak informacji o obróbce i skali, nie zgaduj z samej macierzy. To rachunek na fikcyjnych rekordach; nie ocenia obrazu, dawki ani wskazań do TK.

Źródło: [DICOM PS3.3, General CT Image Module: Data Collection Diameter, Reconstruction Diameter](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.html#table_C.8-3).
