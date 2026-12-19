# 4.1. Różnica od wartości przypisanej a ocena biegłości z

**Cel:** obliczysz wskaźnik z w fikcyjnym porównaniu międzylaboratoryjnym i rozpoznasz, kiedy zmienił się mianownik oceny, a nie sam wynik pomiaru.

## Teoria

W badaniu biegłości organizator ocenia wynik laboratorium dla materiału kontrolnego. Dla wskaźnika **z** najpierw odejmuje **wartość przypisaną materiałowi** od **wyniku laboratorium**, a potem dzieli tę różnicę przez dodatnie **odchylenie standardowe do oceny biegłości (SDPA)**. Wszystkie trzy wartości wejściowe muszą być na tej samej skali i w tych samych jednostkach. Wynik z nie ma jednostki: dodatni oznacza wynik powyżej wartości przypisanej, ujemny poniżej. Wielkość bez znaku zależy zarówno od różnicy, jak i od SDPA określonego przez organizatora. To nie jest odchylenie wyliczone z powtórzeń jednego laboratorium ani wskaźnik dla wyniku pacjenta.

## Przykład rozwiązany

W fikcyjnych rundach A i B laboratorium raportuje **106 µmol/l**, a wartość przypisana to **100 µmol/l**. Różnica wynosi **+6 µmol/l** w obu rundach. Przy SDPA **3 µmol/l** otrzymujemy **z = +2**; przy SDPA **6 µmol/l** otrzymujemy **z = +1**. Mniejsza wartość z w B nie dowodzi poprawy pomiaru: w tym przykładzie nie zmieniły się ani wynik, ani jego różnica od wartości przypisanej. Zmieniło się tylko kryterium w mianowniku.

## Ćwiczenie samodzielne

| Runda | Wynik laboratorium (µmol/l) | Wartość przypisana (µmol/l) | SDPA (µmol/l) |
| --- | ---: | ---: | ---: |
| C | 76 | 80 | 2 |
| D | 76 | 80 | 4 |
| E | 82 | 80 | 2 |
| F | 82 | 80 | nie podano |

1. Oblicz różnicę i z dla każdej rundy, w której jest to możliwe.
2. Wskaż parę rund, w której wynik i różnica pozostały takie same, lecz zmieniło się z. Wyjaśnij dlaczego.
3. Porównaj D i E: co jest takie samo, a co przeciwne? Co wolno podać w F?

## Odpowiedź i uzasadnienie

1. **C:** −4 µmol/l i **z = −2**. **D:** −4 µmol/l i **z = −1**. **E:** +2 µmol/l i **z = +1**. **F:** +2 µmol/l; **z nie da się obliczyć**, bo nie znamy SDPA.
2. **C i D.** Ten sam licznik podzielono przez dwa różne SDPA. Nie można z tego wyciągnąć wniosku, że oznaczenie w D było bliższe wartości przypisanej.
3. W **D i E** wartość bezwzględna z wynosi 1, lecz znak jest przeciwny. Surowe różnice to odpowiednio −4 i +2 µmol/l, więc ich wielkości nie są równe. W **F** zachowaj różnicę +2 µmol/l i brak oceny z; nie przepisuj SDPA z innej rundy.

To model do czytania raportu jakości, bez danych pacjentów i bez progów klinicznych.

- [Program kursu: moduł 4.1](../course.md)
- [Eurachem, Selection, Use and Interpretation of Proficiency Testing Schemes, §7.2.3–7.2.4 i §8.2.3](https://www.eurachem.org/index.php/publications/guides/usingpt)
