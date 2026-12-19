# 5.6. Bieżące kodowanie obrazu a wcześniejsza kompresja stratna

[Wróć do programu](../course.md) · Czas: około 15 minut  
Powiązana lekcja: [Rekonstrukcja a niezależne pozyskanie](5_6_lekcja_rekonstrukcja_a_niezalezna_akwizycja.md).

## Cel

Po lekcji odróżnisz informację o tym, jak jest zapisany obecny plik, od informacji o tym, czy obraz kiedykolwiek przeszedł kompresję stratną.

## Teoria

Kodowanie bieżącego pliku opisuje jego **Transfer Syntax**. Atrybut DICOM **Lossy Image Compression** (0028,2110) mówi natomiast o historii obrazu: **00** oznacza, że nie przeszedł kompresji stratnej, a **01**, że przeszedł ją na jakimś etapie. Zgodnie ze standardem ustawionego **01** nie wolno później zerować. Zapisanie ponownie w postaci bez kompresji nie odtwarza informacji utraconej wcześniej. Pole jest opcjonalne w omawianym module, a jego pominięcie nie pozwala potraktować karty jako potwierdzenia wartości 00.

Odczyt obu informacji nie zastępuje niezależnej kontroli jakości obrazu ani nie daje wniosku o przydatności do konkretnej oceny.

## Przykład rozwiązany

Fikcyjna karta „Kopia B” opisuje zapis bez kompresji oraz **Lossy Image Compression = 01**. Nie ma sprzeczności: bieżący plik jest bez kompresji, ale obraz miał etap stratny. Jeżeli w papierowym modelu przed zapisem zniknęła jedna drobna kreska, ponowne zapisanie dokładnej kopii pozostałych kresek jej nie przywróci.

## Praktyka samodzielna

| Karta | Bieżący zapis | Lossy Image Compression |
|---|---|---|
| A | Bez kompresji | 00 |
| B | Bez kompresji | 01 |
| C | Bez kompresji | brak pola |

1. Które karty mają ten sam typ bieżącego zapisu? Która potwierdza w metadanych wcześniejszy etap stratny?
2. W C brakuje atrybutu. Czy sam typ zapisu pozwala zastąpić brak przez 00?
3. Po konwersji B do innego kodowania bezstratnego technik chce wpisać 00. Ułóż jednozdaniową poprawkę do notatki.

## Odpowiedzi z uzasadnieniem

1. **A, B i C** mają ten sam opis bieżącego zapisu. **B** ma odnotowaną wcześniejszą kompresję stratną.
2. **Nie.** Bieżący zapis nie opisuje pełnej historii; dla C brak informacji w tym polu.
3. **„Po konwersji zapis jest bezstratny, ale historię kompresji stratnej nadal oznaczamy 01.”** Bieżący bezstratny zapis sam nie cofa wcześniejszej utraty informacji.

Źródło: [DICOM PS3.3, C.7.6.1 i C.7.6.1.1.5, Lossy Image Compression](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.html). Fikcyjne karty bez obrazów medycznych; ćwiczenie nie dotyczy podejmowania decyzji klinicznych.
