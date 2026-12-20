# 5.5. Oś kodowania fazy w obrazie a kierunek anatomiczny

**Cel:** połączyć etykietę osi kodowania fazy z orientacją fikcyjnej klatki MRI, nie dopisując kierunku o nieznanym znaku.

## Teoria

W makrze geometrii Enhanced MR wartość `ROW` albo `COLUMN` pola In-plane Phase Encoding Direction odnosi się do osi wiersza lub kolumny klatki. Sama w sobie nie podaje osi anatomicznej. Do odczytania osi potrzebna jest orientacja klatki: `Image Orientation (Patient)` podaje najpierw wektor wzdłuż wiersza, potem wektor wzdłuż kolumny. Dla BIPED dodatnia oś x wskazuje lewą stronę, dodatnia y stronę tylną, a dodatnia z kierunek ku głowie. Etykieta `ROW` lub `COLUMN` wybiera oś, ale nie rozstrzyga znaku samego kodowania fazy.

## Przykład rozwiązany

Fikcyjna klatka A ma wektor wiersza (1, 0, 0), wektor kolumny (0, 1, 0) i etykietę `ROW`. Oś kodowania pokrywa się z anatomiczną osią lewo–prawo. Klatka B ma wiersz (0, 1, 0), kolumnę (−1, 0, 0), również `ROW`. W B zgodna oś to przód–tył. Ten sam napis `ROW` nie zapewnia więc tej samej osi w ciele.

## Ćwiczenie samodzielne

- C: wiersz (1, 0, 0), kolumna (0, 0, 1), pole `COLUMN`.
- D: wiersz (1, 0, 0), kolumna (0, 0, −1), pole `COLUMN`.
- E: pole `ROW`, ale nie ma wiarygodnych danych o orientacji klatki.

Wskaż oś anatomiczną w C i D. Czy odwrócony wektor kolumny dowodzi odwrócenia polaryzacji kodowania? Co można bezpiecznie zapisać dla E?

## Odpowiedź i uzasadnienie

W C i D wybieramy oś głowa–stopy. Wektory kolumn wskazują przeciwne zwroty osi obrazu względem ciała, lecz sama etykieta `COLUMN` nie ustala polaryzacji kodowania. W E możemy zapisać tylko „oś wiersza klatki”; nie ma podstawy do przypisania jej do osi anatomicznej. To ćwiczenie dokumentacji technicznej, nie interpretacji zmian na obrazie.

Źródła: [DICOM PS3.3, MR FOV/Geometry Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.3.html) oraz [Image Plane Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.2.html).
