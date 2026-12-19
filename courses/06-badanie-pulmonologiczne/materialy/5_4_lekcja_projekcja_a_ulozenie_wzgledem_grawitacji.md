# 5.4. Kierunek projekcji a ułożenie względem grawitacji

**Cel:** w metryce fikcyjnego zdjęcia RTG rozdzielisz informację o kierunku projekcji od informacji o ułożeniu modelu. Nie analizujemy obrazów pacjentów ani nie wykonujemy zdjęć.

## Teoria

Skróty **AP** i **PA** opisują relację kierunku projekcji do modelu: AP to przednio-tylna, PA to tylno-przednia. To inne pytanie niż „czy model był ustawiony pionowo, półpionowo czy leżał?”. W module DICOM DX Positioning projekcję można zapisać w `View Code Sequence` (0054,0220); orientację względem grawitacji opisuje `Patient Orientation Code Sequence` (0054,0410). To drugie pole nie jest tym samym co atrybut `Patient Orientation` (0020,0020), mimo podobnej nazwy.

## Rozwiązany przykład

Dwie papierowe metryki opisują **AP, pionowo** i **AP, leżąco**. Kierunek projekcji jest w obu taki sam, lecz ułożenie jest różne. Gdyby na trzeciej metryce zostało tylko **AP**, można by podać kierunek, ale nie odtworzyć ułożenia względem grawitacji z samego skrótu.

## Samodzielna praktyka

| Karta | Projekcja | Orientacja względem grawitacji |
| --- | --- | --- |
| A | AP | półpionowo |
| B | PA | półpionowo |
| C | PA | nie zapisano |

1. Co jest wspólne, a co różne na kartach A i B?
2. Czy można potwierdzić, że B i C opisują identyczne warunki? Napisz jedno zdanie, które nadawałoby się jako komentarz do fikcyjnej dokumentacji.

### Odpowiedź i uzasadnienie

A i B mają tę samą udokumentowaną orientację półpionową, ale różną projekcję. B i C mają tę samą projekcję, lecz dla C nie udokumentowano orientacji. Poprawny komentarz: „Projekcja PA w obu zapisach. Ułożenie półpionowe potwierdzono tylko dla B; ułożenie w C nieznane.” Brak opisu nie oznacza, że model leżał, ani że był ustawiony tak samo jak w B.

Źródła: [DICOM PS3.3, C.8.11.5: moduł pozycjonowania DX](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.11.5.html) i [DICOM PS3.16, CID 19: orientacja względem grawitacji](https://dicom.nema.org/medical/dicom/current/output/chtml/part16/sect_CID_19.html).
