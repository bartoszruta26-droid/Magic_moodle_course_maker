# 5.6. Dwa indeksy nie zawsze oznaczają dwa fizyczne detektory

**Cel:** policz osobno wpisy detektora i identyfikatory fizycznych detektorów w fikcyjnym wyciągu CT.

## Teoria

W DICOM wieloenergetycznym CT `X-Ray Detector Index (0018,9370)` numeruje wpisy w sekwencji detektorów. Wpis może opisywać jedno z wyjść tego samego detektora fizycznego związane z innym zakresem energii. `X-Ray Detector ID (0018,9371)` identyfikuje fizyczny detektor, a opcjonalna `X-Ray Detector Label (0018,9373)` jest etykietą wpisu. Etykieta nie zastępuje ID. Przy odczycie toru szukamy wskazanego indeksu wpisu, nie dowolnego wiersza o podobnej nazwie.

## Rozwiązany przykład

Fikcyjny wyciąg pokazuje wpis 1 z ID „DET-A” i etykietą „Niski” oraz wpis 2 z ID „DET-A” i etykietą „Wysoki”. Są dwa wpisy, ale identyfikują jedno fizyczne urządzenie. Gdy odsyłacz wskazuje 2, opis odczytujemy z wpisu 2; wspólne ID nie pozwala zastąpić go wpisem 1.

## Samodzielna praktyka

| Indeks wpisu | ID fizycznego detektora | Etykieta |
|---:|---|---|
| 1 | DET-B | Niski |
| 2 | DET-B | Nie podano |
| 3 | DET-C | Niski |

1. Ile widać wpisów, a ile różnych fizycznych identyfikatorów w tym wyciągu?
2. Które wpisy opisują ten sam fizyczny detektor? Czy etykieta „Niski” wystarcza do ustalenia jego ID?
3. Co można odczytać z odsyłacza do indeksu 2, skoro nie ma etykiety? Czy na tej podstawie znamy całkowitą liczbę urządzeń w skanerze?

### Odpowiedź i uzasadnienie

Są trzy wpisy oraz dwa ID: DET-B i DET-C. Wpisy 1 i 2 mają to samo ID, natomiast etykieta „Niski” występuje przy dwóch różnych ID. Odsyłacz do indeksu 2 rozwiązuje się do wpisu z ID DET-B, ale nie ma tekstowej etykiety. Brak etykiety nie jest brakiem detektora. Wyciąg opisuje to, co zapisano w rozpatrywanej akwizycji, a nie pełny spis sprzętu w skanerze. Nie wnioskujemy o wyniku klinicznym.

Źródło: [DICOM PS3.3, C.8.2.2.2 i C.8.2.2.2.1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.2.2.html). Wyłącznie syntetyczne metadane; bez obrazów i ustawiania urządzenia.
