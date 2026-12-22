# Moduł 107. Błąd odpowiedzi a brak możliwości sprawdzenia (8 pkt)

**Cel:** Dobierz komunikat i następną akcję do przyczyny problemu w formularzu edukacyjnym.

## Teoria
Walidacja może wskazać konkretną wartość do poprawy albo nie rozstrzygnąć poprawności, gdy usługa nie działa. W pierwszej sytuacji wskazówka przy polu pomaga je naprawić. W drugiej ogólna informacja o stanie usługi jest uczciwsza niż przypisanie błędu użytkownikowi. Nie ogłaszaj przyjęcia formularza bez potwierdzenia.

## Przykład rozwiązany
Fikcyjne pole „Liczba stron” zawiera 12 przy dopuszczonym zakresie 1–8: podaj instrukcję przy polu. Gdy wartość wynosi 5, ale nie działa usługa sprawdzająca, komunikat brzmi „Nie udało się sprawdzić formularza. Wpisane dane są nadal w tym formularzu. Spróbuj sprawdzić ponownie”. Nie oznaczaj 5 jako niepoprawnego tylko z powodu awarii.

## Zadanie
Fikcyjny formularz ćwiczenia ma pole „Kod grupy” w formacie `B-04` i pole „Komentarz”. Pole z komentarzem jest wypełnione.
1. W przypadku A kod to `B04`; reguła formatu jest znana i jednoznacznie odrzuca tę wartość. Napisz komunikat i wskaż, gdzie go umieścisz.
2. W przypadku B kod ma poprawny format `B-04`, lecz usługa potwierdzająca grupę zwraca „niedostępna”. Napisz komunikat i wskaż, czego nie wolno oznaczyć jako błędne lub przyjęte.
3. Dla B opisz, które informacje zachowasz i jakie działanie umożliwisz. Załóż, że aplikacja może zachować tekst w otwartym formularzu, ale nie ma potwierdzenia zapisu na serwerze.
4. Podaj po jednym sprawdzalnym kroku dla klawiatury i czytnika, aby A i B nie myliły się ze sobą.

Źródła: [GOV.UK Design System: Error message](https://design-system.service.gov.uk/components/error-message/#when-not-to-use-this-component), [W3C WAI: User Notification](https://www.w3.org/WAI/tutorials/forms/notifications/).
