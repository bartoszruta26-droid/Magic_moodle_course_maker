# 5.11. Zakryty napis a dane zapisane w pikselach

**Cel:** rozpoznać, czy napis zniknął tylko z podglądu, czy zmieniły się także dane obrazu, i nie pomylić tego z potwierdzeniem pełnej anonimizacji.

## Teoria

Napis widoczny na obrazie może należeć do zapisanych pikseli albo do osobnej warstwy wyświetlania. Ukrycie warstwy lub nałożenie prostokąta zmienia podgląd, ale samo nie potwierdza zmiany zapisanych pikseli. W DICOM opcja **Clean Pixel Data** wymaga usunięcia z danych pikselowych informacji objętych profilem. Samo ustawienie deklaracji `Burned In Annotation (0028,0301)` na `NO` nie zastępuje tej kontroli i nie potwierdza oczyszczenia wszystkich pozostałych elementów pliku.

## Rozwiązany przykład

Na fikcyjnej karcie zapisane piksele zawierają napis „MODEL A”. Po nałożeniu pola w podglądzie napisu nie widać, ale kopia przechowuje te same piksele. Wniosek: zmieniono podgląd, nie zapis napisu. Taki rezultat nie może być podstawą potwierdzenia anonimizacji.

## Zadanie samodzielne

- **Karta A:** napis „PRÓBA 1” znika po przełączeniu wyświetlania; raport techniczny podaje, że piksele pozostały identyczne i że napis był w nich zapisany.
- **Karta B:** fikcyjny napis zastąpiono w pikselach eksportowanej kopii, co potwierdza niezależny odczyt. Nie sprawdzono pól opisowych.
- **Karta C:** plik ma deklarację `NO`, ale nie dostarczono wyniku kontroli pikseli ani pól opisowych.

W której karcie potwierdzono usunięcie podanego napisu z danych pikselowych? Czy w którejś potwierdzono pełną anonimizację?

## Odpowiedź i uzasadnienie

Usunięcie danego napisu z pikseli potwierdza tylko B. W A zmiana dotyczy widoku. W C jest deklaracja bez dowodu z kontroli. Żadna karta nie zawiera podstaw do potwierdzenia pełnej anonimizacji. Ćwiczenie dotyczy wyłącznie fikcyjnych plansz; nie wykorzystuje obrazów ani danych pacjentów.

**Źródło:** [DICOM PS3.15, §E.3.1 Clean Pixel Data Option](https://dicom.nema.org/medical/dicom/current/output/chtml/part15/sect_E.3.html#sect_E.3.1).
