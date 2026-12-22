# Moduł 107. Podsumowanie błędów powinno prowadzić do miejsc poprawy

**Cel:** zaprojektujesz podsumowanie wielu błędów, które pozwala przejść klawiaturą do właściwego pola.

## Teoria

Po nieudanej próbie wysłania formularza podsumowanie błędów daje wspólny punkt startu. Każdy punkt listy powinien wskazywać problem i prowadzić do odpowiedniego pola. Przy polu pozostaje krótkie, powiązane z nim wyjaśnienie. W3C Design System zaleca skierowanie fokusu na podsumowanie po nieudanym wysłaniu, aby można było od razu poznać błędy. Nie chodzi o przenoszenie fokusu przy każdym znaku. Sam czerwony kolor, ogólne „popraw dane” albo odsyłacz do całej strony nie wystarczą.

## Rozwiązany przykład

W fikcyjnym formularzu projektu brakuje tytułu, a pole liczby stron zawiera słowo. Pod nagłówkiem „Sprawdź dwa pola” są odsyłacze „Wpisz tytuł pracy” i „Podaj liczbę stron cyframi”. Pierwszy prowadzi do tytułu, drugi do liczby stron. Wpisany wcześniej opis projektu zostaje zachowany. Po poprawie pierwszego błędu i ponowieniu próby podsumowanie zawiera już tylko komunikat o liczbie stron.

## Ćwiczenie samodzielne

Uczestnik podał tytuł i opis, ale nie wybrał formatu załącznika i wpisał nieistniejący termin „31 lutego”. Zaproponuj dwa odsyłacze w podsumowaniu i wskaż ich cele. Zapisz, co powinno się stać z tytułem i opisem oraz co sprawdzisz klawiaturą po poprawieniu tylko terminu.

## Odpowiedź i uzasadnienie

„Wybierz format załącznika” prowadzi do wyboru formatu. „Podaj istniejącą datę” prowadzi do pola terminu, gdzie widoczna jest wskazówka dotycząca formatu daty. Tytuł i opis powinny pozostać bez zmian. Po ponownej próbie sprawdź, czy podsumowanie wskazuje wyłącznie brak formatu i czy aktywowanie odsyłacza klawiaturą pozwala przejść do odpowiedniej kontrolki. W próbie z czytnikiem sprawdź, czy przy polu słyszalna jest powiązana wskazówka, a nie sam kolor lub ogólne „błąd”.

**Źródło:** [W3C Design System: obsługa błędów formularzy](https://design-system.w3.org/styles/form-errors.html). To fikcyjne ćwiczenie projektowe, nie potwierdzenie zgodności wdrożonej strony.
