# Zadanie oceniane 5.5. Czy skrót „SP” wystarcza do opisu MRI?

**Cel:** przypiszesz znaczenie wartości na podstawie właściwego tagu i skorygujesz błędny eksport metadanych.

## Teoria i przykład

W klasycznym obiekcie DICOM MR Image tag (0018,0021) to Sequence Variant, a (0018,0022) to Scan Options. Przykład: „SP” w (0018,0021) opisuje wariant *spoiled*, a „SP” w (0018,0022) oznacza wstępną saturację przestrzenną. Elementy nie są zamienne. NONE w polu wariantu dotyczy tylko wariantu.

## Zadanie

| Fikcyjna karta | (0018,0021) Wariant | (0018,0022) Opcje |
| --- | --- | --- |
| A | SP | FS |
| B | NONE | SP |
| C | SP | SP |

1. Opisz poprawnie wariant i opcję każdej karty (3 pkt).
2. Eksporter tworzy jedną kolumnę „SP: tak/nie”, dając dla A, B i C „tak”. Wskaż dwie różnice, które znikają w tym zestawieniu (2 pkt).
3. Masz tylko skrót tabeli z wartością „SP”. Jak poprawisz format eksportu i co napiszesz, jeśli źródłowy tag jest nieosiągalny? (3 pkt)

Źródło: [DICOM PS3.3, C.8.3.1 MR Image Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html). Karty są fikcyjne; nie ma obrazów ani wskazań klinicznych.
