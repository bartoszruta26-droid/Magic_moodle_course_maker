# 5.5. Czy dwa pola w raporcie MR zostały zamienione? (8 pkt)

**Cel:** oblicz dwa wskaźniki z właściwymi mianownikami i rozpoznaj, gdzie raport zamienił wartości lub wpisał coś, czego nie da się ustalić.

**Teoria.** W klasycznym module MR Image Percent Sampling (0018,0093) jest procentem linii macierzy akwizycji, które pozyskano. Percent Phase Field of View (0018,0094) porównuje wymiar pola widzenia w kierunku fazy do wymiaru w kierunku częstotliwości. Nie są wzajemnie zamienne. [DICOM PS3.3, tabela C.8-4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html).

**Przykład rozwiązany.** Fikcyjna karta ma 120 z 160 linii oraz pole 150 mm w fazie i 200 mm w częstotliwości. Oba pola przyjmują 75%, dlatego ta jedna karta nie odróżnia pomyłki kolejności od prawidłowego eksportu. Do testu przyda się karta z dwiema różnymi wartościami.

**Ćwiczenie.** Liczby poniżej są wystarczające do rachunku i nie są instrukcją ustawiania urządzenia.

| Karta | Pozyskane linie / odniesienie | Pole fazy / pole częstotliwości | Wydruk: Sampling / Phase FOV |
| --- | ---: | ---: | ---: |
| A | 192 / 256 | 144 / 240 mm | 60% / 75% |
| B | 180 / 240 | 180 / 240 mm | 75% / 75% |
| C | brak / 200 | 180 / 240 mm | 75% / 75% |

1. Oblicz i podpisz obie wartości dla A; opisz błąd wydruku. (3 pkt)
2. Sprawdź B i wyjaśnij, dlaczego jego poprawny wynik nie wystarcza do wykluczenia usterki. (2 pkt)
3. Oceń oba pola C i zaproponuj, co zapisać tam, gdzie brakuje podstawy rachunku. (3 pkt)

Nie oceniaj jakości obrazu ani konfiguracji skanera.
