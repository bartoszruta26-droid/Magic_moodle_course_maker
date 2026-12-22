# Zadanie oceniane: dwie tabele mapują ten sam piksel

**Cel:** wybierzesz mapowanie na podstawie zakresu i jednostki, nie na podstawie kolejności tabel. Maksymalnie 8 pkt.

DICOM Real World Value Mapping pozwala zapisać więcej niż jedno mapowanie, także dla nakładających się zakresów. W tablicy LUT indeks od zera to wartość zapisana minus pierwsza wartość mapowana. Jednostkę trzeba odczytać z wybranej pozycji mapowania.

**Rozwiązany przykład:** zakres 30–32 i tabela o wartościach [2; 4; 6] dają dla zapisu 31 drugi element, czyli 4 w jednostce przypisanej do tabeli. Zapis 33 nie ma wyniku w tym mapowaniu.

| Etykieta | Zakres zapisanych liczb | Tabela | Jednostka |
|---|---|---|---|
| A | 100–103 | [1; 2; 3; 4] | cm |
| B | 102–104 | [30; 40; 50] | mm |

To fikcyjne mapowania wielkości długości w papierowym modelu. Nie przedstawiają pomiarów anatomicznych.

1. Oblicz wynik dla zapisu 102 w każdej tabeli; podaj indeks i jednostkę (3 pkt).
2. Które mapowanie pozwala podać wynik dla zapisu 104 w mm? Co powiesz o zapisie 99? (3 pkt)
3. Oceń regułę: „Gdy obie tabele obejmują zapis, zawsze wybieramy pierwszą”. Podaj lepszą regułę i sprawdź zgodność dwóch wyników dla zapisu 103 (2 pkt).

[Źródło: DICOM PS3.3, mapowania Real World Value](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.7.6.16.2.html).
