# 5.6. Suma DLP a sumy według fantomu w raporcie TK

**Cel:** sprawdź sumę DLP z kilku zdarzeń napromienienia i nie dodawaj ponownie wartości z wierszy podsumowania.

## Teoria

W raporcie dawki TK DICOM odrębne zdarzenia napromienienia mogą mieć osobne wartości DLP. W szablonie TID 10012 `CT Dose Length Product Total` sumuje te wartości w zakresie danego raportu. Raport może również rozdzielić tę sumę na podsumowania dla poszczególnych fantomów odniesienia. Podsumowania nie są kolejnymi zdarzeniami. Ponowna rekonstrukcja obrazów z tego samego zdarzenia również nie jest kolejnym napromienieniem.

## Rozwiązany przykład

W fikcyjnym raporcie są trzy odrębne zdarzenia. Wartości są już odczytane z raportu, nie wyliczamy ich z obrazów:

| Zdarzenie | Fantom | DLP (mGy·cm) |
| --- | --- | ---: |
| A | 32 cm | 100 |
| B | 32 cm | 60 |
| C | 16 cm | 40 |

Suma dla fantomu 32 cm to **160**, dla fantomu 16 cm **40**, a suma całego zakresu raportu **200 mGy·cm**. Jeżeli A i B częściowo obejmowały tę samą okolicę, nadal są dwoma zdarzeniami. Nie sumujemy długości unikalnego obszaru obrazu zamiast wartości raportu. Nie dodajemy też 160 i 40 do już wyliczonych 200.

## Zadanie samodzielne

W drugim fikcyjnym raporcie zdarzenia D i E mają DLP 35 i 85 mGy·cm dla fantomu 32 cm. Zdarzenie F ma DLP 55 mGy·cm dla fantomu 16 cm. Z D powstały dwie serie obrazów. Oblicz sumy częściowe i łączną. Co można potwierdzić, jeśli ktoś pokazuje tylko wiersze D i E, a F zasłonięto i nie widać całkowitego DLP?

## Odpowiedź i uzasadnienie

Fantom 32 cm: 35 + 85 = **120 mGy·cm**. Fantom 16 cm: **55 mGy·cm**. Razem **175 mGy·cm**. Druga seria z D nie dodaje kolejnej wartości. Z widocznych wierszy D i E można potwierdzić jedynie ich sumę, 120 mGy·cm; to nie jest potwierdzenie całego raportu. Nawet przy dostępie do wszystkich wierszy DLP nie jest indywidualną dawką w narządzie.

## Źródło i granice

[DICOM PS3.16, TID 10012, wiersze 2–3b](https://dicom.nema.org/medical/dicom/current/output/chtml/part16/sect_tid_10012.html) definiuje zakres, sumę DLP i sumy według fantomu. Ćwiczenie dotyczy czytania fikcyjnego raportu, nie doboru parametrów TK ani oceny indywidualnej dawki.
