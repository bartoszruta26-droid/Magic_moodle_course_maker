# 5.11. Wspólna seria nie oznacza tego samego obrazu

**Cel:** rozróżnij identyfikator serii od identyfikatora obiektu DICOM i zastosuj tę różnicę w odbiorze fikcyjnego eksportu. **Maksimum: 8 pkt.**

`Series Instance UID` identyfikuje serię, a `SOP Instance UID` identyfikuje konkretną instancję DICOM. Na przykład dwie karty z UID serii S i różnymi UID instancji X i Y są rekordami tej samej serii, ale nie odwołują się do tego samego obiektu. Nie porównujemy ich jedynie po numerze widocznym w przeglądarce.

| Wpis | Numer serii | UID serii | UID instancji |
| --- | ---: | --- | --- |
| A | 4 | P | I-1 |
| B | 4 | P | I-2 |
| C | 4 | Q | I-3 |
| D | 4 | P | I-1 |
| E | 4 | P | brak w wykazie |

Symbole są skrótami dydaktycznymi, nie rzeczywistymi UID. Przyjmij, że podane identyfikatory są prawidłowe; E pochodzi z niepełnego wykazu.

1. Pogrupuj wpisy według UID serii. Dlaczego numer „4” nie wystarcza do tego zadania? (2 pkt)
2. Które dwa wpisy wskazują tę samą instancję? Który wpis ma tę samą serię co A, ale inną potwierdzoną instancję? Co można stwierdzić o E? (3 pkt)
3. W eksporcie dwa rekordy A i D mają różną wielkość pliku. Czy zgodny UID dowodzi, że pliki są identyczne bajt w bajt? Jak można sprawdzić identyczność, mając oba fikcyjne pliki? Czy wynik tej próby potwierdza rozpoznanie kliniczne? (3 pkt)

Źródła: [DICOM PS3.3 General Series](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.3.html) i [SOP Common](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.12.html).
