# Moodle 4.1: ten sam wskaźnik łatwości, różna liczba prób

**Cel:** korzystać z raportu statystyk quizu jako wskazówki do przeglądu banku pytań, nie jako automatycznego polecenia zmiany punktów. Przykłady są fikcyjne. W każdej karcie uwzględniamy jedną pierwszą ukończoną próbę na osobę, a pytanie daje wyłącznie 0 lub 1 punkt.

| Karta | Ujęte próby | Odpowiedzi za 1 punkt | Wskaźnik łatwości dla tego przykładu |
| --- | ---: | ---: | ---: |
| A | 4 | 1 | 25% |
| B | 40 | 10 | 25% |
| C | 4 | 2 | 50% |

## Zadanie

1. Oblicz zmianę wskaźnika po zmianie statusu jednej odpowiedzi z 0 na 1 w A i w B. C pokazuje, jak wygląda taki krok w małej grupie.
2. Przed porównaniem kolejnych raportów zapisz wersję pytania, filtr prób i liczebność. Podaj jedną rzecz, którą przejrzysz w samym pytaniu, zanim rozważysz modyfikację.
3. Nie używaj wskaźnika łatwości jako oceny pojedynczego uczestnika ani jako automatycznego kryterium usunięcia pytania.

## Klucz

- A: zmiana z 1/4 do 2/4, czyli **o 25 punktów procentowych**. B: zmiana z 10/40 do 11/40, czyli **o 2,5 punktu procentowego**. Sam wspólny wynik 25% nie mówi, jak wrażliwy jest na pojedynczą odpowiedź.
- Porównanie ma sens tylko dla znanej wersji pytania i jasno opisanej grupy prób. Warto sprawdzić treść, klucz lub rozkład odpowiedzi. Mała liczebność ani niski wskaźnik same nie dowodzą błędu pytania.
- W tym przykładzie iloraz jest odsetkiem odpowiedzi pełnopunktowych, bo punktacja jest binarna. Nie przenoś tej prostej interpretacji na pytania z punktami częściowymi ani na raport z innym filtrem prób.

**Źródło:** [MoodleDocs 4.1: Quiz statistics report](https://docs.moodle.org/401/en/Quiz_statistics_report). Karta sprawdza rachunek i interpretację; nie jest potwierdzeniem działania rzeczywistej instancji Moodle.
