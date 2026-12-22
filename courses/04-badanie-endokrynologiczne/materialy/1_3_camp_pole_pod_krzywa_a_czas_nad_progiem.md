# 1.3. Równe pole pod krzywą cAMP, różny czas nad progiem

**Cel:** Z tego samego zestawu odczytów policzysz pole pod krzywą i czas powyżej progu oraz wyjaśnisz, dlaczego te miary mogą prowadzić do różnych opisów sygnału.

## Teoria

cAMP jest wtórnym przekaźnikiem. Jego poziom może mieć inny przebieg czasowy w różnych częściach komórki. W tym ćwiczeniu używamy dwóch sposobów opisu fikcyjnych przebiegów:

- **Pole pod krzywą** uwzględnia wszystkie wartości sygnału w wybranym oknie. Jeśli łączymy sąsiednie odczyty odcinkiem, pole tego fragmentu to średnia jego dwóch wartości razy długość odcinka w czasie.
- **Czas powyżej progu** uwzględnia tylko tę część okna, w której wartość przekracza umowną granicę. Przecięcie granicy można obliczyć z równania odcinka, ale tylko przy przyjętym sposobie łączenia punktów.

To różne pytania o ten sam sygnał. Ani pole, ani czas powyżej fikcyjnego progu nie jest sam w sobie miarą odpowiedzi biologicznej.

## Rozwiązany przykład

| Czas (min) | Sygnał A | Sygnał B |
| --- | ---: | ---: |
| 0 | 8 | 8 |
| 1 | 6 | 4 |
| 2 | 0 | 4 |

W oknie 0–2 min i przy liniowym połączeniu punktów A ma pole (8+6)/2 + (6+0)/2 = **10 jednostek·min**. B ma pole (8+4)/2 + (4+4)/2 = **10 jednostek·min**.

Dla progu 5 A pozostaje powyżej przez pierwszą minutę i jeszcze 1/6 min, bo na drugim odcinku spada z 6 do 0 w minutę. B przecina próg po 3/4 min pierwszego odcinka i już go nie przekracza. Czasy to **7/6 min** i **3/4 min**, mimo równych pól.

## Zadanie do samodzielnego wykonania

Dwa fikcyjne przebiegi C i D w minutach 0, 1 i 2 mają odpowiednio wartości **10, 4, 0** oraz **10, 3, 2**. Połącz punkty odcinkami, policz pola od 0 do 2 min i czasy ściśle powyżej umownego progu 6. Co można byłoby powiedzieć o końcu czasu nad progiem, gdyby nie ustalono liniowego przebiegu, lecz tylko założono ciągły spadek między odczytami?

### Odpowiedź i uzasadnienie

C ma pole **7 + 2 = 9 jednostek·min**, D ma **6,5 + 2,5 = 9 jednostek·min**. W C do zejścia z 10 do 6 trzeba przejść 4/6 pierwszego odcinka, czyli **2/3 min**. W D jest to **4/7 min**. Bez założenia liniowości oba przecięcia są gdzieś między 0 a 1 min; z samych odczytów nie ustalisz, które nastąpiło wcześniej. Same pola wyliczone z trapezów są wtedy przybliżeniem, nie dokładnym polem nieznanego przebiegu.

**Źródła:** [Rich i wsp., PNAS, doświadczenie nad przebiegami cAMP](https://pubmed.ncbi.nlm.nih.gov/11606735/) oraz [NIST DLMF §3.5(i), reguła trapezów](https://dlmf.nist.gov/3.5#i). Liczby, progi i przebiegi są fikcyjne i nie są zaleceniami klinicznymi.
