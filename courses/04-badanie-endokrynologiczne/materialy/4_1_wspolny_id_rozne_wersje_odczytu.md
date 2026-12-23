# 4.1. Ten sam identyfikator odczytu nie oznacza tej samej wersji

**Cel:** sprawdzić, czy dwie sumy rzeczywiście współdzielą tę samą liczbę, zanim uznamy ich wyniki za sprzeczne.

## Teoria

Dwie sumy mogą wskazywać ten sam identyfikator odczytu B, lecz korzystać z różnych zachowanych wersji tego odczytu. Jeżeli obie używają tej samej wersji, trzeba znaleźć jedną liczbę B zgodną z obiema sumami. Jeżeli używają różnych wersji, sprawdzamy każdą sumę względem jej odczytu. Sama zgodność arytmetyczna nie dowodzi, że użyto właściwej wersji: potrzebny jest odsyłacz do źródła.

## Przykład rozwiązany

Fikcyjny raport R używa B w wersji 1 i sumuje 2,00 + 0,91 = 2,91. Raport S używa B w wersji 2 i sumuje 3,00 + 1,01 = 4,01. Te dwie sumy są spójne z zapisanymi wersjami. Gdyby porównujący wymagał jednego B w obu raportach, uzyskałby sprzeczne wartości 0,91 i 1,01. Sprzeczne byłoby jego założenie o wspólnej wersji, niekoniecznie raporty.

## Zadanie

W dwóch raportach zapisano sumy do jednej cyfry po przecinku, zgodnie z regułą „przy dokładnej połowie wybierz parzystą ostatnią cyfrę”. Składniki w źródle są zapisane na siatce setnych. Raport R: 1,20 + B, wynik 2,2. Raport S: 2,72 + B, wynik 3,6. Przed sprawdzeniem odsyłaczy widzisz jedynie wspólną nazwę B. Później rejestr potwierdza, że R użył B v1 = 0,96, a S B v2 = 0,92.

1. Wyznacz dopuszczalne wartości B dla R oraz dla S przy założeniu jednej liczby. Czy przedziały się przecinają?
2. Sprawdź każdy raport z przypisaną wersją B. Czy oba wyniki się zgadzają?
3. Czy z samych zaokrąglonych raportów można było ustalić wersje? Jaką informację warto zachować przy każdej sumie?

## Odpowiedź i uzasadnienie

R przyjmuje sumy 2,15–2,25, więc B mieści się w 0,95–1,05. S przyjmuje 3,55–3,65, więc B mieści się w 0,83–0,93. Skrajne wartości są włączone, bo docelowe ostatnie cyfry 2 i 6 są parzyste. Przedziały się nie przecinają, więc jedna liczba B nie daje obu wyświetlanych sum. Jednak R daje 1,20 + 0,96 = 2,16 → 2,2, a S daje 2,72 + 0,92 = 3,64 → 3,6. Same sumy nie identyfikują użytych wersji. Zapisz identyfikator i wersję odczytu przy każdej sumie i nie nadpisuj starszej wersji w rejestrze na potrzeby sprawdzenia.

Źródło reguły zaokrąglania: [NIST SP 811, dodatek B.7](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors). Wszystkie liczby są fikcyjne, bez jednostki klinicznej ani progu decyzyjnego.
