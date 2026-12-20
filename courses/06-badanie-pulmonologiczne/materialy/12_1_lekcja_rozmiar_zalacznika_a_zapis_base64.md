# 12.1. Rozmiar załącznika a długość zapisu base64

## Cel
Po lekcji potrafisz odczytać rozmiar załącznika zapisany w FHIR R5 i wyjaśnić, czego nie dowodzi zgodność rozmiarów.

## Teoria
Pole `Attachment.size` opisuje liczbę bajtów właściwej zawartości, przed zakodowaniem do base64. Pole `Attachment.data` przechowuje tę zawartość w postaci base64. Nie wpisuj do pola `size` liczby znaków zakodowanego ciągu ani rozmiaru całego rekordu JSON. Jeżeli podano `data`, musi być również podany `contentType`. Pole `url` wskazuje miejsce pobrania. Jeśli podano jednocześnie `data` i `url`, oba mają udostępniać tę samą zawartość, nie tylko tę samą liczbę bajtów. Brak `size` oznacza brak zadeklarowanego rozmiaru, a nie pusty plik.

## Przykład rozwiązany
Fikcyjna karta ćwiczeniowa ma treść `ABC` w ASCII: trzy bajty. Zakodowany ciąg to `QUJD`, cztery znaki. Jeżeli karta zawiera `data: "QUJD"`, to `size` wynosi 3, a nie 4. Jeśli wskazany URL zwraca `ABD`, rozmiar nadal wynosi 3 bajty, ale ostatni bajt się różni. Zgodność rozmiarów nie wystarcza do uznania obu reprezentacji za ten sam plik.

## Ćwiczenie samodzielne
Druga karta ma zapis `data: "QUI="` oraz `contentType: "text/plain"`. Po zdekodowaniu otrzymujesz `AB`. Karta wskazuje też URL, który zwraca `AC`. Oba napisy są w ASCII. Jaka jest poprawna wartość `size` dla danych osadzonych? Czy podanie URL jest w tym przykładzie zgodne z regułą tej samej zawartości? Co można ustalić o rozmiarze z samego rekordu, jeśli usunięto z niego i `data`, i `size`?

## Odpowiedź i uzasadnienie
Wartość `size` to **2 bajty**, nie cztery znaki ciągu base64. URL nie udostępnia tych samych danych: drugi bajt zmienia się z B na C. W ostatnim wariancie rozmiar nie jest zadeklarowany w rekordzie; nie można z niego samego wywnioskować, że plik ma 0 bajtów.

Źródło: [HL7 FHIR R5, definicje pól Attachment](https://hl7.org/fhir/R5/datatypes-definitions.html#Attachment). Dane są fikcyjne; karta dotyczy zapisu dokumentacji, nie interpretacji klinicznej.
