# 5.6. Dwa pola energii w TK (8 pkt)

**Cel:** rozpoznaj, czy wartość w keV opisuje detektor czy obraz, oraz rozstrzygnij, co oznacza brak pola w pełnym obiekcie i w skrócie eksportu.

**Teoria:** `Effective Bin Energy` (0018,936E) to opcjonalne pole makra detektora. `Monoenergetic Energy Equivalent` (0018,937C) dotyczy wygenerowanego obrazu i jest warunkowo wymagane, gdy odpowiednia pozycja `Image Type` lub `Frame Type` wskazuje `VMI`. Liczby mają wspólną jednostkę, nie wspólne znaczenie.

**Rozwiązany przykład:** fikcyjny detektor ma 50 keV w pierwszym polu, a odpowiadający mu opis obrazu VMI podaje 65 keV w drugim. To nie jest konflikt: pierwsza liczba dotyczy wiązki reprezentowanej przez detektor, druga obrazu. Żadna nie wystarcza do rozpoznania klinicznego.

## Zadanie

- **A:** pełna instancja klasycznego CT Image; czwarta wartość `Image Type` to `VMI`. Detektor ma 55 keV w (0018,936E), a obraz 55 keV w (0018,937C).
- **B:** pełna instancja tego samego typu, również VMI. W makrze detektora (0018,936E) brak. W opisie obrazu (0018,937C) jest 70 keV.
- **C:** pełna instancja tego samego typu, również VMI. Jest 60 keV w (0018,936E); w pełnym obiekcie nie ma (0018,937C).
- **D:** skrócony eksport takiego obrazu VMI wyświetla 60 keV z (0018,936E), ale o (0018,937C) nic nie mówi. Oryginału nie udostępniono.

1. Wyjaśnij zgodność wartości w A: czy dowodzi, że mamy dwie kopie tego samego pomiaru? (2 pkt)
2. Czy brak pola detektora w B stanowi naruszenie opisanego warunku obowiązkowości? Jaka energia obrazu jest podana? (2 pkt)
3. Co należy zgłosić dla C? Czy wolno przepisać 60 keV z detektora w miejsce brakującej energii obrazu? (2 pkt)
4. Czym D różni się od C i jaki materiał pozwoli rozstrzygnąć brak? (2 pkt)

[Makro detektora DICOM PS3.3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.2.2.html) · [Makro obrazu DICOM PS3.3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.8.15.3.12.html)
