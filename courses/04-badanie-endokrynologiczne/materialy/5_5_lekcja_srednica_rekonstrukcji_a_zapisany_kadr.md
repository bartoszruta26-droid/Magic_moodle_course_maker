# 5.5. Średnica rekonstrukcji MR a wymiar zapisanego kadru

**Cel:** obliczyć fizyczną szerokość zapisanego kadru i rozpoznać, kiedy nie można wyliczać odstępu pikseli ze średnicy rekonstrukcji.

## Teoria

W klasycznym module MR DICOM średnica rekonstrukcji (0018,1100) opisuje rozmiar obszaru wykorzystanego do rekonstrukcji, a niekoniecznie zapisanego prostokąta. Przy nieprzyciętym, niedopełnionym kwadratowym obrazie o kwadratowych pikselach można podzielić tę średnicę przez liczbę kolumn, aby otrzymać poziomy odstęp pikseli. Po przycięciu nie wolno zakładać tej równości.

Pole Pixel Spacing (0028,0030) podaje najpierw odstęp między środkami kolejnych wierszy, potem między środkami kolejnych kolumn, w mm. W tym ćwiczeniu przez pełną szerokość kadru rozumiemy liczbę kolumn razy drugi odstęp (z dwiema połówkami skrajnych pikseli). Odległość od środka pierwszej do środka ostatniej kolumny ma zamiast tego o jeden odstęp mniej.

## Przykład rozwiązany

Fikcyjny, nieprzycięty obraz: 240 × 240, średnica rekonstrukcji 240 mm, Pixel Spacing 1,0 / 1,0 mm. Pełna szerokość to 240 mm. Wycięto środkowych 160 kolumn bez ponownego próbkowania. Poziomy odstęp nadal wynosi 1,0 mm, a szerokość kadru to 160 mm. Dzielenie pierwotnych 240 mm przez 160 dałoby pozorne 1,5 mm, sprzeczne z tym, że tylko odcięto kolumny.

## Zadanie samodzielne

W fikcyjnym obrazie MR z obszaru rekonstrukcji o średnicy 256 mm zapisano kadrowany obraz o 120 wierszach, 160 kolumnach i Pixel Spacing 0,80 / 1,00 mm. Oblicz pełną szerokość i wysokość kadru oraz odległość między środkami skrajnych kolumn. Czy 256/160 daje poziomy odstęp?

## Odpowiedź i uzasadnienie

Szerokość to 160 × 1,00 = 160 mm, wysokość to 120 × 0,80 = 96 mm, a między środkami skrajnych kolumn jest 159 × 1,00 = 159 mm. Iloraz 256/160 = 1,60 mm miesza średnicę rekonstrukcji z liczbą kolumn po przycięciu. Dane pokazują geometrię zapisu, nie rozmiar narządu ani rozpoznanie.

Źródła: [DICOM PS3.3, moduł MR Image](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html) oraz [kolejność wartości odstępu pikseli, §10.7.1.3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_10.7.html).
