# 5.6 · Klucz: różne wpisy tego samego detektora

| Tor | Indeks wpisu | Fizyczne ID | Etykieta wpisu |
|---:|---:|---|---|
| 1 | 2 | MOD-X | Przedział B |
| 2 | 1 | MOD-X | Przedział A |
| 3 | 3 | MOD-Y | Nie podano |

Są trzy wpisy, ale dwa różne fizyczne ID. Błąd pierwszy: usunięto wpis 2 na podstawie wspólnego ID i przypisano torowi 1 dane innego wpisu. Najpierw rozwiąż odsyłacz po indeksie w obrębie sekwencji danego obiektu. Nie usuwaj wpisów po ID, nawet jeśli grupujesz je później do zliczenia urządzeń. Błąd drugi: brak opcjonalnej etykiety nie oznacza braku fizycznego detektora, skoro wpis zawiera MOD-Y.

Bez wpisu 2 w skróconej tabeli odsyłacz toru 1 jest nierozwiązany **w otrzymanym wyciągu**. Potrzeba oryginalnej sekwencji; nie podstawiamy wpisu 1 ani nie dowodzimy, że w obiekcie brakowało detektora.

## Kryteria (8 pkt)

- 3 pkt: po 1 pkt za prawidłowy indeks, ID i etykietę lub jej brak w każdym torze.
- 1 pkt: poprawne rozróżnienie trzech wpisów i dwóch fizycznych ID.
- 2 pkt: po 1 pkt za opis każdego błędu raportu.
- 1 pkt: reguła rozwiązywania po indeksie w obrębie oryginalnej sekwencji, nie po ID.
- 1 pkt: poprawna odpowiedź o nierozwiązanym odsyłaczu w skróconej tabeli bez zgadywania zawartości oryginału.

[DICOM PS3.3 C.8.2.2.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.2.2.html) i [C.8.2.2.3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.2.3.html).
