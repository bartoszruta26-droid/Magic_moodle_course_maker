# 5.6. Lekcja: seria obrazów a układ współrzędnych

**Cel:** rozpoznać wspólny układ przestrzenny w fikcyjnych danych i wskazać, czego wspólny identyfikator nie potwierdza.

## Teoria

W DICOM identyfikator **Series Instance UID** oznacza konkretną serię. **Frame of Reference UID** identyfikuje jej układ współrzędnych. Różne serie mogą korzystać z tego samego układu, tak jak dwie osobne mapy mogą używać tej samej siatki. Wspólny układ nie oznacza jednak tej samej rozdzielczości, identycznych pikseli ani pokrycia tego samego obszaru. Do ustalenia, gdzie leży konkretny piksel, potrzebne są dodatkowe dane o położeniu, kierunku osi i rozstawie pikseli.

## Przykład rozwiązany

Na papierowych mapach serii S1 i S2 widnieje ten sam układ R1. Lewy górny punkt pierwszej mapy zapisano jako (0, 0), a drugiej jako (10, 0) w umownych jednostkach. Punkty można porównać w układzie R1, ale lewy górny punkt nie oznacza tego samego miejsca na obu mapach. Pozycje różnią się o 10 jednostek wzdłuż pierwszej osi.

## Ćwiczenie samodzielne

Identyfikatory są fikcyjnymi skrótami, nie wartościami UID do użycia w systemie. Wszystkie karty mają ten sam napis „Badanie TK”.

| Seria | Układ współrzędnych | Oznaczony punkt |
| --- | --- | --- |
| S3 | R2 | (4, 7) |
| S4 | R2 | (9, 7) |
| S5 | R3 | (4, 7) |

1. Czy S3 i S4 są tą samą serią? Czy ich punkty można bezpośrednio porównać w podanym układzie? Podaj różnicę wzdłuż pierwszej osi.
2. Czy zgodność liczb (4, 7) na S3 i S5 potwierdza zgodność miejsca? Czego brakuje?
3. Czy z identyfikatorów R2 wiadomo, że S3 i S4 mają ten sam rozmiar piksela?

## Odpowiedź i uzasadnienie

1. To dwie serie, lecz oba punkty podano w R2. Różnica S4 minus S3 na pierwszej osi to **5 jednostek**.
2. Nie. Punkty opisano w różnych układach. Aby je porównać, trzeba znać zweryfikowaną relację między układami; sam wspólny napis o badaniu jej nie podaje.
3. Nie. Wspólny układ odniesienia pozwala opisywać położenie w tej samej przestrzeni, ale rozstaw pikseli trzeba ustalić osobno.

Materiał dotyczy opisu metadanych. Nie zawiera rzeczywistych obrazów ani wskazówek do interpretacji klinicznej.

[Program kursu](../course.md) · [DICOM PS3.3, C.7.4: Frame of Reference](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.4.html) · [DICOM PS3.3, C.7.6.2: Image Plane](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.2.html).
