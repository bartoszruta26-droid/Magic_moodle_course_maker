# Moodle 4.1 · Odbiór eksportu kategorii GIFT

**Cel:** sprawdzić, czy plik GIFT przenosi pytania wraz z informacją o ich kategoriach. Karta jest planem odtwarzalnej próby na osobnej instancji szkoleniowej, nie raportem z wykonanego importu.

1. W dwóch fikcyjnych kategoriach podrzędnych zapisz po jednym pytaniu o jednoznacznej nazwie: `FIX-A` i `FIX-B`. Materiał może dotyczyć rozróżnienia obserwacji i interpretacji, bez rzeczywistych danych.
2. Wyeksportuj pytania w GIFT, włączając dane kategorii. Osobno wykonaj eksport bez tej opcji. Przed porównaniem sprawdź, czy w eksportowanym zakresie są oba pytania; jeżeli nie, nie interpretuj braku kategorii jako problemu z dyrektywą.
3. Dla każdej nazwy odnotuj najbliższą poprzedzającą dyrektywę `$CATEGORY:`, jeśli występuje. Zapisz zaobserwowaną ścieżkę i kontekst, nie zakładaj konkretnego prefiksu.
4. Jeśli wykonujesz import kontrolny, użyj pustej kopii testowej i sprawdź pozycję obu pytań w banku. Rozdziel wynik odczytu pliku i wynik umieszczenia pytań po imporcie.

| Obserwacja w pliku | Ocena |
| --- | --- |
| Oba pytania i dwie różne spodziewane ścieżki | Plik zachowuje rozróżnienie; nie przesądza wyniku ponownego importu |
| Oba pytania bez dyrektyw | Tekst pytań jest obecny; plik sam nie udokumentował podziału kategorii |
| Brak jednego pytania | Niepełna próba; sprawdzić zakres eksportu przed oceną ścieżek |

**Kryterium odbioru:** zanotowano wersję Moodle, ustawienie eksportu, dwie nazwy i dwie zaobserwowane ścieżki lub jawny brak. Surowej ścieżki z innego kontekstu nie traktuje się jako potwierdzenia docelowej kategorii.

**Źródło:** [MoodleDocs 4.1, GIFT format](https://docs.moodle.org/401/en/GIFT_format), opis zapisu kategorii i kontekstu oraz propozycja wyeksportowania pytań z danymi kategorii w celu sprawdzenia struktury.
