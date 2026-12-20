# 5.6. Posuw stołu na obrót a współczynnik pitch w TK

**Cel:** obliczysz współczynnik pitch z dwóch pól DICOM i wyjaśnisz, dlaczego identyczny posuw stołu nie wystarcza do porównania.

## Teoria

W zapisie spiralnej akwizycji TK **Table Feed per Rotation** (0018,9310) opisuje przesunięcie stołu podczas pełnego obrotu źródła, w milimetrach. **Total Collimation Width** (0018,9307) to całkowita szerokość kolimacji dla akwizycji, też w milimetrach. **Spiral Pitch Factor** (0018,9311) jest ilorazem pierwszej i drugiej wielkości. Jednostki się skracają. W mianowniku nie podstawia się grubości pojedynczej zrekonstruowanej warstwy.

## Rozwiązany przykład

W dwóch fikcyjnych rekordach posuw wynosi 18 mm na obrót. W A całkowita szerokość kolimacji to 24 mm, a w B 12 mm. Pitch wynosi odpowiednio **18/24 = 0,75** i **18/12 = 1,50**. Stół przemieszcza się w obu przypadkach o tyle samo na obrót, ale względem szerokości akwizycji pokonuje inną część tej szerokości.

## Zrób samodzielnie

| Rekord | Posuw na obrót | Całkowita szerokość kolimacji | Grubość zrekonstruowanej warstwy |
|---|---:|---:|---:|
| C | 16 mm | 20 mm | 2 mm |
| D | 24 mm | 30 mm | 3 mm |
| E | 24 mm | brak w dostępnym wyciągu | 3 mm |

1. Oblicz pitch dla C i D. Czy jest taki sam pomimo różnych posuwów?
2. Czy możesz odtworzyć pitch dla E z podanych wartości? Czy zgodność pitch dla C i D wystarcza do stwierdzenia, że rekonstrukcje mają tę samą geometrię albo że dawka była ta sama?

### Odpowiedź i uzasadnienie

1. **C: 16/20 = 0,80. D: 24/30 = 0,80.** Oba składniki drugiego ilorazu wzrosły w tej samej proporcji.
2. **Nie.** Dla E brakuje właściwego mianownika; 3 mm to grubość warstwy, nie całkowita szerokość kolimacji. Zgodność pitch potwierdza tylko zgodność stosunku. Już w tabeli grubość warstw C i D jest różna. Sam iloraz nie wyznacza geometrii rekonstrukcji ani dawki.

Dane są fikcyjne. To nauka odczytu metadanych, nie instrukcja ustawiania tomografu ani oceny dawki. Źródło: [DICOM PS3.3, CT Table Dynamics Macro, § C.8.15.3.4.1](https://dicom.nema.org/medical/dicom/2026a/output/chtml/part03/sect_C.8.15.3.4.html).
