# Moduł 63. Znamy dzień, ale nie wiemy, czy odczyt mieści się w oknie

**Cel:** Rozpoznasz, kiedy sam dzień wystarcza do ustalenia kwalifikacji odczytu, a kiedy potrzebna jest godzina.

## Teoria

Data bez godziny nie oznacza północy ani południa. Jeśli całe udokumentowane 24 godziny są wewnątrz okna, nie trzeba znać godziny. Jeśli granica okna dzieli ten dzień, status odczytu pozostaje niepewny. W tabeli rozdziel „na pewno w oknie”, „na pewno poza” oraz „nie da się ustalić”. Nie zamieniaj ostatniej kategorii w odpowiedź „nie” ani nie uzupełniaj godziny na podstawie tego, która wersja daje korzystniejszy wynik.

## Rozwiązany przykład

W fikcyjnej ocenie czytelności instrukcji okno otwiera się 8 grudnia o 12:00 i zamyka 10 grudnia o 00:00. Początek wchodzi do okna, koniec jest wyłączony. Wszystkie czasy są w tej samej strefie ćwiczeniowej. Wpis z 9 grudnia bez godziny jest na pewno w oknie. Wpis z 8 grudnia bez godziny może być przed albo po otwarciu, a wpis z 10 grudnia bez godziny jest na pewno poza oknem. Żaden z napisów nie wskazuje dokładnej godziny.

## Ćwiczenie samodzielne

Zespół ocenia fikcyjne materiały informacyjne. Okno jest od **5 marca, 12:00 włącznie** do **7 marca, 00:00 wyłącznie**. Każda z czterech kart pochodzi od innej osoby. Zawsze stosuj tę samą strefę ćwiczeniową.

| Karta | Czas wypełnienia | Odpowiedź |
| --- | --- | --- |
| A | 5 marca, 12:00 | tak |
| B | 6 marca, brak godziny | nie |
| C | 5 marca, brak godziny | tak |
| D | 7 marca, brak godziny | nie |

Wskaż, które karty na pewno wchodzą do okna, która nie wchodzi, a której statusu nie da się ustalić. Podaj udział „tak” wśród potwierdzonych kart oraz udział, jaki uzyskasz, jeśli później wiarygodny zapis potwierdzi, że C mieści się w oknie.

## Odpowiedź i uzasadnienie

A mieści się na włączonym początku, B w całości przypada na dzień wewnątrz okna, D jest poza oknem. C nie można zakwalifikować bez dokładniejszego czasu. Wśród potwierdzonych kart udział wynosi **1/2 = 50%**, z jedną kartą o nieustalonej kwalifikacji. Jeśli C okaże się prawidłowo zakwalifikowana, udział będzie **2/3 ≈ 66,7%**. To dwa jawne wyniki warunkowe, a nie dwie niezależne oceny. Nie szacują niepewności klinicznej ani nie oceniają skuteczności preparatu.

Źródło przykładu rozróżnienia dokładności zapisu: [HL7 FHIR R5, typ dateTime](https://hl7.org/fhir/R5/datatypes.html#dateTime). Reguły okna przyjęto wyłącznie w ćwiczeniu.
