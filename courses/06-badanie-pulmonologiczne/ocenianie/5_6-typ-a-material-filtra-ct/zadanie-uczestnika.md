# 5.6. Typ i materiał filtra w Enhanced CT (8 pkt)

**Cel:** sprawdź warunkową kompletność fikcyjnych metadanych i odróżnij jawnie zapisane NONE od braku pola.

**Teoria.** Filter Type (0018,1160) opisuje typ filtra w torze promieniowania, a Filter Material (0018,7050) jego materiał pochłaniający. W makrze CT X-Ray Details typ jest wymagany, jeżeli pierwszy element Frame Type lub Image Type ma wartość ORIGINAL. Dla takiej ramki materiał jest wymagany, jeśli typ jest inny niż NONE. [DICOM PS3.3, tabela C.8-125](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.8.15.3.9.html).

**Przykład rozwiązany.** Ramka ORIGINAL z typem WEDGE i pustym polem materiału nie daje kompletnej informacji wymaganej w tych dwóch polach. WEDGE określa typ, nie materiał. Nie uzupełniamy materiału przez domysł.

**Ćwiczenie.** W zestawie poniżej pierwsze wartości Frame Type i Image Type są zgodne; w kolumnie „Pochodzenie” podano je wspólnie. Symbol „brak” oznacza nieobecny atrybut. Sprawdzaj wyłącznie warunki dwóch wskazanych pól, nie całą zgodność pliku.

| Ramka | Pochodzenie | Filter Type | Filter Material |
|---|---|---|---|
| A | ORIGINAL | FLAT | brak |
| B | ORIGINAL | NONE | brak |
| C | ORIGINAL | brak | brak |
| D | DERIVED | brak | brak |

1. Oceń każdy wiersz i krótko wyjaśnij wynik. (4 pkt)
2. Który jedyny wiersz deklaruje brak filtra? Dlaczego nie wolno uzupełnić pozostałych braków wartością NONE? (2 pkt)
3. Wskaż, o jaką informację źródłową poprosisz najpierw dla A i C. (2 pkt)

Nie oceniaj dawki, stanu klinicznego ani przydatności badania.
