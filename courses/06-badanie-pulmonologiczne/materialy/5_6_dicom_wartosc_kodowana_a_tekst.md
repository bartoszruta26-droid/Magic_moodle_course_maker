# 5.6. Tak samo wyświetlona wartość może mieć inny typ

**Cel:** Rozpoznasz, kiedy dwa wpisy opisują tę samą kodowaną wartość i kiedy widzisz jedynie identyczny tekst.

## Teoria

W makrze pozycji treści DICOM rozróżnia się kodowaną nazwę parametru od wartości tego parametru. Typ `CODE` niesie wartość kodowaną, a `TEXT` niesie tekst. Tekst z pola `Code Meaning` pomaga człowiekowi odczytać znaczenie kodu, ale nie jest kluczem identyfikującym kod. W tym ćwiczeniu porównujemy prosty kod i oznaczenie tego samego słownika oraz zakładamy jego tę samą wersję. Sam napis wyświetlony w aplikacji nie mówi, czy pochodzi z kodu, czy z dowolnie wpisanego tekstu.

## Rozwiązany przykład

W dwóch fikcyjnych eksportach nazwa parametru jest zakodowana jednakowo: S/P1, „Tryb próbny”. W pierwszym wartość ma typ `CODE`, słownik S, kod M1 i znaczenie „Test”. W drugim wartość ma typ `TEXT` i treść „Test”. To zgodność napisu, nie potwierdzenie zgodności kodowanej wartości. Drugi wpis nie dostarcza kodu M1. Nie dopisujemy go na podstawie wyglądu.

## Ćwiczenie samodzielne

Poniższe wpisy dotyczą **tej samej kodowanej nazwy parametru**. Wiersze typu `CODE` używają tej samej wersji fikcyjnego słownika S.

| Wpis | Typ wartości | Kod wartości | Wyświetlany napis |
| --- | --- | --- | --- |
| A | CODE | S/M1 | Łagodny |
| B | CODE | S/M2 | Łagodny |
| C | CODE | S/M1 | Tryb łagodny |
| D | TEXT | brak kodu | Łagodny |

Porównaj każdy wpis z A. Wskaż, gdzie można potwierdzić ten sam kod wartości, gdzie kod jest inny, a gdzie można potwierdzić tylko zgodność napisu. Czy z tego porównania wynika zgodność rekonstrukcji?

## Odpowiedź i uzasadnienie

**B:** kod M2 jest inny mimo identycznego napisu. **C:** ten sam słownik i kod M1 oznaczają zgodną kodowaną wartość w zakresie ćwiczenia, mimo innego tekstu. **D:** zgodny jest tylko napis; brak kodu nie pozwala stwierdzić równości kodowanej wartości. Żadne z tych porównań nie wystarcza do potwierdzenia zgodności pozostałych parametrów, obrazów lub ich interpretacji.

Źródła: [DICOM PS3.3, makro pozycji treści, 10.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_10.2.html) i [znaczenie kodu, 8.3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_8.3.html). Kody są fikcyjne; nie używano obrazów medycznych.
