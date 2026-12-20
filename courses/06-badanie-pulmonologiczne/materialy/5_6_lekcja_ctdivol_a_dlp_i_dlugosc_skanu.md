# 5.6. Ten sam CTDIvol, różny DLP

**Cel:** oblicz iloczyn dawka–długość (DLP) i wyjaśnij, dlaczego jego wartości nie można odczytać jako indywidualnej dawki na narząd.

## Teoria

CTDIvol w mGy opisuje wyjście skanera odniesione do standardowego fantomu. DLP w mGy·cm uwzględnia również długość skanowania. W uproszczonym przykładzie jednej akwizycji mnożymy średni CTDIvol dla tej akwizycji przez długość używaną w obliczeniu DLP. Nie zastępujemy jej liczbą zapisanych obrazów, bo z tej samej akwizycji można zrekonstruować obrazy w kilku seriach.

## Rozwiązany przykład

W dwóch fikcyjnych akwizycjach użyto tego samego fantomu odniesienia. CTDIvol wynosi w obu 5 mGy, a długości użyte w raportach wynoszą 20 i 32 cm.

| Akwizycja | CTDIvol (mGy) | Długość (cm) | DLP (mGy·cm) |
| --- | ---: | ---: | ---: |
| A | 5 | 20 | 100 |
| B | 5 | 32 | 160 |

W B DLP jest o 60% większy z powodu dłuższego zakresu przy tym samym CTDIvol. Nie znaczy to, że każdy narząd otrzymał o 60% większą dawkę.

## Zadanie samodzielne

Z akwizycji C o CTDIvol 4 mGy i długości 30 cm zapisano dwie serie rekonstrukcji. Akwizycja D na tym samym fantomie ma CTDIvol 6 mGy i długość 20 cm. Oblicz DLP dla C i D. Czy druga seria C podwaja DLP? Czy identyczny DLP potwierdza identyczną dawkę w narządach?

## Odpowiedź i uzasadnienie

C: 4 × 30 = **120 mGy·cm**. D: 6 × 20 = **120 mGy·cm**. Druga rekonstrukcja nie jest dodatkową akwizycją, więc nie podwaja DLP. Równość iloczynów nie dowodzi równości dawek narządowych: wskaźnik nie mówi, które narządy znalazły się w zakresie ani jak energia rozłożyła się w ciele.

## Źródła i granice

[AAPM, raport 96, §3.6](https://www.aapm.org/pubs/reports/RPT_96.pdf#page=16) definiuje DLP; [raport 204 AAPM](https://www.aapm.org/pubs/reports/detail.asp?docid=143) rozróżnia wskaźniki wyjścia skanera i dawkę pacjenta. To fikcyjny odczyt raportu, nie zalecenie doboru parametrów badania.
