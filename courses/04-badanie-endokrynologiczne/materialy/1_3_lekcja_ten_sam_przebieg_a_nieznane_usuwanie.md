# 1.3. Ten sam przebieg ilości nie wyznacza wydzielania

**Cel:** pokazać na prostym bilansie, że trzy takie same odczyty mogą odpowiadać różnym dopływom, jeśli nie wiadomo, ile substancji pozostaje po każdej rundzie.

## Teoria

Obserwowana ilość odzwierciedla zarówno dopływ, jak i usuwanie. W papierowym modelu na początku rundy jest ilość `X`. Do końca rundy pozostaje z niej ułamek `r`, a na samym końcu dodajemy ilość `s`. Następny odczyt to `X_nowe = r × X + s`. Gdy znamy `r`, możemy policzyć dopływ jako `s = X_nowe − r × X`. Gdy `r` jest nieznane, sam przebieg nie pozwala oddzielić obu procesów.

Kolejność „najpierw pozostaje część, potem dopływ” to umowa modelu. Rzeczywiste wydzielanie i usuwanie mogą zachodzić w tym samym czasie; obliczenia nie wyznaczają żadnego parametru konkretnego hormonu.

## Rozwiązany przykład

Kartka z odczytami pokazuje 8 → 10 → 8 jednostek, a naczynie ma stałą objętość.

| Założony ułamek pozostający | Dopływ od 8 do 10 | Dopływ od 10 do 8 |
|---|---:|---:|
| 1/2 | 10 − 4 = 6 | 8 − 5 = 3 |
| 3/4 | 10 − 6 = 4 | 8 − 7,5 = 0,5 |

Oba zestawy dają te same odczyty. Nawet przy spadku odczytu z 10 do 8 dopływ nie musiał ustąpić: mógł być dodatni, ale mniejszy niż ubytek.

## Zadanie

Kolejne odczyty w fikcyjnym modelu wynoszą 12 → 9 → 12 jednostek.

1. Oblicz dopływy w obu rundach najpierw dla `r = 1/2`, a potem dla `r = 3/4`.
2. Czy na podstawie samego spadku 12 → 9 można twierdzić, że nie było dopływu?
3. Jakiej dodatkowej informacji potrzebujesz, aby w tym modelu wyznaczyć dopływ?

## Odpowiedź i uzasadnienie

1. Dla `r = 1/2`: 9 − 6 = **3**, a 12 − 4,5 = **7,5**. Dla `r = 3/4`: 9 − 9 = **0**, a 12 − 6,75 = **5,25**.
2. Nie. Spadek jest zgodny zarówno z zerem, jak i z dodatnim dopływem. Pokazuje tylko ujemny bilans netto w tej rundzie.
3. Potrzebny jest wcześniej ustalony ułamek pozostający (albo równoważny, niezależny pomiar ubytku w danej rundzie) oraz przyjęta kolejność zdarzeń. Więcej punktów z tej samej krzywej nie rozwiązuje automatycznie problemu, jeśli dopływ wolno zmieniać w każdej rundzie.

Ćwiczenie na wymyślonych wielkościach, bez decyzji klinicznych. Różnicę między odczytem i wydzielaniem ilustruje także zastosowanie modelu eliminacji w [badaniu Veldhuisa i współautorów](https://pubmed.ncbi.nlm.nih.gov/2133135/); powyższe liczby nie pochodzą z tego badania.
