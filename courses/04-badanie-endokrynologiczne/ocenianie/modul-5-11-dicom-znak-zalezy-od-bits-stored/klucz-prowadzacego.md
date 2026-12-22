# Klucz dla prowadzącego: bit znaku próbki

1. A: bit 11. B: bit 10. Pozycję wskazuje najwyższy spośród bitów zapisanych.
2. A: bit 11 to 0, więc odczyt to 2047. B: bit 10 to 1, więc 2047 − 2048 = −1. Ten sam wynik odczytu bez znaku nie oznacza tej samej interpretacji ze znakiem.
3. Twierdzenie jest błędne. W tym przykładzie tryb ze znakiem podano, ale trzeba jeszcze znać Bits Stored. W ogólnym przypadku trzeba też znać Pixel Representation. Sama zapisana liczba nie określa np. wartości w jednostce fizycznej ani jasności na ekranie.

## Rubryka (8 punktów)
- 2 pkt: po 1 pkt za każdą poprawną pozycję bitu.
- 2 pkt: wartość A i uzasadnienie bitem znaku 0, po 1 pkt.
- 2 pkt: wartość B i odjęcie 2048, po 1 pkt.
- 1 pkt: odrzucenie twierdzenia z podaniem Bits Stored w zadanym trybie.
- 1 pkt: poprawne ograniczenie interpretacji, np. brak niezależnego przeliczenia na jednostkę.

Punktuj rozumowanie na fikcyjnych liczbach. Klucz zachowaj oddzielnie od treści uczestnika.
