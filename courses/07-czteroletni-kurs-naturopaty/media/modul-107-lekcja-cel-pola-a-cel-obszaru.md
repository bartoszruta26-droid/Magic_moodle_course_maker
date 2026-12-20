# Moduł 107. Cel pola formularza a cel obszaru strony

**Cel:** rozróżnić programowe wskazanie celu pola z danymi użytkownika od programowego wskazania celu obszaru lub ikony.

## Teoria

WCAG 2.2 **1.3.5 (AA)** dotyczy pól, które zbierają informacje o użytkowniku, jeśli ich cel należy do wykazu celów wejściowych, a technologia pozwala go wskazać. Przykład w HTML: pole „Twój e-mail” z widoczną, powiązaną etykietą i `autocomplete="email"`. Etykieta pokazuje uczestnikowi, co wpisać; token przekazuje rozpoznawalny cel oprogramowaniu. Sam typ `email` opisuje format wartości, który może też dotyczyć adresu innej osoby.

Kryterium **1.3.6 (AAA)** ma szerszy zakres: dotyczy celu elementów interfejsu, ikon i obszarów w treści znacznikowej. Nie ogranicza się do danych użytkownika ani do autouzupełniania. Wybór rozwiązania zależy od zastosowanej semantyki i tego, co oprogramowanie może z niej odczytać.

## Przykład rozwiązany

Przy zapisie na fikcyjne ćwiczenie kurs prosi o **twój e-mail**. Dodajemy powiązaną etykietę i token `autocomplete="email"`. Obok kurs wyświetla grupę odsyłaczy do działów. Zamiast stylizować bezimienny kontener tak, by wyglądał jak menu, oznaczamy grupę jako `nav` i nadajemy jej nazwę „Działy kursu”. Technologia może wtedy rozpoznać przeznaczenie tego obszaru. Token pola e-mail nie rozwiązywał problemu menu, a oznaczenie menu nie rozwiązuje problemu pola.

## Zadanie samodzielne

W projekcie końcowym są trzy elementy:

1. Pole „Twój numer telefonu” z etykietą i samym `type="tel"`.
2. Pole „Telefon opiekuna projektu”, przeznaczone na numer **innej osoby**.
3. Bezimienny kontener z odsyłaczami do rozdziałów, rozpoznawalny tylko dzięki położeniu i kolorowi.

Dla każdego podaj, czego brakuje lub jakiej zmiany nie należy robić automatycznie. Czy poprawka trzech elementów wystarczy do deklaracji pełnej zgodności strony z AAA?

### Odpowiedź i uzasadnienie

1. **Pole własnego telefonu:** jeśli zbiera pełny numer uczestnika, dodaj standardowy cel `autocomplete="tel"` i zachowaj etykietę. Sam format wejścia nie rozróżnia własnego telefonu od cudzego.
2. **Pole telefonu innej osoby:** zachowaj jasną etykietę. Nie oznaczaj go automatycznie jako telefonu uczestnika i nie podstawiaj jego numeru. Opisane wymaganie 1.3.5 o informacjach dotyczących użytkownika nie stosuje się tu w ten sam sposób.
3. **Menu rozdziałów:** zastosuj semantykę nawigacji, np. `nav` z nazwą „Rozdziały kursu”, zamiast polegać na wyglądzie. To kontrola celu obszaru, nie celu autouzupełniania.
4. **Nie.** To ocena konkretnych elementów według dwóch kryteriów; nie ocena całej strony.

W praktyce skontroluj dostępne nazwy i role, nie tylko obraz strony. Nie wprowadzaj prawdziwych danych kontaktowych do ćwiczenia.

**Źródła:** [W3C: WCAG 2.2, 1.3.5](https://www.w3.org/WAI/WCAG22/Understanding/identify-input-purpose.html) i [1.3.6](https://www.w3.org/WAI/WCAG22/Understanding/identify-purpose.html).
