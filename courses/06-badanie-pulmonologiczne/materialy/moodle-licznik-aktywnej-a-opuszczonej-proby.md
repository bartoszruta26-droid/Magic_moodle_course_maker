# Moodle: licznik aktywnej próby a zachowanie po jej opuszczeniu

**Cel:** nie przenosić wyniku próby z aktywnym licznikiem na scenariusz, w którym kursant opuścił quiz. W fikcyjnym quizie pulmonologicznym limit upływa o 10:20, a dla opuszczonych prób ustawiono trzy minuty na samo oddanie.

| Fikcyjna sytuacja | Czego oczekujemy w teście? |
| --- | --- |
| Kursant pozostaje w aktywnej próbie, licznik działa, strona ma połączenie. Limit upływa o 10:20. | Licznik oddaje próbę automatycznie przy końcu czasu. Trzy minuty z ustawienia dla opuszczonej próby nie oznaczają dalszej pracy na tej stronie. |
| Kursant opuszcza próbę przed 10:20, a wraca o 10:21. | W tym scenariuszu dodatkowe okno pozwala oddać zapisane odpowiedzi bez dodawania lub zmiany odpowiedzi. |
| O 10:20 strona jest wprawdzie widoczna, ale połączenie zostało przerwane przed upływem czasu; nie ma potwierdzenia oddania. | Nie wnioskuj o oddaniu tylko z widoku licznika. Po odzyskaniu połączenia sprawdź stan próby i rejestr na instancji testowej. |

**Klucz (4 pkt):** 1 pkt za każdy przypadek i 1 pkt za oddzielenie obserwacji ekranu od potwierdzenia przez instancję. Do raportu wpisz ustawienie upływu czasu, warunki połączenia oraz faktyczny stan próby.

**Źródło:** [MoodleDocs: działanie licznika i ustawienia po upływie czasu](https://docs.moodle.org/503/en/Quiz_settings#Timing).

**Materiał poprzedzający:** [Okres na oddanie a edycja odpowiedzi](moodle-okres-na-oddanie-a-edycja.md).
