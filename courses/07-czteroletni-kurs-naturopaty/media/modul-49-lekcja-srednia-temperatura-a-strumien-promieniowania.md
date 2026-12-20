# Moduł 49. Najpierw policz strumienie, potem uśredniaj

**Cel:** pokazać, dlaczego zastąpienie niejednorodnej temperatury powierzchni jej średnią może zaniżyć wynik bilansu promieniowania.

## Teoria

W uproszczonym modelu powierzchni o emisyjności ε, która widzi duże otoczenie o tej samej temperaturze na całym obszarze, strumień netto oddawany na jednostkę powierzchni wynosi **q = εσ(T⁴ − Tₒₜ⁴)**. Temperatury są w kelwinach. Wynik dodatni oznacza oddawanie energii, ujemny jej przyjmowanie. Dwa jednakowe pola powierzchni dają średni strumień równy średniej z ich strumieni. Ponieważ w równaniu jest czwarta potęga, średnia z T⁴ nie jest czwartą potęgą średniej T.

Do obliczeń przyjmij ε = 1 i σ ≈ 5,67 × 10⁻⁸ W/(m²·K⁴). Oba pola widzą tylko to samo otoczenie; pomijamy konwekcję, przewodzenie i wzajemne promieniowanie pól.

## Przykład rozwiązany

Jedna połowa fikcyjnej płyty ma 300 K, druga 340 K, a otoczenie 300 K. Chłodniejsza połowa ma strumień netto **0 W/m²**, cieplejsza około **298,4 W/m²**. Na jednostkę całej powierzchni daje to około **149,2 W/m²**. Gdyby całą płytę zastąpić jednolitą temperaturą 320 K, wynik wyniósłby około **135,3 W/m²**. To inny bilans, choć średnia temperatura jest ta sama.

## Zadanie samodzielne

Dwie równe połowy innej modelowej płyty mają 280 i 320 K, a otoczenie nadal 300 K.

1. Oblicz i podpisz znak strumienia każdej połowy.
2. Uśrednij strumienie. W którą stronę netto płynie energia?
3. Oblicz wynik otrzymany z podstawienia średniej temperatury i wyjaśnij różnicę.

### Odpowiedź i uzasadnienie

1. Dla 280 K około **−110,8 W/m²** (przyjmowanie); dla 320 K około **+135,3 W/m²** (oddawanie).
2. Średni strumień to około **+12,3 W/m²**, więc płyta jako całość oddaje energię netto przez promieniowanie.
3. Średnia temperatury wynosi 300 K. Podstawiona zamiast dwóch temperatur daje **0 W/m²**, lecz ten rachunek zakłada całą powierzchnię w 300 K. Cieplejsza połowa oddaje więcej, niż chłodniejsza przyjmuje, przez zależność od T⁴.

To model do obliczeń na papierze, nie próba ogrzewania ani ocena wymiany ciepła człowieka.

**Źródło:** [OpenStax, University Physics, §1.6: bilans promieniowania cieplnego](https://openstax.org/books/university-physics-volume-2/pages/1-6-mechanisms-of-heat-transfer).
