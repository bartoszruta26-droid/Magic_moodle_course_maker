# Moduł 106. Zadanie oceniane: spójność pliku a potwierdzone pochodzenie

**Cel:** rozróżnić wynik porównania sumy kontrolnej i dowód pochodzenia dokumentu. [Program kursu](../../course.md). Fikcyjna instrukcja warsztatowa, bez danych osobowych.

## Teoria

Skrót kryptograficzny jest obliczany z zawartości pliku. Zgodność z wartością podaną w sprawdzonym miejscu pozwala zweryfikować integralność względem tej wartości. Zgodność samego pliku i sumy z tego samego nieznanego miejsca nie wskazuje autora. Poprawnie zweryfikowany podpis cyfrowy, powiązany z wcześniej zweryfikowanym wydawcą, dostarcza dodatkowego dowodu pochodzenia. Żaden z tych mechanizmów nie ocenia prawdziwości treści. [NIST: Digital Signature Standard](https://csrc.nist.gov/pubs/fips/186-5/final).

## Przykład rozwiązany

Sala warsztatowa otrzymała PDF z kartą metod i skrót z niezależnie zweryfikowanego katalogu organizatora dla wersji 2. Zgodność potwierdza, że pobrany plik odpowiada pozycji w katalogu. Nie mówi, czy opisane metody są poprawne ani odpowiednie do danej grupy.

## Zadanie (8 pkt)

Zespół ma trzymać się zatwierdzonej wersji 3 i nie udostępniać pliku jako oficjalnego, gdy ustalenia są niepełne.

- **A:** PDF i jego pasujący skrót są w jednej wiadomości z nierozpoznanego adresu. Brak podpisu i niezależnego punktu odniesienia.
- **B:** skrót PDF nie zgadza się ze skrótem wersji 3 z uzgodnionego, zweryfikowanego katalogu. Nazwa pliku wygląda prawidłowo.
- **C:** podpis pasuje do zawartości PDF i do wcześniej zweryfikowanego klucza organizatora, ale podpisany dokument jest oznaczony jako **wersja 2**.

1. Dla każdej sytuacji opisz, co udało się potwierdzić i czego nie.
2. Dla B zapisz jedno neutralne, konkretne zdanie do zespołu. Nie przypisuj przyczyny rozbieżności bez dowodu.
3. Dla C wyjaśnij różnicę między pochodzeniem a aktualnością i podaj, czego potrzeba przed udostępnieniem wymaganej wersji.
