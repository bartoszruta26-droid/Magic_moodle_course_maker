# Klucz prowadzącego: projekcja i geometria ramki

Tor centralny ma różnicę współrzędnych (0,9,12) mm, a jego długość wynosi √(9²+12²)=15 mm. W przykładzie `SAMPLED/MAX_IP` tę długość zapisuje `Slice Thickness (0018,0050)`. To nie jest odstęp warstw źródłowych.

Współrzędne (1,5,7) mm dotyczą przecięcia promienia górnego lewego narożnika z płaszczyzną środkową próbkowanej objętości; trafiają do `Image Position (0020,0032)`. W tym przykładzie `Image Orientation (0020,0037)` odnosi się do kierunku promienia, który rzutuje środek płaszczyzny. Nie należy wpisywać do niego współrzędnych punktu narożnego.

Identyczny wynik operacji maksimum może pochodzić z różnych miejsc wzdłuż toru. Ani długość toru, ani punkt geometryczny narożnika nie określają położenia źródła maksymalnego sygnału.

## Kryteria, 8 pkt
- 2 pkt: różnica współrzędnych (0,9,12) i długość 15 mm (po 1 pkt).
- 1 pkt: prawidłowe przypisanie długości do Slice Thickness w podanym kontekście.
- 2 pkt: punkt (1,5,7) mm i przypisanie do Image Position (po 1 pkt).
- 1 pkt: wyjaśnienie, że Image Orientation w tym przykładzie opisuje kierunek promienia środka.
- 1 pkt: ten sam maksymalny sygnał nie ustala lokalizacji źródła.
- 1 pkt: 15 mm nie oznacza odstępu warstw źródłowych.

Akceptuj równoważne sformułowania i poprawny wzór z jednostką. Nie oceniaj diagnozy. [NEMA: opis SAMPLED/MAX_IP](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.2.html#sect_C.7.6.16.2.3.1).
