# 5.6. Kiedy sprawdzić energię obrazu VMI? (8 pkt)

**Cel:** dobierz odpowiednie pole i pozycję znacznika DICOM zamiast wyszukiwać napis „VMI” w całym opisie.

**Teoria:** w klasycznym CT liczy się czwarta wartość `Image Type`; w Enhanced CT piąta w `Image Type` obrazu albo w `Frame Type` klatki. Gdy odpowiednia wartość to VMI, sprawdza się właściwą sekwencję opisu i energię monoenergetyczną obrazu (0018,937C).

**Rozwiązany przykład:** klasyczne CT z `Image Type[4] = VMI` i energią 72 keV w wymaganej sekwencji spełnia ten konkretny warunek. Nie sprawdziliśmy innych wymagań DICOM.

## Zadanie

Porównaj trzy fikcyjne przypadki. Indeksy liczone są od 1.

- **A:** pełna instancja klasycznego CT. `Image Type[4] = VMI`. Jest wpis 61 keV w polu energii detektora, ale brak energii obrazu w wymaganej sekwencji.
- **B:** pełne metadane klatki Enhanced CT. `Frame Type[5] = VMI`. W sekwencji cech obrazu pole (0018,937C) zawiera 67 keV.
- **C:** wyciąg z Enhanced CT. W tytule serii widnieje „VMI 65”, a wyciąg nie zawiera piątej wartości typu obrazu ani typu klatki.

1. Wskaż odczytaną pozycję właściwą dla A i oceń obecność energii obrazu. (2 pkt)
2. Wskaż pozycję właściwą dla B i oceń, czy konkretny warunek został spełniony. (2 pkt)
3. Wyjaśnij, czego nie można rozstrzygnąć w C. Wskaż potrzebny dowód. (2 pkt)
4. Zaproponuj dwie poprawki do wadliwej reguły „jeżeli gdziekolwiek jest VMI i dowolna liczba keV, zalicz cały obiekt”. (2 pkt)

[Źródło: DICOM PS3.3, charakterystyka wieloenergetyczna TK](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.8.15.3.12.html).
