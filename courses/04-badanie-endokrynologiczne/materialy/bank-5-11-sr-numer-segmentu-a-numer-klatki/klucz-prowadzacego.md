# Klucz: numer segmentu a numer klatki w DICOM SR

1. **2 pkt:** `Referenced Segment Number (0062,000B)` (1 pkt) = **3** (1 pkt), z odwołaniem do instancji N.
2. **2 pkt:** `Referenced Frame Number (0008,1160)` (1 pkt) = **3** (1 pkt), z odwołaniem do tej samej instancji.
3. **2 pkt:** pierwsze odwołanie wskazuje segment 3 (1 pkt), w fikcyjnych danych obecny w klatkach 2 i 6, a nie w klatce 3 (1 pkt).
4. **2 pkt:** nie (1 pkt), numer klatki dotyczy wskazanej instancji N; związku z konkretnym obrazem źródłowym nie ustala się z samego numeru (1 pkt).

Suma: 8 pkt. Za poprawne rozróżnienie nazw pól przyznaj punkty nawet bez numerycznych tagów. Użyto fikcyjnych danych, bez wnioskowania klinicznego.
