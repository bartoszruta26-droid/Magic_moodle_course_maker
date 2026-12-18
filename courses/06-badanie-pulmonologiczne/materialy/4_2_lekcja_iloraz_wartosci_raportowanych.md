# 4.2. Iloraz raportowany nie zawsze pochodzi z jednego wiersza

[Rozdział 4.2: spirometria](../4_2_spirometria.md) · [Karta jakości serii](4_2_karta_jakosci_serii.csv)

## Cel
W fikcyjnej tabeli wybierzesz raportowane FEV₁ i FVC, obliczysz ich iloraz oraz uzasadnisz, dlaczego nie wolno mieszać danych z różnych zestawów.

## Teoria
FEV₁ to objętość z pierwszej sekundy wymuszonego wydechu, a FVC to całkowita natężona pojemność życiowa wydechowa. Dla danego zestawu manewrów standard ATS/ERS opisuje iloraz największego raportowanego FEV₁ i największego raportowanego FVC. Mogą pochodzić z różnych manewrów. W ćwiczeniu wybieramy tylko spośród wartości już oznaczonych jako akceptowalne; nie uczymy procedury oceny jakości ani wyjątków raportowania. Odrębnych zestawów nie łączymy w jedną parę.

## Przykład rozwiązany
W tej samej fikcyjnej serii pierwsza akceptowalna próba ma FEV₁ = 2,40 L oraz FVC = 3,00 L, a druga FEV₁ = 2,30 L oraz FVC = 3,20 L. Wybieramy **2,40 L i 3,20 L**, więc iloraz jest równy **0,75**. Nie wybieramy największego gotowego ilorazu z jednego wiersza.

## Praktyka samodzielna
Wartości w litrach. Puste pole w wierszu A3 oznacza, że w tym zadaniu FEV₁ z tego manewru nie jest dopuszczone do wyboru. FVC z tego samego manewru oznaczono odrębnie jako akceptowalne.

| Zestaw i manewr | FEV₁ do wyboru | FVC do wyboru |
| --- | ---: | ---: |
| A1 | 2,70 | 3,40 |
| A2 | 2,60 | 3,50 |
| A3 | — | 3,60 |
| B1 | 2,80 | 3,40 |

1. Podaj raportowane wartości i iloraz dla zestawu A.
2. Dlaczego w A można użyć FVC z wiersza A3, nie wprowadzając do obliczenia brakującego FEV₁ jako zera?
3. Ktoś podzielił 2,80 przez 3,60. Czy jest to iloraz któregokolwiek zestawu?

## Odpowiedzi z uzasadnieniem

1. **FEV₁ 2,70 L, FVC 3,60 L, iloraz 0,75.** Licznik pochodzi z A1, mianownik z A3.
2. **Kwalifikacja dotyczy każdej wielkości z osobna.** FVC w A3 jest dostępna do wyboru, natomiast niedopuszczone FEV₁ nie wchodzi do listy, nie jest zerem.
3. **Nie.** Licznik 2,80 pochodzi z B1, a mianownik 3,60 z A3. Taki wynik miesza dwa zestawy.

Dane są fikcyjne. Wartość 0,75 nie pełni tu roli progu. Materiał nie służy do wykonania badania ani samodzielnej interpretacji wyniku. Źródło reguły raportowania: [ATS/ERS, Standardization of Spirometry 2019, „Selection of Maneuvers for Reporting”](https://academic.oup.com/ajrccm/article/200/8/e70/8497012).
