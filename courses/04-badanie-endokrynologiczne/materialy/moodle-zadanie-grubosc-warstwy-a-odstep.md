# Zadanie oceniane: grubość warstwy to nie odstęp między środkami warstw

**Moduł 5.4:** [Tomografia komputerowa](../5_4_tomografia_komputerowa_tk_w_endokrynologii.md). **Cel:** odróżnić grubość nominalną od odstępu między środkami przekrojów i zastosować oba parametry w papierowym modelu. Czas: 10 minut. Maksymalnie: 8 pkt.

## Teoria

Standard DICOM rozróżnia nominalną grubość warstwy i odstęp między środkami sąsiednich warstw. W uproszczonym modelu rysujemy każdą warstwę jako odcinek o zadanej grubości, symetryczny wokół swojego środka. Jeżeli odstęp jest większy od grubości, między odcinkami zostaje przerwa; jeżeli jest mniejszy, odcinki zachodzą na siebie. Ten rysunek nie opisuje rzeczywistej odpowiedzi aparatu ani nie pozwala rozpoznać zmiany.

## Rozwiązany przykład

Środki dwóch odcinków są przy 0 i 6 mm, a grubość obu wynosi 4 mm. Pierwszy odcinek biegnie od −2 do 2 mm, drugi od 4 do 8 mm. Odstęp środków to 6 mm, a przerwa w modelu ma 2 mm, od 2 do 4 mm.

## Zadanie

W obu seriach środki są przy 0 i 5 mm. Seria A ma warstwy grubości 3 mm, seria B grubości 7 mm.

1. Podaj odstęp środków dla obu serii.
2. Wyznacz krawędzie warstw w A i oblicz przerwę między nimi.
3. Wyznacz krawędzie warstw w B i oblicz długość nakładania.
4. W innej karcie zapisano tylko „grubość 3 mm”. Powiedz, czy wystarczy to, aby rozstrzygnąć, czy w modelu jest przerwa. Wskaż brakującą informację.

## Klucz i ocena

| Punkt | Odpowiedź i uzasadnienie | Punkty |
| --- | --- | ---: |
| 1 | W A i B odstęp wynosi 5 − 0 = 5 mm (po 1 pkt za każdą serię). | 2 |
| 2 | A: od −1,5 do 1,5 mm oraz od 3,5 do 6,5 mm (1 pkt); przerwa 3,5 − 1,5 = 2 mm (1 pkt). | 2 |
| 3 | B: od −3,5 do 3,5 mm oraz od 1,5 do 8,5 mm (1 pkt); nakładanie 3,5 − 1,5 = 2 mm (1 pkt). | 2 |
| 4 | Sama grubość nie wystarcza (1 pkt); potrzeba odstępu środków albo położeń pozwalających go wyznaczyć (1 pkt). | 2 |

**Źródło:** [DICOM PS3.3, C.7.6.2: Image Plane Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.7.6.2.html). Liczby są fikcyjne. Karta jest szkicem do Moodle, nie materiałem zaimportowanym do kursu.
