# 5.11. Metoda źródłowa a typ wtórnego przechwycenia (DICOM)

**Cel:** z dwóch pól w przykładowym obiekcie Secondary Capture odczytasz, skąd pochodziła treść i jak utworzono jej kopię; nie pomylisz tej kopii z oryginalną serią.

## Teoria

Obiekt Secondary Capture (SC) może zawierać wtórnie zapisaną ilustrację. W module SC Equipment pole **Modality** `(0008,0060)` opisuje metodę pozyskania danych źródłowych i w tym module jest opcjonalne. **Conversion Type** `(0008,0064)` opisuje sposób konwersji do obiektu SC i jest wymagane. Przykładowe kody to `WSD` (stacja robocza) oraz `SD` (zeskanowany dokument). Pierwszego pola nie uzupełniamy na podstawie drugiego.

## Rozwiązany przykład

W fikcyjnym archiwum obiekt SC ma `Modality=CT` i `Conversion Type=WSD`. Odczyt: metadane wskazują TK jako metodę źródłową, a stację roboczą jako typ konwersji. To nie jest dowód, że mamy oryginalną serię z aparatu. Z tych dwóch pól nie wyznaczamy grubości przekroju ani nie odtwarzamy wartości jednostek Hounsfielda z widocznej szarości.

## Spróbuj samodzielnie

W obiekcie A zapisano `Modality=MR`, `Conversion Type=WSD`. W obiekcie B brak pola Modality, a `Conversion Type=SD`. Czy A i przykład rozwiązany mają ten sam rodzaj konwersji? Czy B można przypisać do TK lub MR? Czy którekolwiek z tych pól pozwala uznać A za pierwotną serię MR?

## Odpowiedź i uzasadnienie

A i przykład rozwiązany mają ten sam typ konwersji `WSD`, mimo różnych oznaczeń metody źródłowej. B oznaczono jako zeskanowany dokument; brak Modality nie pozwala wybrać między TK, MR ani inną metodą. A pozostaje obiektem SC: oznaczenie MR mówi o źródle, a nie o klasie obiektu czy kompletności serii.

Źródła: [DICOM PS3.3, C.8.6.1, tabela C.8-24](https://dicom.nema.org/medical/dicom/2026e/output/chtml/part03/sect_C.8.6.html#sect_C.8.6.1), [DICOM PS3.3, A.8](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_A.8.html). Dane i rekordy są fikcyjne; ćwiczenie nie dotyczy rozpoznawania zmian.
