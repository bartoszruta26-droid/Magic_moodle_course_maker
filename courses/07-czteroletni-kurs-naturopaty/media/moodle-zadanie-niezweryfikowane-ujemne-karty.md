# Zadanie Moodle · Czy wynik ujemny został sprawdzony?

**Powiązanie:** moduł 104, metodologia badań. **Cel:** obliczyć czułość w części sprawdzonej i wyjaśnić, dlaczego nie wolno przenosić tej liczby na całą grupę bez dodatkowych informacji. **Forma:** odpowiedź otwarta, 8 pkt.

## Pojęcie i przykład

Czułość to odsetek dodatnich wyników wśród przypadków, w których metoda odniesienia potwierdza obecność cechy. W zadaniu cechą jest znaczek ukryty na papierowej karcie. Wynik automatycznego sortowania to jedno, a ręczne rozpoznanie znaczka to drugie. Jeśli sprawdzamy głównie karty odłożone jako dodatnie, w grupie odłożonej jako ujemna mogą zostać nierozpoznane przeoczenia.

W pełnym przykładzie obejrzano wszystkie karty. Znaczek miało pięć: sorter wskazał cztery z nich jako dodatnie, a jedną jako ujemną. Czułość w tym zestawie to **4 ÷ (4 + 1) = 80%**. Mianownikiem nie jest liczba wszystkich kart.

## Zadanie dla uczestnika

W nowym zestawie jest 12 kart. Każda zawiera znaczek albo go nie zawiera, a ręczne sprawdzenie traktujemy w ćwiczeniu jako poprawne.

| Wynik sortera | Znaczek potwierdzony | Brak znaczka potwierdzony | Nie sprawdzono |
|---|---:|---:|---:|
| Dodatni | 4 | 2 | 0 |
| Ujemny | 1 | 1 | 4 |

1. Napisz własnymi słowami, dlaczego czterech niesprawdzonych kart nie można uznać za karty bez znaczka.
2. Oblicz czułość **tylko wśród sprawdzonych kart**. Pokaż licznik i mianownik.
3. Oblicz czułość w całym zestawie w dwóch skrajnych wariantach: żadna niesprawdzona karta nie ma znaczka; wszystkie cztery mają znaczek. Następnie napisz jedno zdanie do raportu, które nie myli obserwacji z założeniem.

## Klucz i uzasadnienie

1. **Ujemny wynik sortowania** nie jest **potwierdzonym brakiem znaczka**. Jedna sprawdzona karta w tej grupie miała znaczek; dla pozostałych czterech stan pozostaje nieznany.
2. Licznik to **4** trafienia; mianownik to **4 + 1 = 5** kart z potwierdzonym znaczkiem. **80% wśród sprawdzonych**, nie w całym zestawie.
3. Jeśli żadna z czterech nie ma znaczka: **4/5 = 80%**. Jeśli wszystkie mają znaczek: **4/(5 + 4) = 4/9 ≈ 44,4%**. Licznik jest stały, bo wszystkie karty dodatnie sprawdzono. Przykładowy raport: „Wśród sprawdzonych kart wynik wyniósł 80%; dla całego zestawu brakuje statusu czterech kart ujemnych, a w ćwiczeniu skrajne założenia dają 44,4–80%”. Ten zakres to granice przy dwóch założeniach, nie przedział ufności.

## Kryteria oceny

- **2 pkt:** odróżnienie wyniku ujemnego od potwierdzonego braku (1) i wskazanie nieznanego stanu czterech kart (1).
- **2 pkt:** poprawny licznik i mianownik (1) oraz wynik 80% z ograniczeniem do sprawdzonych (1).
- **2 pkt:** po jednym punkcie za każdy poprawnie obliczony wariant.
- **2 pkt:** raport nie przypisuje 80% całemu zestawowi bez założenia (1) i odróżnia skrajne scenariusze od wyniku zaobserwowanego lub przedziału ufności (1).

**Źródło metodologiczne:** [FDA, wytyczne statystyczne dla badań oceniających testy diagnostyczne, część o częściowej weryfikacji](https://www.fda.gov/media/71147/download#page=10). To papierowe ćwiczenie, nie instrukcja oceny testu klinicznego.
