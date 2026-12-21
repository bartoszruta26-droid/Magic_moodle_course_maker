# 3.11. Ten sam kod na poziomie obserwacji i jej składnika

**Cel:** rozpoznać, kiedy jedna wartość została w fikcyjnym formularzu zapisana podwójnie na dwóch poziomach rekordu.

## Teoria

W [HL7 FHIR R5, Observation, reguła obs-7](https://hl7.org/fhir/R5/observation-definitions.html#Observation) jeśli kod składnika jest taki sam jak kod całej obserwacji, na poziomie głównym nie może być wartości `Observation.value[x]`; wartość tej cechy znajduje się w składniku. W przykładach „ten sam kod” oznacza identyczny wpis kodowania, a nie tylko identyczny napis widoczny na ekranie. Dochowanie tej pojedynczej reguły nie zastępuje walidacji całego zasobu ani profilu.

## Rozwiązany przykład

W karcie szkoleniowej kod K oznacza odczyt na planszy. Obserwacja z kodem K ma wartość 12 i zawiera składnik z tym samym kodem K, również z wartością 12. To konflikt z obs-7, mimo że liczby się zgadzają. Jeżeli używamy tego złożonego rekordu, pozostawiamy wartość 12 w składniku K, a nie powielamy jej jako wartości głównej. Gdy źródła podają różne liczby, nie uzgadniamy ich samą redakcją formularza; sprawdzamy, co rzeczywiście zarejestrowano.

## Zadanie samodzielne

Trzy fikcyjne wiersze mają uproszczone kody. K oznacza odczyt z planszy. T to osobny kod opisujący czas wykonania zadania. Dwóm różnym kodom formularz omyłkowo może nadać ten sam napis „wynik”.

| Karta | Kod główny | Wartość główna | Kod składnika | Wartość składnika |
|---|---|---:|---|---:|
| A | K | 15 | K | 15 |
| B | K | — | K | 15 |
| C | K | 15 | T | 20 |

1. Która karta narusza obs-7? Wskaż dokładne pole do usunięcia, jeśli pozostawiamy strukturę złożoną.
2. Czy karta B traci wartość 15 tylko dlatego, że pole główne jest puste?
3. Czy w C ten sam napis „wynik” wystarcza do stwierdzenia naruszenia obs-7? Co trzeba sprawdzić, zanim połączy się interpretację obu liczb?

## Odpowiedź i uzasadnienie

1. **A**. Usunąć powielone `Observation.value[x]`; zostawić 15 w `Observation.component.value[x]` składnika K.
2. **Nie.** Liczba jest w składniku K. Brak wartości na poziomie głównym nie jest w tym przykładzie brakiem obserwacji.
3. **Nie.** Reguła dotyczy kodowania, nie samej etykiety, a K i T są różne. Trzeba ustalić znaczenie obu kodów oraz jednostki i upewnić się, że obie liczby opisują tę samą próbę. Sama obs-7 nie orzeka, czy cała struktura jest prawidłowa.

Nie podajemy prawdziwych kodów klinicznych, danych osobowych ani interpretacji wyniku pacjenta.
