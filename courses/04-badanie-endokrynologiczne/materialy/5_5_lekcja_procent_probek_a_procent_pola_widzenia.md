# 5.5. Procent próbkowania a procent pola widzenia w MR

**Cel:** rozpoznasz mianownik każdego z dwóch procentów w klasycznych metadanych MR i sprawdzisz, czy identyczne liczby opisują to samo.

## Teoria

W DICOM Percent Sampling (0018,0093) opisuje odsetek pozyskanych linii macierzy akwizycji. Percent Phase Field of View (0018,0094) opisuje stosunek wymiaru pola widzenia w kierunku kodowania fazy do wymiaru w kierunku kodowania częstotliwości. Obie liczby są w procentach, ale pierwsza porównuje liczby linii, druga wymiary przestrzenne. [DICOM PS3.3: MR Image Module, tabela C.8-4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html).

## Przykład rozwiązany

Fikcyjna karta podaje 150 z 200 linii odniesienia oraz pole widzenia 180 mm w kierunku fazy i 240 mm w kierunku częstotliwości. Oba ilorazy wynoszą 75%, ale jeden powstał z 150/200, drugi z 180/240. Równa wartość nie upoważnia do opisania obu jako odsetka pozyskanych linii.

## Ćwiczenie samodzielne

Tabela zawiera liczby umowne wystarczające do rachunku dydaktycznego. Nie jest konfiguracją skanera.

| Wpis | Linie pozyskane / odniesienie | Pole fazy / pole częstotliwości |
| --- | ---: | ---: |
| A | 144 / 180 | 160 / 200 mm |
| B | 135 / 180 | 160 / 200 mm |
| C | 144 / 180 | brak / 200 mm |

1. Oblicz oba procenty tam, gdzie dane wystarczają.
2. Dla A i B wskaż, który parametr pozostaje taki sam.
3. Czy w C wolno zastąpić brakujący procent pola widzenia procentem próbkowania, bo w A były równe?

## Odpowiedź i uzasadnienie

1. **A:** 80% próbkowania i 80% pola fazy. **B:** 75% próbkowania i 80% pola fazy. **C:** 80% próbkowania; procentu pola fazy nie da się ustalić z tabeli.
2. W A i B równe jest **Percent Phase Field of View**, nie Percent Sampling.
3. **Nie.** Taki wpis zamieniłby brak wymiaru pola fazy na domysł oparty na innym ilorazie. Nie wynika z tego również, że jakość obrazu, rozdzielczość lub liczba pikseli są takie same.

Fikcyjne metadane; bez obrazów, sterowania urządzeniem i interpretacji klinicznej. [Program kursu](../course.md).
