# Semestr VIII · Moduł 107: przycisk mówi, czy treść jest rozwinięta

**Cel:** sprawdzisz, czy fikcyjna karta ćwiczenia udostępnia stan rozwinięcia, a nie tylko zmienia wygląd strzałki.

## Teoria

Osoba korzystająca z technologii asystującej potrzebuje nie tylko rozpoznawalnej nazwy i roli przycisku, lecz także aktualnego stanu kontrolki. W typowym wzorcu odsłaniania treści widoczność panelu jest powiązana z `aria-expanded` na przycisku: `false` oznacza panel zwinięty, `true` rozwinięty. Sama obrócona strzałka albo zmiana koloru nie przekazuje tego stanu programowo. Atrybut nie otwiera sam panelu: zachowanie i stan muszą się zmieniać zgodnie. Zwykły element przycisku HTML zapewnia podstawową obsługę aktywacji; dla wzorca odsłaniania sprawdza się Enter i Spację.

## Przykład rozwiązany

Przycisk „Rozwiązanie przykładu” ma na początku `aria-expanded="false"`, a rozwiązanie jest ukryte. Po Enter treść się pokazuje, ale atrybut pozostaje `false`. Mimo że przycisk ma sensowną nazwę i treść da się otworzyć klawiaturą, stan jest niespójny. Poprawka: po udanej zmianie widoczności opublikuj `true` dla otwarcia i `false` dla zamknięcia.

## Ćwiczenie samodzielne

W makiecie „Wskazówka do zadania” początkowo widać treść i atrybut ma wartość `true`. Pierwsza Spacja sprawia, że treść znika, a atrybut nadal jest `true`. Druga Spacja przywraca treść, lecz tym razem atrybut staje się `false`. Zapisz oczekiwane wartości po obu naciśnięciach. Zaproponuj próbę odbiorczą, która mierzy więcej niż wygląd ikony.

## Odpowiedź i uzasadnienie

Po pierwszej Spacji oczekujesz `false`, bo panel jest zwinięty. Po drugiej oczekujesz `true`, bo panel jest widoczny. Sprawdź najpierw nazwę i rolę przycisku, potem aktywuj go bez myszy i porównaj stan udostępniony w drzewie dostępności z widocznością panelu w każdym kroku. Powtórz z Enter. Jeśli masz czytnik ekranu, potwierdź, że zmiana jest odczytywana zgodnie z oczekiwaniem dla tego zestawu przeglądarki i czytnika. Nie traktuj próbki jako audytu całego kursu.

Źródła: [W3C WCAG 2.2, 4.1.2](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html) i [WAI-ARIA APG, Disclosure Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/).
