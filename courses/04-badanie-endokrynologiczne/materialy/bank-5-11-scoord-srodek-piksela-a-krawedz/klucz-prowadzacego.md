# Klucz 5.11. Granice współrzędnych SCOORD

| Punkty | Odpowiedź i uzasadnienie |
|---|---|
| 1 + 1 | Środek pierwszego piksela **(0,5; 0,5)** (1). Środek ostatniego **(6,5; 3,5)** (1), o pół jednostki od prawej i dolnej granicy. |
| 1 + 1 | **(7; 4)** jest dozwolonym narożnikiem granicznym (1). **(7,01; 4)** jest poza zakresem kolumn, nawet jeśli tylko nieznacznie (1). |
| 1 + 1 | **(3,9; 6,9)** przekracza zakres wierszy (1). Nie wolno zamienić osi na podstawie tego, że po zamianie liczby mieszczą się w zakresie; `Graphic Data` ma określoną kolejność kolumna, wiersz (1). |
| 1 + 1 | Przycięcie zmienia położenie adnotacji, więc nie odtwarza informacji źródłowej (1). Uznaj sprawdzenie np. referencji klatki, wymiarów obrazu źródłowego albo konwencji współrzędnych eksportera przed korektą (1). |

**Razem: 8 pkt.** Informacja zwrotna: „Narysuj granice na współrzędnych całkowitych; środki wypadają o pół jednostki dalej od górnej lub lewej granicy. Następnie sprawdź każdą oś osobno”.

[Źródło: DICOM PS3.3, C.18.6](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.6.html).
