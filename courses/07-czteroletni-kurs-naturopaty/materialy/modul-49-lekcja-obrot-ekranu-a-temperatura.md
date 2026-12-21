# Moduł 49. Obrót ekranu promienistego: ten sam strumień, inna temperatura ekranu

**Cel:** przewidzisz, co zmieni obrót ekranu o różnej emisyjności obu stron między dwiema czarnymi płytami.

## Teoria

Rozpatrzmy duże równoległe płyty widzące się w całości w każdej szczelinie, bez przewodzenia przez szczeliny ani konwekcji. Cienki, nieprzezroczysty ekran ma jedną temperaturę, ale jego dwie strony mają stałe, różne emisyjności. Używamy potencjału promienistego **E = σT⁴**. Szczelina między czarną płytą a daną stroną ekranu ma znormalizowany opór **1/ε**. Ten sam strumień przechodzi przez obie szczeliny, więc **q = (E gorącej płyty − E zimnej płyty)/(1/ε strony gorącej + 1/ε strony zimnej)**, gdzie kolejność dodawania dwóch oporów nie ma znaczenia. Temperatura ekranu zależy jednak od wielkości spadku potencjału po gorącej stronie. Liczby E mają jednostkę W/m², ale nie są temperaturami.

## Rozwiązany przykład

Potencjały płyt to 180 i 60 W/m². Emisyjności stron ekranu to 0,5 i 1, czyli opory 2 i 1. Strumień w obu orientacjach wynosi **(180 − 60)/3 = 40 W/m²**. Jeśli do gorącej płyty jest zwrócona strona o oporze 2, ekran ma E = 180 − 40 × 2 = **100 W/m²**. Po obrocie ma E = 180 − 40 × 1 = **140 W/m²**, a więc jest cieplejszy, mimo niezmienionego strumienia.

## Zadanie

Potencjały płyt wynoszą 210 i 70 W/m². Emisyjności ekranu to 0,25 i 0,5. Policz q w obu orientacjach. Oblicz potencjał ekranu, gdy stronę 0,25 zwrócono do gorącej płyty, i ponownie po obrocie. Która orientacja daje chłodniejszy ekran?

## Odpowiedź i uzasadnienie

Opory to 4 i 2, zatem **q = 140/6 ≈ 23,3 W/m²** niezależnie od orientacji. Strona 0,25 od gorącej płyty daje E ≈ **116,7 W/m²**. Po obrocie E ≈ **163,3 W/m²**. Pierwsza orientacja daje chłodniejszy ekran: większy spadek E następuje między gorącą płytą a ekranem. Model nie opisuje ciała ani rzeczywistych osłon w kontakcie cieplnym.

Źródło modelu: [NPTEL, Radiation Shields](https://archive.nptel.ac.in/content/storage2/courses/103103032/module7/lec32/1.html).
