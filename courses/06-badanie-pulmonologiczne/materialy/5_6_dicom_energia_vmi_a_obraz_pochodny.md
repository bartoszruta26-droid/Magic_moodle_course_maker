# 5.6. Energia obrazu VMI może opisywać źródło produktu pochodnego

**Cel:** rozpoznasz, kiedy wartość keV opisuje obraz VMI, a kiedy obraz VMI użyty jako źródło późniejszego produktu.

## Teoria

DICOM wiąże pole `Monoenergetic Energy Equivalent` (0018,937C) z typem obrazu lub klatki. Gdy odpowiednia pozycja typu ma wartość `VMI`, pole zawiera energię równoważną tego obrazu. Jeżeli typ to `MAT_REMOVED` lub `MAT_MODIFIED`, a źródłem był obraz VMI, podana wartość odpowiada energii **źródłowego obrazu VMI**. Nie pozwala przez to zmienić nazwy typu produktu pochodnego. Dla klasycznego CT sprawdza się czwartą wartość `Image Type`; dla Enhanced CT piątą `Image Type` obrazu albo `Frame Type` klatki.

## Rozwiązany przykład

W fikcyjnych danych obraz A ma właściwy typ `VMI` i pole energii **70 keV**. Obraz B ma typ `MAT_REMOVED`; zapis pochodzenia wskazuje obraz A jako źródło, a pole również pokazuje **70 keV**. Poprawny opis: „A jest obrazem VMI o energii równoważnej 70 keV. B jest produktem typu MAT_REMOVED wytworzonym ze źródła VMI 70 keV”. Taka sama liczba nie czyni z nich dwóch obrazów jednego typu.

## Ćwiczenie samodzielne

- C jest fikcyjną klatką Enhanced CT z piątą wartością `Frame Type = VMI` i energią 55 keV.
- D ma na tej pozycji `MAT_MODIFIED`, energię 55 keV i potwierdzony odsyłacz do C jako źródła.
- E pokazuje tylko energię 55 keV w skrócie eksportu, bez pola typu i odsyłacza.

Opisz C i D jednym zdaniem każde. Czy z E możesz odtworzyć typ lub pochodzenie obrazu? Jakich danych brakuje?

## Odpowiedź i uzasadnienie

C to klatka VMI o energii równoważnej 55 keV. D to klatka typu MAT_MODIFIED, dla której 55 keV opisuje wykorzystane źródło VMI. W E sama liczba nie określa ani typu, ani pochodzenia. Trzeba odczytać właściwą pozycję typu oraz zweryfikować informację o źródle w pełnych metadanych. Nie próbujemy na tej podstawie ustalać jakości obrazu ani rozpoznania.

**Źródło:** [DICOM PS3.3: Multi-energy CT Characteristics Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.8.15.3.12.html). Wszystkie dane są fikcyjne.
