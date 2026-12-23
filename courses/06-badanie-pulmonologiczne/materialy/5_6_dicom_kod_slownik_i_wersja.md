# 5.6. Ten sam kod liczbowy, inny słownik lub wersja

**Cel:** sprawdzić, czy zgodny zapis kodu pozwala potwierdzić to samo znaczenie w metadanych technicznych tomografii.

## Teoria

W zwykłym krótkim kodzie DICOM wartość kodu jest odczytywana w słowniku wskazanym przez `Coding Scheme Designator`. Dwa słowniki mogą używać tego samego ciągu cyfr do różnych pojęć. `Coding Scheme Version` pomaga usunąć niejednoznaczność, jeśli znaczenie zależy od wersji. Brak wersji nie zawsze jest błędem: DICOM nie wymaga jej przy zmianach zgodnych wstecz. W ćwiczeniu słowniki są fikcyjne, a podana tabela mówi wprost, gdzie zgodność została zerwana.

## Przykład rozwiązany

Fikcyjny słownik 99LABA w wersji 1 opisuje kod 017 jako „Próba wstępna”; 99LABB w wersji 1 opisuje 017 jako „Próba kontrolna”. Ciąg cyfr jest identyczny, ale kodów nie wolno połączyć po samym 017. W tabeli znaczenia są różne, więc równość liczb niczego tu nie rozstrzyga.

## Zadanie

W fikcyjnym słowniku 99DEMO wersja 1 ma kod 042 równy „Tryb próbny”. Wersja 1.1 jawnie zachowuje to znaczenie. Wersja 2, niezgodna wstecz dla tego wpisu, definiuje 042 jako „Tryb kontrolny”. Karta A podaje `99DEMO / 042 / 1`. Porównaj z nią:

- B: `99DEMO / 042 / 1.1`;
- C: `99DEMO / 042 / 2`;
- D: `99DEMO / 042 / brak wersji`, bez dodatkowych informacji.

Sklasyfikuj każdy przypadek jako: to samo znaczenie, inne znaczenie lub znaczenie nieustalone w porównaniu z A. Wskaż, o jaką jedną informację poprosisz przy D. Czy zgodność znaczenia pojedynczego kodu wystarcza do uznania dwóch obrazów za równoważne?

## Odpowiedź i uzasadnienie

B: to samo znaczenie, bo tabela potwierdza zgodność dla 042. C: inne znaczenie, bo wersja 2 zmieniła ten wpis. D: nieustalone; poproś o wersję słownika użytego do zapisu albo równoważny zapis źródłowy, który jednoznacznie przypisuje definicję. Sam brak wersji nie pozwala potraktować rekordu jako błędnego w każdym kontekście. Zgodność jednego kodu nie potwierdza zgodności całej rekonstrukcji ani obrazów.

Źródło: [DICOM PS3.3, sekcja 8.2 o słowniku i wersji](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_8.2.html). Nie użyto rzeczywistych danych ani obrazów medycznych.
