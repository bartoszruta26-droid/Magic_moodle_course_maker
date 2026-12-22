# Moduł 107. Stała instrukcja i przejściowy błąd pola

**Cel:** Zaprojektuj opis pola, który po poprawce usuwa nieaktualny błąd, lecz nadal podaje potrzebną instrukcję.

## Teoria
Etykieta mówi, czym jest pole. Stała instrukcja mówi, jak je wypełniać. Komunikat błędu opisuje problem wykryty teraz. Samo przeniesienie fokusu pozwala dotrzeć do pola, ale nie daje czytnikowi powiązania z instrukcją i błędem. W formularzu HTML `aria-describedby` może wskazywać kilka identyfikatorów w tym samym dokumencie, a `aria-invalid` oznacza stan błędu, nie zastępując jego tekstu.

## Przykład rozwiązany
Pole „Numer stanowiska” ma stałą instrukcję „Wpisz numer z karty”. Odwołanie `aria-describedby="stanowisko-pomoc"` pozostaje, zanim wykryto błąd. Po odrzuceniu wpisu „?” do opisu dochodzi `stanowisko-blad` z tekstem „Wpisz liczbę całkowitą”, a stan jest oznaczony jako niepoprawny. Po weryfikacji poprawki usuń odwołanie do błędu oraz stan niepoprawności, ale zachowaj `stanowisko-pomoc`.

## Ćwiczenie samodzielne
Projektujesz formularz oddania fikcyjnej karty edukacyjnej. Pole „Identyfikator grupy” ma stałą instrukcję „Użyj oznaczenia z karty zajęć”. Otrzymało błędną wartość „grupa B” zamiast formatu `B-04`. Podaj zestaw opisu i stan pola w trzech chwilach: przed wykrytym błędem, po odrzuceniu oraz po potwierdzeniu poprawki. Zaproponuj osobną próbę klawiaturą i odczytem.

## Odpowiedź i uzasadnienie
Przed błędem powiąż pole z `grupa-pomoc`. Po odrzuceniu zachowaj `grupa-pomoc`, dodaj `grupa-blad` o treści „Użyj formatu litera, łącznik i dwie cyfry, np. B-04” oraz ustaw `aria-invalid="true"`. Po potwierdzonej walidacji pozostaw wyłącznie `grupa-pomoc`, bez stanu błędu. Próba klawiaturą: odsyłacz z podsumowania dociera do pola i można je edytować. Próba odczytu: przy polu można ustalić etykietę i oba opisy przy błędzie, a po poprawie nadal usłyszeć instrukcję bez starego błędu. Zaliczenie próby klawiaturą nie dowodzi zaliczenia próby odczytu.

Źródła: [W3C WAI, ARIA1](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA1), [W3C WAI, ARIA21](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA21). To projekt i scenariusz próby, nie certyfikat zgodności.
