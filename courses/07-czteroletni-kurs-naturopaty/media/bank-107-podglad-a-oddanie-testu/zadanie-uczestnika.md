# Zadanie oceniane: „Czy na pewno?” a możliwość poprawienia odpowiedzi

Moduł 107 · Pedagogika medyczna i edukacja zdrowotna · 8 pkt · ok. 15 minut  
[Wróć do programu](../../course.md)

## Cel i teoria

Zaprojektujesz prosty sposób zapobiegania błędom przy ostatecznym oddawaniu testu. WCAG 2.2, kryterium 3.3.4, obejmuje wysyłanie odpowiedzi testowych i przewiduje co najmniej jedną drogę ochrony: możliwość cofnięcia wysłania, kontrolę błędów danych z szansą ich poprawy lub mechanizm przeglądu, korekty i potwierdzenia przed zakończeniem. W tym ćwiczeniu nie chodzi o ujawnienie poprawnych odpowiedzi ani o potwierdzanie każdej zmiany szkicu.

## Przykład rozwiązany

Po kliknięciu „Oddaj” strona szkoleniowa pokazuje „Czy na pewno?”. Są przyciski „Tak” i „Nie”, ale nie ma podglądu odpowiedzi, sprawdzania błędów ani cofnięcia po „Tak”. Sam dialog nie zapewnia drogi przeglądu i korekty: uczestnik nie widzi, co właśnie wysyła. Gdy widzi wpisane odpowiedzi i może wrócić do konkretnego pytania, poprawić wpis i ponownie zobaczyć podsumowanie przed ostatecznym oddaniem, to inna sytuacja. Nie trzeba pokazywać punktacji ani klucza.

## Wykonaj samodzielnie

W czterech wersjach fikcyjnego testu ocenianego działają wyłącznie funkcje opisane w tabeli. Żadna wersja nie ujawnia klucza.

| Wersja | Zachowanie |
|---|---|
| A | „Czy oddać?” bez pokazania odpowiedzi; po „Tak” nie da się cofnąć wysłania. |
| B | Odpowiedzi są widoczne na podsumowaniu; przed ostatecznym „Oddaj” można wrócić do pytania, poprawić je i wrócić do podsumowania. |
| C | Po oddaniu uczestnik może sam cofnąć oddanie, poprawić odpowiedzi i wysłać ponownie; pierwsze oddanie nie jest wtedy oceniane. |
| D | Przed oddaniem system oznacza błędy wprowadzania danych, np. litery w polu wymagającym liczb, ale nie pozwala ich poprawić bez rozpoczęcia nowej próby. Nie ma podglądu z korektą ani cofnięcia. |

1. Dla każdej wersji oceń, czy w opisie występuje któraś droga ochrony. Nazwij drogę lub brakujący warunek. **4 pkt**
2. Zmień A na wariant z przeglądem i korektą przed wysłaniem. Napisz, co umożliwi ekran podsumowania i jak odróżnisz powrót do edycji od ostatecznego oddania. **2 pkt**
3. Zapisz oczekiwany wynik próby: uczestnik widzi na podsumowaniu odpowiedź „13”, a chciał wpisać „31”. Jak sprawdzisz korektę i brak przedwczesnego oddania? **2 pkt**

Źródło: [W3C, WCAG 2.2, objaśnienie 3.3.4](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html). Zadanie dotyczy modelu zachowania, nie zgodności całego Moodle.
