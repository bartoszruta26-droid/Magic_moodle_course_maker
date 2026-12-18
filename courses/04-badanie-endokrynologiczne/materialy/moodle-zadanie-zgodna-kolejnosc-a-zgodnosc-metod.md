# 4.12. Zgodna kolejność wyników nie wystarcza do zamiany metod

[Program kursu: dokumentacja i interpretacja badań laboratoryjnych](../course.md#412-dokumentacja-i-interpretacja-wyników-badań-laboratoryjnych) · zadanie oceniane · 8 punktów

**Cel:** sprawdzisz zgodność dwóch metod w parach i odróżnisz tę zgodność od zachowania kolejności oraz od małej średniej różnicy.

## Teoria

Dwie metody mogą uporządkować wszystkie próbki tak samo, ale dać liczby zbyt odległe, by użyć ich zamiennie. Różnice dodatnie i ujemne mogą się też znieść przy obliczaniu średniej. Dlatego najpierw licz różnice w tych samych parach i porównuj je z wcześniej określoną tolerancją dla danego zadania. Tolerancja w tym ćwiczeniu jest fikcyjna i nie jest progiem klinicznym. Kilka roboczych próbek nie stanowi walidacji metod.

## Rozwiązany przykład

Dwie metody dają wyniki (10, 12) oraz (30, 28) dla dwóch fikcyjnych próbek. Różnice B−A wynoszą +2 i −2, a ich średnia 0. Obie mieszczą się w ćwiczeniowej tolerancji ±3. Nie znaczy to, że wyniki są identyczne ani że inne próbki też zmieszczą się w tej tolerancji.

## Zadanie

Porównujesz cztery syntetyczne próbki odczytane metodami A i B, w tych samych jednostkach. Ustalona przed analizą tolerancja wynosi ±3 jednostki na parę, włącznie z granicą.

| Próbka | A | B |
|---|---:|---:|
| P1 | 20 | 14 |
| P2 | 40 | 46 |
| P3 | 60 | 54 |
| P4 | 80 | 86 |

1. Oblicz B−A w każdej parze i średnią z czterech różnic.
2. Ile par mieści się w tolerancji? Czy metody ustawiają próbki w tej samej kolejności?
3. Napisz dwa zdania do fikcyjnego raportu: czy wyniki z tej serii spełniają przyjęty warunek zamienności i dlaczego sama średnia ani kolejność nie rozstrzygają?

## Klucz i kryteria (8 pkt)

- **2 pkt:** różnice to −6, +6, −6 i +6 jednostek (po 0,5 pkt).
- **1 pkt:** średnia wynosi 0, bo różnice obu znaków znoszą się.
- **2 pkt:** 0 z 4 par w tolerancji; każda różnica ma wartość bezwzględną 6 > 3.
- **1 pkt:** obie metody szeregują próbki P1, P2, P3, P4 od najmniejszego odczytu do największego.
- **2 pkt:** raport wskazuje, że żadna para w tej serii nie spełnia przyjętej tolerancji, i wyjaśnia, że nawet zgodna kolejność i średnia 0 nie oznaczają zgodności poszczególnych odczytów. Wniosku nie rozszerza się na użycie metod w praktyce klinicznej.

Źródło rozróżnienia zgodności i współzmienności: [Bland i Altman, Statistical methods for assessing agreement between two methods of clinical measurement](https://pubmed.ncbi.nlm.nih.gov/2868172/).
