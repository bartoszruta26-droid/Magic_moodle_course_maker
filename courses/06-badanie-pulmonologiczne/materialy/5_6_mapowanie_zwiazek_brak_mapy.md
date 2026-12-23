# 5.6. Porównanie opisów TK: związek pojęć nie oznacza równoważności

**Cel:** po lekcji uczestnik potrafi oddzielić rekordy, które można porównać w jednej kategorii, od rekordów wymagających wyjaśnienia słownika.

## Teoria

Przy zestawianiu opisów technicznych TK z dwóch programów można spotkać różne nazwy używane do oznaczania trybu obrazu. Słownik przeliczeń (mapa pojęć) określa, co wolno wnioskować o relacji między kodami. Sama obecność wiersza w mapie nie wystarcza do uznania dwóch kategorii za identyczne.

FHIR R5 rozróżnia między innymi `equivalent` (znaczenia równoważne), `related-to` (istnieje związek, ale jego dokładny charakter nie został ustalony) i `not-related-to` (jawna deklaracja braku związku z konkretnym pojęciem docelowym). Pole `noMap: true` wskazuje brak mapowania dla pojęcia źródłowego w danej mapie; nie jest tym samym co brak wiersza w dostarczonym wyciągu. W tym ćwiczeniu nie ma reguły zastępczej dla brakujących wpisów.

## Rozwiązany przykład

Dwa fikcyjne słowniki demonstracyjne; porównujemy wyłącznie liczbę kart technicznych w docelowej kategorii U. To nie są rzeczywiste kody DICOM ani rozpoznania.

| Kod źródłowy | Liczba kart | Informacja w zatwierdzonej mapie |
|---|---:|---|
| A | 6 | A → U: equivalent |
| B | 3 | B → U: related-to |
| C | 2 | C → U: not-related-to |
| D | 4 | D: noMap: true |
| E | 5 | brak wpisu w otrzymanym wyciągu |

Razem 20 kart, z czego 6 (30%) ma potwierdzoną równoważność z U. B nie należy automatycznie doliczyć. C wyraźnie nie odpowiada U; nie wynika z tego brak związku z każdym innym kodem. D nie ma mapowania w tej mapie. W E trzeba sprawdzić pełną wersję mapy zamiast wpisywać ujemną odpowiedź. Pokrycie równoważnością to 6/20, nie 6/6.

## Zadanie praktyczne

Przygotuj krótki raport dla osoby porównującej dwie serie zbiorczych kart technicznych, bez interpretacji zdrowia pacjenta:

| Kod źródłowy | Liczba kart | Informacja |
|---|---:|---|
| P | 8 | P → V: equivalent |
| Q | 4 | Q → V: related-to |
| R | 3 | R → V: not-related-to |
| S | 1 | S: noMap: true |
| T | 4 | nie dostarczono wiersza |

1. Oblicz odsetek kart z potwierdzoną równoważnością.
2. Przydziel pozostałe karty do czterech odrębnych grup, nie zamieniając braku danych na wynik ujemny.
3. Napisz dwa zdania: co można wiarygodnie zestawić dziś, a jakie informacje należy sprawdzić przed rozszerzeniem zestawienia?

## Odpowiedź i uzasadnienie

1. 8/20 = 40%. Tylko P jest potwierdzone jako równoważne V.
2. Q: 4, związek o nieokreślonym charakterze; R: 3, jawnie brak związku z V; S: 1, jawny brak mapowania w tej mapie; T: 4, brakuje dowodu. Kontrola: 8 + 4 + 3 + 1 + 4 = 20.
3. „Można zestawić osiem kart jako równoważne kategorii V; nie rozstrzyga to porównywalności samych obrazów. Dla Q trzeba ustalić dokładne znaczenie relacji, a dla T uzyskać pełną wersję mapy; S wymaga odrębnej decyzji terminologicznej.”

Nie używaj tych wyników jako kryterium klinicznego lub decyzji o wykonaniu badania. Wszystkie liczby, kody i mapowania są fikcyjne.

## Źródła

- [HL7 FHIR R5: ConceptMapRelationship, wersja 5.0.0](https://hl7.org/fhir/R5/codesystem-concept-map-relationship.html) – definicje relacji.
- [HL7 FHIR R5: ConceptMap](https://hl7.org/fhir/R5/conceptmap.html) – element noMap, reguła dla noMap=true i mapowania zastępcze.
