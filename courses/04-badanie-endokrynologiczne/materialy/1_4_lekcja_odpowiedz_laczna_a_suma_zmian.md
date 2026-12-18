# 1.4. Dwa sygnały: czy odpowiedź łączna przewyższa sumę zmian?

**Cel:** porównać odpowiedź na dwa umowne sygnały hormonalne z odpowiedzią oczekiwaną z prostego modelu addytywnego. Materiał do [klasyfikacji i funkcji hormonów](../1_4_klasyfikacja_i_funkcje_hormonow.md). To ćwiczenie rachunkowe na fikcyjnych danych, nie interpretacja oznaczeń hormonalnych.

## Teoria

Sygnały hormonalne mogą współdziałać: odpowiedź komórki na oba naraz nie musi być prostą sumą efektów obserwowanych osobno. Aby sprawdzić to w naszym modelu, porównujemy cztery warunki w tej samej skali: brak sygnału, tylko A, tylko B oraz A i B razem.

Najpierw odejmujemy odczyt wyjściowy od każdego odczytu. Jeśli prosta addytywność jest dobrym opisem, **zmiana przy obu sygnałach = zmiana po A + zmiana po B**. Nie dodajemy dwóch surowych odczytów, bo każdy obejmuje wartość wyjściową. Odpowiedź większa od tej sumy to tutaj wynik ponadaddytywny. W biologii wynik zależy m.in. od skali, badanego efektu i warunków porównania; nie jest sam w sobie dowodem konkretnego mechanizmu.

## Przykład rozwiązany

Bez sygnału: 10. Po A: 13, czyli +3. Po B: 12, czyli +2. Po A i B: 18, czyli +8. Model addytywny przewiduje zmianę +5 i odczyt 15. Zaobserwowana zmiana jest o 3 jednostki większa. Porównanie 18 z 13 + 12 = 25 byłoby błędem: odczyt wyjściowy zostałby policzony dwa razy.

## Zadanie samodzielne

| Próba | Bez sygnału | Tylko A | Tylko B | A i B |
| --- | ---: | ---: | ---: | ---: |
| 1 | 20 | 24 | 23 | 27 |
| 2 | 20 | 24 | 23 | 25 |
| 3 | brak odczytu | 24 | 23 | 29 |

Dla prób 1 i 2 oblicz trzy zmiany oraz oczekiwany odczyt łączny. Czy odczyt jest zgodny z modelem, mniejszy czy większy? W próbie 3 wskaż, czego brakuje do porównania. Wszystkie liczby są w tych samych jednostkach umownych.

## Odpowiedź i uzasadnienie

- **Próba 1:** zmiany +4, +3 i +7. Oczekujemy 20 + 4 + 3 = 27. Odczyt jest zgodny z prostym modelem addytywnym.
- **Próba 2:** zmiany +4, +3 i +5. Oczekujemy 27, a otrzymujemy 25, czyli o 2 mniej. Odczyt jest niższy od oczekiwanego, mimo że 25 przewyższa oba odczyty pojedyncze. Nie rozstrzyga to mechanizmu interakcji.
- **Próba 3:** potrzeba odczytu bez sygnału z porównywalnego warunku tej próby. Bez niego nie przeliczymy zmian; nie podstawiamy automatycznie wartości 20 z innych prób.

**Źródło tła fizjologicznego:** [OpenStax, Anatomy and Physiology 2e, § 17.2: Hormones, czynniki wpływające na odpowiedź komórki docelowej](https://openstax.org/books/anatomy-and-physiology-2e/pages/17-2-hormones). Model addytywny i liczby są dydaktyczne.
