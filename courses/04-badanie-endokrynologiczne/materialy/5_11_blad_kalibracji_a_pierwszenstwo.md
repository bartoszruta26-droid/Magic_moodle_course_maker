# Moduł 5.11 — Czy granica kalibracji wystarcza do ustalenia kolejności?

**Fikcyjna karta dokumentacji obrazowania.** Dwa rejestry zegarów A i B pokazują po zaokrągleniu **09:00**. Ich surowe odczyty są w całych sekundach, a różnica B−A przed korektą mieści się w przedziale od −59 do +59 s. B wyprzedza zegar odniesienia A. Protokół podaje przedział oszacowanego przesunięcia B oraz osobną gwarancję, o ile rzeczywiste przesunięcie może odbiegać od oszacowania.

| Przedział oszacowania i maksymalne odchylenie | Rzeczywiste przesunięcie możliwe w zadaniu | Największa różnica B−A po korekcie | Wniosek |
|---|---|---:|---|
| 60–62 s, przedział jest już gwarantowany | 60–62 s | −1 s | B na pewno wcześniej. |
| 60–62 s, dodatkowo maks. 1 s w każdą stronę | 59–63 s | 0 s | B nie później; możliwa ta sama sekunda. |
| 60–62 s, dodatkowo maks. 2 s w każdą stronę | 58–64 s | +1 s | Nie można ustalić kolejności. |
| 61–62 s, dodatkowo maks. 1 s w każdą stronę | 60–63 s | −1 s | B na pewno wcześniej. |

**Pytanie.** Czy trzeba znać też górną granicę przesunięcia, żeby dowieść, że B było wcześniej?

**Klucz:** nie w tym zadaniu. Największa możliwa skorygowana różnica to +59 s minus gwarantowana dolna granica przesunięcia. Do dowodu ścisłego pierwszeństwa potrzeba wyniku ujemnego. Nie odejmujemy tej samej niepewności drugi raz, jeśli gwarantowany przedział już ją uwzględnia. Wniosek dotyczy znaczników w dzienniku, nie momentu przeczytania opisu ani interpretacji klinicznej.

Zobacz też: [Niepewne przesunięcie zegara a pewność kolejności](5_11_przedzial_przesuniecia_a_kolejnosc.md).
