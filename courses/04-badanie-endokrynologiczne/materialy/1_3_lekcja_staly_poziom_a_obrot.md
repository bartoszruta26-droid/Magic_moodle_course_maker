# 1.3. Stały poziom nie znaczy, że hormon nie krąży i nie znika

[Rozdział 1.3: mechanizmy regulacji hormonalnej](../1_3_mechanizmy_regulacji_hormonalnej.md) · Czas: około 12 minut.

## Cel
W modelu przepływu żetonów odróżnisz wielkość zasobu od ilości dopływającej i usuwanej w danym czasie. Wyjaśnisz, dlaczego dwie identyczne wartości końcowe mogą ukrywać różny obrót.

## Teoria
Obserwowane stężenie zależy m.in. od wydzielania oraz usuwania hormonu. W szkolnym modelu objętość zbiornika jest stała, więc liczbę żetonów możemy traktować jako odpowiednik poziomu. Stosujemy tylko bilans: **stan końcowy = stan początkowy + dopływ − ubytek**. Brak zmiany wyniku oznacza zerowy bilans netto w rozpatrywanym czasie, a nie brak przepływu. Liczby nie odpowiadają wartościom żadnego rzeczywistego hormonu.

## Przykład rozwiązany
W pojemniku A jest 12 żetonów. W jednej rundzie dopływają 4 i usuwane są 4; na końcu nadal jest 12. W pojemniku B jest 12 i nie ma żadnego ruchu; wynik końcowy także wynosi 12. Tempo obrotu jest różne, mimo identycznego odczytu. Do odróżnienia pojemników potrzebujemy informacji innej niż sama wartość stanu przed i po.

## Praktyka samodzielna
W każdym wierszu analizujemy jedną rundę przy tej samej objętości zbiornika.

| Model | Stan początku | Dopływ | Ubytek | Stan końca |
| --- | ---: | ---: | ---: | ---: |
| C | 20 | 8 | 5 | ? |
| D | 20 | 3 | 0 | ? |
| E | 20 | nieznany | nieznany | 18 |

1. Oblicz stany końcowe C i D. Który model miał większy dopływ, a który większy wzrost zasobu?
2. Dla E zaproponuj dwie różne pary dopływ–ubytek zgodne z wynikiem. Nie używaj wartości ujemnych.
3. Popraw twierdzenie „jeśli zmierzone stężenie było niższe na końcu, wydzielanie na pewno spadło”.

## Odpowiedzi z uzasadnieniem

1. **Oba kończą z 23 żetonami, czyli wzrostem o 3.** C ma większy dopływ (8), ale również większy ubytek (5). Żaden nie ma większego wzrostu zasobu.
2. **Np. dopływ 0 i ubytek 2 albo dopływ 5 i ubytek 7.** W obu bilans wynosi −2.
3. **Niższy stan oznacza ujemny bilans netto w uproszczonym modelu, nie mówi sam o zmianie wydzielania.** Trzeba odróżnić dopływ od usuwania i pamiętać, że w rzeczywistym układzie sam pomiar stężenia ma dalsze ograniczenia.

Źródło zależności między wydzielaniem, usuwaniem i obserwowanym stężeniem: [Veldhuis i wsp., Motivations and Methods for Analyzing Pulsatile Hormone Secretion](https://pmc.ncbi.nlm.nih.gov/articles/PMC2647703/). To papierowy model fizjologii, bez progów i rozpoznawania zaburzeń.
