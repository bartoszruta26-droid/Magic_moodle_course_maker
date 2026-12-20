# 5.6. TK: średnica zbierania danych a średnica rekonstrukcji

Moduł 5 · Tomografia komputerowa klatki piersiowej · 10 minut  
[Wróć do programu](../course.md) · [Rekonstrukcja a niezależna akwizycja](5_6_lekcja_rekonstrukcja_a_niezalezna_akwizycja.md)

**Cel:** wybierzesz prawidłowe pole metadanych do opisania obszaru zbierania danych, zakresu rekonstrukcji i odstępu między pikselami.

## Teoria

W module CT Image standardu DICOM `Data Collection Diameter` (0018,0090) oznacza średnicę obszaru, z którego zebrano dane. `Reconstruction Diameter` (0018,1100) opisuje średnicę obszaru użytego przy rekonstrukcji. Dla kwadratowego obrazu o kwadratowych pikselach, który nie został później przycięty ani uzupełniony, DICOM wskazuje zależność: **Pixel Spacing = Reconstruction Diameter / liczba kolumn**. To warunkowa zależność, nie zamiennik odczytu `Pixel Spacing` w każdym pliku.

## Przykład rozwiązany

W fikcyjnym obrazie średnica zbierania danych wynosi 500 mm, średnica rekonstrukcji 320 mm, a obraz ma 320 × 320 kwadratowych pikseli i nie był modyfikowany po rekonstrukcji. Odstęp wynosi **320/320 = 1,0 mm**. Podzielenie 500 przez 320 użyłoby do rachunku średnicy innego etapu.

## Zrób samodzielnie

A i B to dwa kwadratowe obrazy z tych samych fikcyjnych danych źródłowych. Oba mają **256 × 256** kwadratowych pikseli i nie zostały przycięte ani uzupełnione. Średnica zbierania danych to 500 mm, a średnice rekonstrukcji wynoszą: A **256 mm**, B **384 mm**.

1. Oblicz odstęp między środkami pikseli w A i B.
2. Ile milimetrów odpowiada 20 odstępom w każdym obrazie?
3. Po przycięciu B pojawia się plik o 160 kolumnach. Czy wystarczy podzielić pierwotne 384 mm przez 160, by ponownie ustalić skalę?

**Odpowiedź:** A: **1,0 mm** i **20 mm**. B: **1,5 mm** i **30 mm**. Nie dziel pierwotnej średnicy przez liczbę kolumn po przycięciu: nie zachodzi założenie o pełnym obrazie rekonstrukcji. Sprawdź `Pixel Spacing` zapisany dla danego obrazu; bez wiarygodnej skali nie przeliczaj na milimetry.

Ćwiczenie nie dotyczy nastaw skanera ani pomiarów klinicznych. Źródło: [DICOM PS3.3, C.8.2.1: CT Image Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.html#sect_C.8.2.1).
