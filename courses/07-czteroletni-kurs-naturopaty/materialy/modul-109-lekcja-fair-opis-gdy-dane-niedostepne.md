# Moduł 109. Opis zbioru pozostaje przydatny, gdy nie można pobrać danych

**Cel:** rozdziel wykrywalność opisu, zasady dostępu i faktyczną dostępność pliku w projekcie końcowym.

## Teoria

Zasady FAIR nie wymagają, by każde dane były publiczne. A1.2 przewiduje, że sposób dostępu może używać uwierzytelnienia i kontroli uprawnień, gdy jest to potrzebne. A2 mówi o utrzymaniu dostępnego opisu również wtedy, gdy dane nie są już dostępne. Metadane mówią, czego dotyczył zbiór, jaką miał wersję i jak wygląda dostęp. Nie są samym plikiem ani dowodem, że odbiorca może go pobrać. Opis udostępniany szerzej również powinien pomijać niepotrzebne dane o osobach.

## Przykład rozwiązany

Fikcyjny projekt zawiera arkusz wyników ćwiczeń szkoleniowych. W katalogu jest opis wersji 1.2, daty i kolumn. Sam arkusz wymaga uprawnienia. To nie jest publiczny plik: odbiorca może jednak poznać wersję i sposób uzyskania dostępu. Gdy plik zostanie wycofany, opis może pozostać z czytelną informacją „wersja 1.2 wycofana; plik niedostępny”, zamiast udawać aktualny odsyłacz do pobrania.

## Ćwiczenie samodzielne

- A: opis wersji, typów kolumn i statusu jest otwarty; plik otrzymują uprawnieni.
- B: plik wycofano, jego opis nadal działa, lecz przycisk obiecuje „Pobierz plik”.
- C: publiczny katalog zwraca pustą stronę, a w zespole działa prywatny plik.

Dla każdego przypadku nazwij, co wiadomo o opisie i pliku. Zmień komunikat B i zaproponuj, co przywrócić w C bez otwierania dostępu do pliku.

## Odpowiedź i uzasadnienie

A: opis jest dostępny, plik kontrolowany. B: zachowaj opis, zaznacz brak pliku i usuń obietnicę pobrania; wskaż zamiennik tylko wtedy, gdy go zweryfikowano. C: plik zespołu nie zastępuje dostępu do opisu. Przywróć rekord z identyfikatorem, tytułem, wersją, informacją o ograniczeniu i kontaktem funkcyjnym, bez wierszy danych. Te trzy próby dotyczą wybranych zasad dostępności FAIR, nie całej oceny FAIR ani obowiązku prawnego. Wszystkie rekordy są fikcyjne.

Źródło: [Wilkinson i in., *The FAIR Guiding Principles*, A1.2 i A2](https://www.nature.com/articles/sdata201618).
