# 5.6. Odsyłacz do toru rentgenowskiego nie jest numerem wiersza

**Cel:** powiążesz wpis techniczny z odpowiednimi torami w fikcyjnych metadanych wieloenergetycznego Enhanced CT nawet po zmianie kolejności tabeli.

## Teoria

W makrze CT X-Ray Details pole Referenced Path Index (0018,9378) wskazuje wartość X-Ray Path Index (0018,937A) w Multi-energy CT Path Sequence. Gdy Multi-energy CT Acquisition ma wartość YES, to pole jest wymagane. Jeden wpis szczegółów może wskazywać kilka torów, jeśli je opisuje. Łączymy wartości identyfikatorów, nie pozycje wierszy w raporcie. [DICOM PS3.3, tabela C.8-125](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.8.15.3.9.html).

## Przykład rozwiązany

Wydruk listy torów posortowano alfabetycznie według etykiety roboczej. Pierwszy wiersz „A” ma X-Ray Path Index 2, drugi „B” ma indeks 1. Szczegóły z Referenced Path Index równym 1 dotyczą toru „B”, nie pierwszego wiersza. Jeśli wpis ma odsyłacz 1 oraz 2, opisuje oba tory. Etykiety A i B służą tylko do tego przykładu.

## Ćwiczenie samodzielne

W fikcyjnym wyciągu Multi-energy CT Acquisition = YES. Tabela torów w raporcie, niezależnie od kolejności danych źródłowych, wygląda tak:

| Etykieta robocza | X-Ray Path Index |
| --- | ---: |
| M | 3 |
| N | 1 |
| O | 2 |

Wpisy szczegółów: **X** odsyła do 2 i 3, **Y** do 1, **Z** nie ma pola Referenced Path Index. Wpisy dotyczą tego samego fikcyjnego obiektu.

1. Wskaż tory dla X i Y. Co się zmieni, jeżeli raport posortuje tory według indeksu?
2. Czy Z można przypisać do „pozostałego” toru? Jak opiszesz jego stan w kontroli wyciągu?
3. Czy z samego odsyłacza 2 wiadomo, z jakim napięciem zarejestrowano ekspozycję?

## Odpowiedź i uzasadnienie

1. **X → O i M; Y → N.** Sortowanie tabeli nie zmienia tych powiązań, bo porównujemy zapisane wartości.
2. **Nie.** Dla YES w dostarczonym wyciągu brakuje wymaganego pola Z. Nie dopisujemy odsyłacza przez zgadywanie. Jeśli to tylko wyciąg, osobno sprawdzamy, czy pole istnieje w źródłowym obiekcie, zanim ocenimy jego kompletność.
3. **Nie.** Odsyłacz identyfikuje tor, a nie napięcie. Napięcie szczytowe jest osobnym atrybutem KVP (0018,0060); jego wartość musi wynikać z właściwego wpisu, nie z liczby 2.

Fikcyjne metadane; bez obrazów, sterowania urządzeniem lub wniosku klinicznego. [Program kursu](../course.md).
