# 5.5. Cewka nadawcza MR: pusty element a brak elementu

**Cel:** rozróżnij wymagane niepuste pole, wymagane pole dopuszczające pustą wartość oraz pole opcjonalne w opisie nadawania Enhanced MR.

## Teoria

Cewka nadawcza służy do wzbudzania sygnału, a odbiorcza go rejestruje. W Enhanced MR rolę nadawczą opisuje osobna sekwencja `MR Transmit Coil Sequence (0018,9049)`. Jeżeli makro jest użyte, sekwencja zawiera dokładnie jeden element. W pierwszej wartości `Frame Type` ramki oznaczonej `ORIGINAL`:

- `Transmit Coil Name (0018,1251)` i `Transmit Coil Type (0018,9051)` mają typ 1C: muszą być obecne z prawidłową, niepustą wartością.
- `Transmit Coil Manufacturer Name (0018,9050)` ma typ 2C: pole musi być obecne, ale gdy producent jest nieznany, pole może nie zawierać wartości.

Makro pozwala podać te trzy pola również dla ramki innej niż `ORIGINAL`. Nie przenosimy nimi automatycznie informacji z cewki odbiorczej.

## Rozwiązany przykład

W fikcyjnej ramce `ORIGINAL` w jednym elemencie sekwencji zapisano nazwę `TX-CW12`, typ `BODY` i pole producenta o zerowej długości. W zakresie tych trzech atrybutów zapis może być poprawny, jeśli producent jest nieznany. Pusta wartość producenta nie oznacza braku cewki ani nie upoważnia do dopisania producenta aparatu.

## Zadanie samodzielne

Przyjmij, że każda sekwencja zawiera jeden element. Oceń zgodność wyłącznie trzech pól:

| Ramka | Nazwa | Typ | Producent |
| --- | --- | --- | --- |
| A: ORIGINAL | `TX-7` | `VOLUME` | Element nieobecny |
| B: ORIGINAL | Element obecny, wartość pusta | `SURFACE` | `Producent-F` |
| C: DERIVED | Element nieobecny | Element nieobecny | Element nieobecny |

## Odpowiedź i uzasadnienie

- **A:** nie spełnia warunku typu 2C. Element producenta powinien istnieć, nawet jeżeli wartość jest nieznana.
- **B:** nie spełnia warunku typu 1C. Sama obecność elementu nazwy nie wystarcza bez wartości.
- **C:** sam brak tych trzech pól nie narusza reguły dotyczącej `ORIGINAL`. Nie dowodzi też, że podczas akwizycji nie było nadawania.

## Źródła i granice

[DICOM PS3.3, MR Transmit Coil Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.8.13.5.8.html), [PS3.5, typ 1C](https://dicom.nema.org/medical/dicom/current/output/chtml/part05/sect_7.4.2.html) i [PS3.5, typ 2C](https://dicom.nema.org/medical/dicom/current/output/chtml/part05/sect_7.4.4.html). Wyłącznie fikcyjne metadane; ćwiczenie nie potwierdza pełnej zgodności pliku DICOM ani jakości obrazu.
