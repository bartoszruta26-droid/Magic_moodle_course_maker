# 4.3. Wspólny znacznik czasu nie oznacza identycznego sygnału

**Cel:** rozpoznasz różnicę między przesunięciem przebiegów a stałą różnicą wartości na uproszczonej karcie porównawczej.

## Teoria

Urządzenie CGM mierzy glukozę w płynie śródmiąższowym, a nie bezpośrednio we krwi. Według ADA przy szybkich zmianach oba przebiegi mogą chwilowo różnić się w czasie. Na papierze użyjemy modelu, w którym drugi zapis jest wyłącznie opóźnioną kopią pierwszego. W rzeczywistości opóźnienie nie jest koniecznie stałe, a różnicę mogą powodować też inne warunki pomiaru. Nie przesuwamy automatycznie rzeczywistych danych o czas wyliczony z jednego punktu.

## Rozwiązany przykład

W modelu A są trzy odczyty: o 0 min wartość 10, o 5 min wartość 14 i o 10 min znowu 10. W modelu B ten sam pojedynczy szczyt 14 jest na 10 min. W tym ćwiczeniu B reaguje pięć minut później. O 5 min A może być wyżej niż B, a o 10 min niżej. Samo opóźnienie nie jest zatem stałym zawyżeniem ani zaniżeniem.

## Ćwiczenie samodzielne

Liczby są umowne, a oba zegary są zgodne.

| Minuta | A: zapis modelu krwi | B: zapis modelu czujnika |
| --- | ---: | ---: |
| 0 | 10 | 10 |
| 5 | 12 | 10 |
| 10 | 18 | 12 |
| 15 | 12 | 18 |
| 20 | 10 | 12 |

1. Wskaż minutę szczytu dla każdego zapisu i różnicę między nimi.
2. Oblicz B − A dla minut 10 i 15. Czy te dwie różnice pasują do tezy, że B stale zaniża?
3. Gdyby zachował się tylko wiersz z minuty 10, czy mógłbyś oszacować opóźnienie? Zapisz, czego brakuje.

## Odpowiedź i uzasadnienie

1. A osiąga 18 w 10. minucie, B w 15. minucie. Różnica w tym modelu wynosi 5 minut.
2. W 10. minucie: 12 − 18 = −6. W 15. minucie: 18 − 12 = +6. Zmiana znaku nie pasuje do stałego ujemnego przesunięcia wartości.
3. Nie. Jeden wiersz wskazuje rozbieżność w tym momencie, ale nie pokazuje kształtu obu przebiegów ani momentów odpowiadających sobie zdarzeń.

To ćwiczenie o interpretacji danych, a nie instrukcja postępowania z prawdziwymi odczytami lub leczeniem.

Źródło: [ADA, Diabetes Technology: Standards of Care in Diabetes—2026](https://doi.org/10.2337/dc26-S007).
