# 5.6. CTDIw i CTDIvol: kiedy w rachunku pojawia się pitch?

**Cel:** na fikcyjnych danych odtworzyć dwa etapy rachunku dla skanu spiralnego i rozpoznać, dlaczego samo porównanie pitch nie wystarcza do porównania CTDIvol.

## Teoria

CTDIw stanowi ważoną kombinację indeksów CTDI₁₀₀ wyznaczonych w standardowym fantomie: **1/3 × wartość w środku + 2/3 × średnia wartości na obwodzie**. Uwzględnia więc dwa obszary przekroju, nie liczbę obrazów. Dla skanu spiralnego **CTDIvol = CTDIw / pitch**; pitch nie ma jednostki, więc oba indeksy są w mGy. Jeżeli CTDIw się zmienia, nie można wyciągnąć wniosku o CTDIvol z samego kierunku zmiany pitch.

## Przykład rozwiązany

Fikcyjny fantom: wartość w środku 9 mGy, średnia obwodowa 15 mGy. CTDIw wynosi **(9 + 2 × 15)/3 = 13 mGy**. Jeżeli w obu porównywanych wariantach CTDIw pozostaje 13 mGy, to pitch równy 1 daje CTDIvol **13 mGy**, a pitch 1,3 daje **10 mGy**. Wniosek o spadku obowiązuje tutaj dlatego, że utrzymano ten sam indeks ważony.

## Zadanie samodzielne

Dwa fikcyjne wiersze mają ten sam typ fantomu i dotyczą skanu spiralnego.

| Wariant | CTDI₁₀₀ w środku | Średnia CTDI₁₀₀ na obwodzie | Pitch |
|---|---:|---:|---:|
| A | 6 mGy | 12 mGy | 1,0 |
| B | 12 mGy | 21 mGy | 1,5 |

1. Oblicz CTDIw i CTDIvol dla obu wierszy.
2. Czy większy pitch wystarczył do uzyskania mniejszego CTDIvol?
3. Co można obliczyć dla B, jeśli jego pitch zniknie z zapisu, a oba pomiary fantomu pozostaną?

### Odpowiedź i uzasadnienie

1. **A:** CTDIw = 10 mGy, CTDIvol = 10 mGy. **B:** CTDIw = 18 mGy, CTDIvol = 12 mGy.
2. **Nie.** Większy indeks ważony w B przeważył w tym rachunku nad większym dzielnikiem.
3. Nadal można obliczyć **CTDIw = 18 mGy**, ale CTDIvol pozostaje nieustalone na podstawie tych danych. Nie zakładamy domyślnego pitch równego 1.

Oba indeksy odnoszą się do warunków fantomowych. Ćwiczenie nie pozwala obliczyć indywidualnej dawki narządowej ani dobrać protokołu badania.

**Źródła:** [AAPM Report 96, opis CTDIw i CTDIvol](https://www.aapm.org/pubs/reports/RPT_96.pdf); [AAPM TG 246, §2.1: wskaźniki i ograniczenia oszacowania dawki](https://www.aapm.org/pubs/reports/RPT_246.pdf).
