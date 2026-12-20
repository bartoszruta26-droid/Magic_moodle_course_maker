# Moduł 107. Jak ominąć powtarzalne menu i wrócić do lekcji

**Cel:** sprawdzić klawiaturą, czy odsyłacz pomija powtarzalny blok i umożliwia dalszą nawigację w treści lekcji.

## Teoria

WCAG 2.2, kryterium 2.4.1 (poziom A), wymaga sposobu pomijania bloków powtarzanych na wielu stronach. Jednym ze sposobów jest odsyłacz „Przejdź do treści” jako pierwsza kontrolka dostępna klawiszem Tab. Sam napis nie wystarcza: po aktywacji użytkownik powinien móc kontynuować nawigację od treści, nie od początku menu. Nagłówki i punkty orientacyjne wspierają nawigację w odpowiednich narzędziach; odsyłacz to przykład, nie jedyna dopuszczalna technika.

## Przykład rozwiązany

W fikcyjnym kursie każda lekcja zaczyna się tym samym menu z ośmioma linkami. Tab pokazuje odsyłacz „Przejdź do treści”. Enter przewija ekran, ale kolejny Tab nadal prowadzi do pierwszego linku menu. W tym teście odsyłacz nie pomija bloku, mimo że treść zmieniła pozycję na ekranie. Po poprawce kolejne naciśnięcie Tab powinno prowadzić do następnego elementu interaktywnego już w treści, np. „Otwórz ćwiczenie”.

## Ćwiczenie samodzielne

Na dwóch fikcyjnych stronach A i B jest to samo menu. Na A odsyłacz pojawia się po pierwszym Tab, a po Enter i Tab fokus trafia na „Pobierz kartę ćwiczenia” w lekcji. Na B taki sam odsyłacz prowadzi do pola „Szukaj w menu”, przed ośmioma linkami nawigacji. Na żadnej ze stron nie wskazano innej drogi pomijania. Oceń działanie odsyłaczy i napisz, co poprawić na B. Czy jednorazowa wskazówka w treści, która nie powtarza się na innych lekcjach, wymaga osobnego odsyłacza na podstawie tego kryterium?

## Odpowiedź i uzasadnienie

Na A testowany odsyłacz pozwala zacząć nawigację w treści; na B blok nadal trzeba przejść. Zmień cel B na początek głównej treści i jeszcze raz sprawdź Tab, Enter i kolejny Tab. Jednorazowa wskazówka nie jest blokiem powtarzanym na wielu stronach, więc to kryterium nie wymaga dla niej osobnego odsyłacza. Wynik jednej próby nie oznacza zgodności całego kursu z WCAG.

Źródła: [W3C, WCAG 2.2, omijanie bloków](https://www.w3.org/WAI/WCAG22/Understanding/bypass-blocks.html) i [technika G1](https://www.w3.org/WAI/WCAG22/Techniques/general/G1).
