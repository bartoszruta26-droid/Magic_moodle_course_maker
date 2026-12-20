# Moduł 5.11. Priorytet regionu USG nie zastępuje skali osi

**Cel:** Dla nakładających się regionów rozpoznasz stosowalną kalibrację składowej piksela i osobno obliczysz odległość na podstawie skali osi.

Zadanie na umownych metadanych i schemacie, bez rzeczywistych obrazów. Maksymalnie **8 punktów**.

## Teoria i przykład

W DICOM bit 0 pola `Region Flags (0018,6016)` oznacza **wysoki priorytet przy 0** i **niski przy 1**. Reguła dotyczy kalibracji składowej wartości piksela w miejscu nakładania. Gdy jeden region nadpisuje wspólne bity, nie stosujemy tam kalibracji składowej regionu o niższym priorytecie. Przy takim nakładaniu dwóch regionów o równym priorytecie wybór kalibracji składowej jest nierozstrzygnięty. Bit 0 nie wybiera skali kierunków X i Y.

Przykład: w punkcie należącym do obu regionów A ma bit 0 równy 1, B ma bit 0 równy 0, a B nadpisuje wspólne bity. Stosujesz mapowanie składowej B. Jeśli dla obu regionów skala X wynosi 0,02 cm/piksel, poziomy odcinek o różnicy 10 współrzędnych ma **0,20 cm**, niezależnie od wyboru mapowania składowej.

## Zadanie

W fikcyjnej karcie M dwa regiony mają kompletne mapowania tej samej składowej piksela. B nadpisuje wspólne bity A w obszarze przecięcia.

| Region | Bit 0 | Skala X |
| --- | ---: | ---: |
| A | 1 | 0,04 cm/piksel |
| B | 0 | 0,04 cm/piksel |

Punkt P i dwa końce poziomego odcinka leżą w części wspólnej. Odcinek biegnie od x = 20 do x = 35. Karta N ma ten sam układ i skalę, lecz oba regiony mają bit 0 równy 0 i na wspólnych bitach nie da się ustalić pierwszeństwa.

1. Wskaż stosowalne mapowanie składowej dla P w karcie M. Co stało się z mapowaniem drugiego regionu w obszarze przecięcia?
2. Oblicz długość odcinka poziomego w M. Czy do rachunku trzeba użyć priorytetu?
3. Co można, a czego nie można wyznaczyć na karcie N?
4. Czy brak skali X w osobnej karcie można uzupełnić na podstawie bitu 0? Co zapiszesz w odpowiedzi zamiast zgadywać?

Źródło: [DICOM PS3.3, Region Flags](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.5.5.html#sect_C.8.5.5.1.3).
