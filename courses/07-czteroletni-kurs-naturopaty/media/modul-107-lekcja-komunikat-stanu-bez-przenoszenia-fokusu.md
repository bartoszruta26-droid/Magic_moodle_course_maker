# Moduł 107. Komunikat o stanie bez przenoszenia fokusu

**Cel:** rozpoznać, kiedy krótka wiadomość na stronie kursu powinna być dostępna dla czytnika bez zabierania użytkownikowi fokusu. [Program kursu](../course.md) · [Poprzednia lekcja: kolejność fokusu](modul-107-lekcja-kolejnosc-fokusu-a-sens-zadania.md). Do ćwiczenia wystarczą karteczki.

## Teoria

Gdy wyniki zmieniają się na tej samej stronie, krótki napis „Znaleziono 4 lekcje” jest informacją o wyniku działania, a nie samą listą wyników. Osoba korzystająca z czytnika ekranu powinna móc otrzymać taką informację bez przeskakiwania kursora klawiatury z pola wyszukiwania. Jednym ze sposobów w interfejsie WWW jest aktualizacja istniejącego obszaru o roli statusu. Inna sytuacja to okno, które wymaga decyzji i otrzymuje fokus: to nie jest cicha aktualizacja stanu. [W3C WAI, WCAG 4.1.3: komunikaty stanu](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html).

## Przykład rozwiązany

W fikcyjnym kursie po wpisaniu „wykres” wyświetlają się trzy karty. Uczestnik nadal ma fokus w wyszukiwarce i może poprawić słowo. Osobny komunikat „Znaleziono 3 lekcje” czytnik powinien móc przekazać bez przestawiania fokusu. Nie trzeba automatycznie odczytywać wszystkich tytułów; użytkownik może przejść do listy, gdy zechce.

## Ćwiczenie samodzielne

Ułóż cztery karteczki: **pole wyszukiwania**, **komunikat**, **lista**, **okno potwierdzenia**. Połóż monetę jako znacznik fokusu. Dla każdej sytuacji wskaż, co się zmienia i gdzie jest moneta.

1. Po wyszukaniu „kwasy” lista jest pusta. Na tej samej stronie pojawia się „Nie znaleziono lekcji”. Fokus jest w polu.
2. Uczestnik poprawia zapis, a pod polem pojawiają się cztery nowe tytuły. Który osobny komunikat warto przekazać bez zmiany fokusu: „4”, „Znaleziono 4 lekcje” czy wszystkie cztery wpisy naraz?
3. Po wybraniu opuszczenia niedokończonego zadania aplikacja otwiera okno z przyciskami „Zostań” i „Opuść”. Czy zastąpienie całego okna cichym komunikatem stanu zapewni możliwość podjęcia decyzji?

## Odpowiedź i uzasadnienie

1. Aktualizuje się komunikat; moneta pozostaje na polu. Pusta lista nie jest powodem do automatycznego przenoszenia fokusu.
2. **„Znaleziono 4 lekcje”** zawiera liczbę i kontekst. Nowe tytuły są zawartością listy dostępnej do przejrzenia, nie treścią komunikatu o stanie.
3. **Nie.** Uczestnik musi móc wybrać opcję w oknie; w modelu moneta przechodzi do okna. To inny rodzaj interakcji. Model papierowy ocenia projekt, nie zastępuje testu na klawiaturze i czytniku ekranu.
