# Moduł 107. Dźwięk uruchamiany sam a dźwięk na życzenie

**Cel:** rozpoznasz, kiedy dźwięk w lekcji wymaga osobnego sterowania, i zaproponujesz sposób sprawdzenia tego bez wyciszania całego urządzenia.

## Teoria

Dźwięk, który rusza bez wyraźnej decyzji użytkownika, może zagłuszyć czytnik ekranu. Według WCAG 2.2, kryterium 1.4.2 (poziom A), jeśli taki dźwięk gra **dłużej niż 3 sekundy**, strona musi dać możliwość wstrzymania lub zatrzymania tego dźwięku albo niezależnej od systemu regulacji jego głośności, włącznie z wyciszeniem. Wyciszenie urządzenia nie spełnia tego warunku. Przycisk opisany „Odtwórz nagranie” daje wyraźny wybór; ogólny przycisk „Dalej” nie zapowiada, że po przejściu rozpocznie się dźwięk.

## Rozwiązany przykład

Po otwarciu fikcyjnej lekcji automatycznie gra 12 sekund podkładu. Jedyny dostępny regulator wycisza cały system. Kryterium nie jest spełnione: wyciszenie razem z czytnikiem nie umożliwia posłuchania jego komunikatów. Najprościej wyłączyć autostart i dać przycisk „Odtwórz podkład”. Jeżeli dźwięk ma startować sam, można zamiast tego umieścić na początku strony dostępny z klawiatury przycisk „Zatrzymaj podkład”.

## Samodzielna praktyka

Oceń trzy fikcyjne warianty przy założeniu, że opis dokładnie odpowiada działaniu strony.

1. Po przejściu przyciskiem „Dalej” słychać niezapowiedziany sygnał trwający dokładnie 3 sekundy; nie powtarza się.
2. Po tym samym przejściu zaczyna się 3,2 sekundy niezapowiedzianego dźwięku. Regulator pozwala ściszyć wyłącznie odtwarzacz, aż do zera, bez zmiany głośności systemu.
3. Nagranie trwające 20 sekund rozpoczyna się dopiero po naciśnięciu „Odtwórz nagranie”.

Wskaż, kiedy kryterium wymaga osobnej kontroli. Zaproponuj jedną próbę sprawdzającą działanie regulatora w wariancie 2.

### Odpowiedź i uzasadnienie

1. Trzy sekundy nie przekraczają granicy „dłużej niż 3 sekundy”. Mimo to warto unikać niezapowiedzianego dźwięku.
2. Kryterium wymaga kontroli, a opisany osobny regulator ją zapewnia. Sprawdź z klawiatury, czy można wyciszyć tylko lekcję do zera, gdy komunikat czytnika ekranu nadal słychać na dotychczasowym poziomie.
3. Użytkownik świadomie uruchamia nagranie, więc ta część kryterium dotycząca autostartu nie ma zastosowania. Nie oznacza to zwolnienia z innych wymagań dla odtwarzacza lub nagrania.

Źródło: [W3C: objaśnienie WCAG 2.2, kryterium 1.4.2 Audio Control](https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html).
