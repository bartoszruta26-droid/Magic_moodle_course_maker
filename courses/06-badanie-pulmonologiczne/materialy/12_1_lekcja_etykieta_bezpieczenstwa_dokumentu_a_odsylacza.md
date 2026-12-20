# 12.1. Etykieta bezpieczeństwa dokumentu a etykieta odsyłacza

## Cel
Po lekcji potrafisz przypisać oznaczenie poufności do właściwego obiektu: rekordu odsyłacza albo dokumentu, na który rekord wskazuje.

## Teoria
FHIR R5 rozdziela dwa miejsca zapisu. `DocumentReference.meta.security` zawiera etykiety dotyczące danych w rekordzie `DocumentReference`, czyli samego odsyłacza i jego metadanych. `DocumentReference.securityLabel` zawiera etykiety dokumentu, na który odsyłacz wskazuje. To nie są zamienne pola. Mogą mieć różne wartości, bo metadane odsyłacza i zawartość dokumentu nie muszą ujawniać tych samych informacji. Etykieta jest informacją dla obowiązujących reguł dostępu; sama nie jest zgodą na udostępnienie. Brak etykiety nie oznacza, że zawartość jest publiczna.

## Rozwiązany przykład
Fikcyjny odsyłacz ma neutralny tytuł „Karta ćwiczebna”, natomiast wskazywany załącznik jest oznaczony jako przeznaczony tylko dla prowadzących. W scenariuszu przyjęto inne oznaczenie dla rekordu odsyłacza. Oznaczenie rekordu należy do `meta.security`, a oznaczenie pliku do `securityLabel`. Nie przenosimy automatycznie etykiety odsyłacza na plik i nie wyciągamy z niej wniosku, kto może plik otworzyć.

## Ćwiczenie samodzielne
W drugim fikcyjnym przykładzie treść dokumentu jest ogólną instrukcją, ale sam rekord odsyłacza zawiera metadane ograniczone do zespołu szkoleniowego. Kolega proponuje zapisać ograniczenie tylko w `securityLabel`, ponieważ rekord zawiera adres dokumentu. Czy to właściwe miejsce? Co można stwierdzić o prawie dostępu do pliku, jeśli w wyciągu z metadanych nie ma `securityLabel`?

## Odpowiedź i uzasadnienie
Ograniczenie dotyczące **rekordu** zapisuje się w `DocumentReference.meta.security`. `DocumentReference.securityLabel` dotyczy **dokumentu**, więc nie zastępuje oznaczenia rekordu. Brak etykiety dokumentu w wyciągu nie dowodzi, że plik jest publiczny ani że wolno go udostępnić. Decyzję opiera się na zweryfikowanej polityce systemu, a nie na przypuszczeniu ze skróconego widoku.

Źródła: [HL7 FHIR R5, DocumentReference.securityLabel](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.securityLabel), [Resource: Meta.security](https://hl7.org/fhir/R5/resource-definitions.html#Meta.security). Przykłady nie zawierają danych osób i nie ustalają polityki dostępu dla rzeczywistej placówki.
