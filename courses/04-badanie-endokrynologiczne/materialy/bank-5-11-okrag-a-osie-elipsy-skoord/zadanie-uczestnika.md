# 5.11. Okrąg i elipsa w adnotacji DICOM SCOORD

**Cel:** odczytaj punkty zależnie od typu figury i odróżnij jednostki obrazu od długości fizycznej. **Maksimum: 8 pkt.**

## Przypomnienie

W SCOORD pary oznaczają współrzędne obrazu w kolejności (kolumna, wiersz). Typ `CIRCLE` opisuje środek i punkt na okręgu. Typ `ELLIPSE` opisuje najpierw oba końce osi większej, potem oba końce osi mniejszej. Zobacz [DICOM PS3.3, C.18.6.1.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.6.html#sect_C.18.6.1.2).

## Zadanie

Na fikcyjnej siatce 100 × 100 odczytano:

| Rekord | Typ | Pary w zapisanej kolejności |
| --- | --- | --- |
| A | CIRCLE | (20, 20), (23, 24) |
| B | ELLIPSE | (10, 20), (30, 20), (20, 16), (20, 24) |
| C | ELLIPSE | (20, 20), (25, 20) |

1. Podaj środek, promień i średnicę A w jednostkach siatki.
2. Podaj środek i długości dwóch osi B. Wskaż pary, z których odczytałeś każdą oś.
3. Wyjaśnij, dlaczego C nie opisuje poprawnie elipsy. Czy można samodzielnie zmienić jego typ na `CIRCLE`?
4. Czy te współrzędne wystarczają do podania długości w milimetrach?
