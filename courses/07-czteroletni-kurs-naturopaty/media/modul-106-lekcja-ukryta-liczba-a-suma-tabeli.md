# Moduł 106 · Ukryta liczba może pozostać widoczna w sumie

[Wróć do planu semestru VIII](../course.md#rok-iv--semestr-viii)

**Cel:** sprawdzisz przed udostępnieniem fikcyjnego podsumowania, czy usuniętą liczbę można nadal wywnioskować z pozostałych liczb.

## Teoria

Usunięcie komórki z tabeli nie zawsze wystarcza do zabezpieczenia danych. Jeżeli obok pozostaje suma i wszystkie pozostałe składniki, brakującą liczbę można odtworzyć przez odejmowanie. Podobny problem może wystąpić między dwiema tabelami, jeśli jedna obejmuje tylko podzbiór drugiej. Dlatego oceniamy **cały zestaw informacji do udostępnienia**, również wcześniejsze zestawienia, a nie tylko pojedynczą komórkę. Odzyskanie małej liczby nie jest automatycznie ustaleniem czyjejś tożsamości, ale może zwiększyć ryzyko w połączeniu z innymi informacjami.

## Przykład rozwiązany

W fikcyjnym raporcie warsztatu A wpisano **12 zgłoszeń łącznie**. Pokazano też **11 zgłoszeń zwykłych**, a liczbę zgłoszeń wymagających indywidualnego terminu ukryto. W modelu te dwie kategorie są rozłączne i obejmują całość. Z pozostałych pól wynika **12 − 11 = 1**. Samo ukrycie komórki niczego więc nie zmieniło. Jeśli celem raportu jest jedynie podanie liczby zgłoszeń, można zrezygnować z podziału, po sprawdzeniu, czy nie ma już innego opublikowanego podsumowania pokazującego 11.

## Ćwiczenie samodzielne

Zespół przygotowuje podsumowanie fikcyjnego warsztatu B. W szkicu są trzy rozłączne kategorie: 9 zgłoszeń z formularza, 7 zgłoszeń pocztą i niewidoczna liczba zgłoszeń w inny sposób. Podano sumę 18.

1. Co ujawnia zestaw widocznych liczb?
2. Zespół usuwa oba wiersze z wartościami 9 i 7, ale w drugim publicznym raporcie opartym na tym samym zbiorze pozostaje zdanie „formularzem lub pocztą wpłynęło łącznie 16 zgłoszeń”. Czy to rozwiązuje problem?
3. Zaproponuj, co zmienić, jeżeli odbiorca potrzebuje tylko ogólnej liczby zgłoszeń. Nie zakładaj, że możesz usunąć już publiczny raport.

## Odpowiedź i uzasadnienie

1. **18 − (9 + 7) = 2** zgłoszenia innym sposobem.
2. Nie: **18 − 16 = 2**. Trzeba oceniać informacje łącznie.
3. Jeżeli raport z liczbą 16 już jest publiczny, **nie udostępniaj dokładnej sumy 18 w tej postaci i zacznij od uzgodnienia wersji podsumowania**. Można rozważyć szersze zestawienie służące temu samemu celowi i ponownie sprawdzić, czy łączenie go z wcześniejszym raportem nie daje tego samego wyniku. Sama zmiana kolumn nie zapewnia ochrony.

**Źródło metodologiczne:** [Office for National Statistics, kontrola ujawniania danych w tabelach](https://www.ons.gov.uk/methodology/methodologytopicsandstatisticalconcepts/disclosurecontrol/policyonprotectingconfidentialityintablesofbirthanddeathstatistics), fragmenty o sumach oraz różnicowaniu zestawień. Liczby są fikcyjne. Lekcja nie ustanawia progu ani reguły prawnej dopuszczalnej publikacji.
