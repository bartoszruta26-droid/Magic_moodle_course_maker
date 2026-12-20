# Moduł 49. Ta sama średnia emisyjność, inny bilans promieniowania

**Cel:** obliczyć bilans dla powierzchni złożonej z dwóch pól i pokazać, dlaczego ważne jest, które pole ma większą emisyjność.

## Teoria

W modelu powierzchni w jednolitym cieplnie otoczeniu strumień netto z pola o temperaturze T i emisyjności ε wynosi **q = εσ(T⁴ − Tₒₜ⁴)**. Gdy powierzchnia składa się z dwóch równych pól, średni strumień na jednostkę całej powierzchni to **(q₁ + q₂)/2**. Jeśli T i ε różnią się między polami, najpierw parujemy temperaturę z emisyjnością tego samego pola, a dopiero potem uśredniamy. Dwie wartości emisyjności w odwrotnej kolejności mają tę samą średnią, ale mogą dać inne strumienie.

## Przykład rozwiązany

Fikcyjna płyta ma dwie równe połowy o temperaturach 300 i 320 K, a otoczenie 290 K. Dla emisyjności 1 odpowiada to strumieniom około **58,24 i 193,51 W/m²**. Porównaj dwa warianty:

| Wariant | ε chłodniejszej połowy | ε cieplejszej połowy | Średni strumień netto |
|---|---:|---:|---:|
| A | 0,8 | 0,2 | (0,8 × 58,24 + 0,2 × 193,51)/2 ≈ **42,65 W/m²** |
| B | 0,2 | 0,8 | (0,2 × 58,24 + 0,8 × 193,51)/2 ≈ **83,23 W/m²** |

W obu emisyjność uśredniona wynosi 0,5, ale w B większy mnożnik działa na cieplejszym polu.

## Zadanie samodzielne

W drugim modelu równe połowy mają 310 i 330 K, a otoczenie 300 K. Dla emisyjności 1 przyjmij odpowiednio **64,37 i 213,15 W/m²**. Oblicz średnie strumienie dla A (0,8 i 0,2) oraz B (0,2 i 0,8). Czy zamiana miejsc emisyjności zmieniłaby wynik, gdyby obie połowy miały tę samą temperaturę?

### Odpowiedź i uzasadnienie

A: **około 47,06 W/m²**. B: **około 91,70 W/m²**. Przy jednakowej temperaturze obu połówek ich wspólny czynnik σ(T⁴ − Tₒₜ⁴) można wyłączyć przed sumę, więc zamiana miejsc nie zmieni wyniku. Nie wolno tego zrobić, gdy czynniki temperaturowe są różne.

Zakładamy temperatury ustalone na obu połówkach i pomijamy konwekcję, przewodzenie oraz wzajemne promieniowanie. W rzeczywistej płycie zamiana powierzchni może zmienić też jej temperaturę. To ćwiczenie rachunkowe, bez prób na skórze lub urządzeniach.

**Źródło:** [OpenStax, University Physics, §1.6: strumień promieniowania netto](https://openstax.org/books/university-physics-volume-2/pages/1-6-mechanisms-of-heat-transfer).
