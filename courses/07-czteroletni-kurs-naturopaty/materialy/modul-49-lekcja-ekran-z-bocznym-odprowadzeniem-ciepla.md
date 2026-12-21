# Moduł 49. Kiedy dwa strumienie po stronach ekranu nie są równe?

**Cel:** obliczyć dopływ i dwa odpływy ciepła, gdy ekran oddaje część energii dodatkową drogą.

## Teoria

W stanie ustalonym ekran nie gromadzi energii: tyle, ile wpływa, musi łącznie wypłynąć. W modelu czysto promienistym z dwiema szczelinami i bez innych dróg oznacza to ten sam strumień w obu szczelinach. Jeżeli jednak z ekranu odbieramy część ciepła osobną drogą, dopływ musi pokryć **strumień do chłodniejszej płyty + strumień boczny**. Równość obowiązuje dla bilansu całego ekranu, nie dla każdej pary dróg.

W ćwiczeniu używamy wielkości X = σT⁴ w W/m² jako potencjału promieniowania. Strumień przez szczelinę to różnica X podzielona przez jej bezwymiarowy opór. Boczne odprowadzenie podajemy w W/m² w przeliczeniu na tę samą powierzchnię.

## Przykład rozwiązany

Płyta ciepła ma X = 180, chłodna X = 100, a opór każdej szczeliny wynosi 2. Bez bocznego odpływu ekran ma X = 140 i strumień po obu stronach wynosi 20 W/m². Jeśli osobna droga odbiera z ekranu 10 W/m², bilans jest (180 − X)/2 = (X − 100)/2 + 10. Dostajemy X = 130; z góry bilansu wchodzi **25 W/m²**, do chłodniejszej płyty idzie **15 W/m²**, a bokiem **10 W/m²**. Nie dodajemy bocznego odpływu do starego wyniku 20: stan ekranu też się zmienił.

## Zadanie do samodzielnego wykonania

Dwie płyty mają X równe 220 i 100. Szczelina od cieplejszej płyty ma opór 3, a od chłodniejszej 1. Boczne odprowadzenie wynosi 8 W/m². Oblicz X ekranu i oba strumienie przez szczeliny. Sprawdź bilans.

## Odpowiedź i uzasadnienie

(220 − X)/3 = (X − 100) + 8 daje **X = 124**. Dopływa **32 W/m²**; odpływa **24 W/m²** przez szczelinę i **8 W/m²** bokiem. Różnica strumieni w szczelinach jest dokładnie równa bocznemu odpływowi.

Źródło przypadku bez bocznego odpływu: [NPTEL, ekrany promieniste](https://archive.nptel.ac.in/content/storage2/courses/103103032/module7/lec32/1.html). Dodatkowy odpływ to założenie fikcyjnego bilansu, nie instrukcja zabiegu lub budowy urządzenia.
