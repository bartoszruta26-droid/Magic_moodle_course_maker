# 12.1. Kiedy wykonano czynność, a kiedy ją zapisano?

**Cel:** na podstawie dwóch znaczników czasu odtworzysz kolejność udokumentowanych czynności, nie zastępując brakującego czasu godziną zapisu.

## Teoria

W zapisie pochodzenia danych HL7 FHIR R5 pole `Provenance.occurred[x]` opisuje, kiedy odbyła się czynność, np. kiedy przenoszono plik. Może zawierać pojedynczą datę z czasem albo przedział. Pole `Provenance.recorded` opisuje chwilę odnotowania tej czynności. To dwa różne pytania. To, że wpis pojawił się później, nie znaczy, że odpowiada późniejszej czynności. Najpierw nazwij czynność: godzina importu pliku nie jest godziną wykonania badania.

## Przykład rozwiązany

W fikcyjnym rejestrze kursu import pliku rozpoczął się o **09:10** i zakończył o **09:14**. Wpis o imporcie zapisano o **09:26**. W `occurredPeriod` umieść 09:10–09:14, a w `recorded` godzinę 09:26. Import trwał **4 minuty**. Od jego zakończenia do zapisu upłynęło **12 minut**. Z tych danych nie da się ustalić godziny badania, którego dotyczy plik.

## Ćwiczenie samodzielne

Trzy karty dotyczą kopii plików szkoleniowych tego samego dnia, w tej samej strefie czasowej. Godziny podano w skrócie; to nie są pełne wartości FHIR.

| Karta | Kopiowanie | Zapis wpisu |
| --- | --- | --- |
| A | 11:02–11:05 | 11:19 |
| B | 11:08–11:10 | 11:11 |
| C | Nie podano | 11:12 |

1. Ułóż A i B według początku kopiowania, a następnie wszystkie trzy karty według czasu zapisu.
2. Oblicz, ile minut od zakończenia kopiowania czekano na zapis w A i B.
3. Napisz jedno zdanie o tym, czego można i czego nie można ustalić z karty C.

## Odpowiedź i uzasadnienie

1. Według początku kopiowania: **A, B**; C nie da się umieścić. Według czasu zapisu: **B, C, A**. Kolejności są różne, ponieważ porównujemy inne znaczniki.
2. **A: 14 minut** (11:19 − 11:05); **B: 1 minuta** (11:11 − 11:10). W żadnym z przypadków nie jest to czas trwania kopiowania.
3. „Wpis C zapisano o 11:12; czas kopiowania nie jest udokumentowany”. Nie wpisujemy 11:12 jako czasu kopiowania ani nie wyciągamy wniosku, że kopiowania nie było.

Przykład dotyczy wyłącznie czytania fikcyjnego rejestru, nie jest zaleceniem klinicznym ani kompletnym zapisem FHIR.

- [Program kursu: moduł 12.1](../course.md)
- [HL7 FHIR R5: `Provenance.occurred[x]` i `Provenance.recorded`](https://hl7.org/fhir/R5/provenance-definitions.html#Provenance.occurred_x_)
