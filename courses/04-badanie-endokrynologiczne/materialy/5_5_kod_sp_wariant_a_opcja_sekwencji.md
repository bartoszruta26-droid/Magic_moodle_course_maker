# 5.5. Ten sam kod „SP” może znaczyć co innego w MRI

**Cel:** odczytasz kod razem z tagiem DICOM i rozpoznasz, kiedy skrócony eksport nie pozwala ustalić jego znaczenia.

## Teoria

W klasycznym obiekcie DICOM MR Image **Scanning Sequence (0018,0020)** opisuje rodzaj zebranych danych. **Sequence Variant (0018,0021)** podaje wariant sekwencji, a **Scan Options (0018,0022)** jej opcje. Skrót „SP” w polu wariantu oznacza *spoiled*, natomiast ten sam skrót w polu opcji oznacza *spatial presaturation*, czyli wstępną saturację przestrzenną. Nie tłumaczy się więc skrótu bez sprawdzenia, w jakim polu występuje.

## Rozwiązany przykład

W fikcyjnym nagłówku A pole (0018,0020) ma wartość GR, pole (0018,0021) ma SP, a pole (0018,0022) również ma SP. Zapisujemy oddzielnie: rodzaj sekwencji GR, wariant *spoiled*, opcja wstępnej saturacji przestrzennej. Nie usuwamy drugiego SP jako duplikatu. To dwa atrybuty, choć ich zapis literowy jest identyczny.

## Samodzielna praktyka

W eksporcie B widzisz jedną kolumnę „Sekwencja” i jedną wartość „SP”, bez tagu. W pełnym nagłówku C pole wariantu ma wartość `NONE`, a pole opcji ma wartość `SP`. Czy B potwierdza wstępną saturację przestrzenną? Czy w C `NONE` oznacza, że nie ma żadnych opcji? Zaproponuj, jakie kolumny powinien mieć poprawiony eksport.

## Odpowiedź i uzasadnienie

B nie potwierdza znaczenia: najpierw sprawdzamy źródłowy tag. W C `NONE` mówi o braku wariantu sekwencji, a `SP` nadal oznacza opcję wstępnej saturacji przestrzennej. Rozdzielamy co najmniej trzy kolumny: rodzaj sekwencji, wariant i opcje, z nazwami lub tagami pól. Jeżeli eksport utracił tag, nie zgadujemy wariantu ani opcji.

Źródło: [DICOM PS3.3, C.8.3.1 MR Image Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html). Karty są fikcyjne; nie służą do oceny obrazu ani wyboru protokołu.
