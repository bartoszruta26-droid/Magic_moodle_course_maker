# 5.11. Obraz pochodny nie musi powstać po zakończeniu badania

**Cel:** rozróżnisz dwa pierwsze człony ogólnego pola DICOM Image Type i wskażesz, jakiej informacji nadal brakuje.

## Teoria

Pierwszy człon pola Image Type (0008,0008) dotyczy pochodzenia pikseli: ORIGINAL, jeśli oparto je na danych źródłowych, albo DERIVED, jeśli uzyskano je z pikseli innych obrazów. Drugi człon dotyczy związku z badaniem: PRIMARY oznacza obraz utworzony jako bezpośredni wynik badania; SECONDARY oznacza obraz utworzony później. O pochodzeniu pikseli i o kontekście powstania trzeba więc mówić oddzielnie. Inne moduły dla określonych rodzajów obrazów mogą dodawać własne wymagania; tu omawiamy ogólną definicję, a nie walidujemy kompletnego pliku.

## Przykład rozwiązany

W fikcyjnym archiwum klatka A została otrzymana bezpośrednio podczas badania z danych źródłowych. W tym ogólnym opisie oba człony to **ORIGINAL, PRIMARY**. Klatka B została utworzona następnego dnia z pikseli A; oba człony to **DERIVED, SECONDARY**. Sam napis „DERIVED” nie pozwala ustalić daty utworzenia. Nie oznacza też, że obraz jest bezwartościowy, ani że pomiar zachował tę samą geometrię.

## Ćwiczenie samodzielne

Dla C wiadomo, że przekształcenie pikseli innego obrazu powstało bezpośrednio w ramach badania; dla D wiemy tylko, że przetworzono piksele innego obrazu, ale eksport nie zawiera informacji o związku czasowym z badaniem. Dla E zapisano, że dane z czujnika od razu pozyskano ze stratną kompresją, bez pośredniego obrazu. Czy z samej kompresji E można wywnioskować DERIVED? Wskaż, co wolno opisać dla C, D i E na podstawie tych danych.

## Odpowiedź i uzasadnienie

C: pochodzenie **DERIVED**, kontekst bezpośredniego wyniku **PRIMARY** w ogólnym modelu. D: **DERIVED**, nie ustalamy drugiego członu z samej informacji o pochodzeniu. E: zgodnie z opisanym w standardzie przypadkiem utraty informacji już przy pozyskaniu z czujnika pierwszy człon to **ORIGINAL**; cecha stratnej kompresji jest raportowana osobno. Wyraźnie zapisuj brak informacji, zamiast wnioskować o niej z innego pola. Przykład nie używa rzeczywistych obrazów i nie ocenia ich przydatności klinicznej.

Źródło: [DICOM PS3.3, General Image Module: Image Type i Lossy Image Compression](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.html#sect_C.7.6.1.1.2).
