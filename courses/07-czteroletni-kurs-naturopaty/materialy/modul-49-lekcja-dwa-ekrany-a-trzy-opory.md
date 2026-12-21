# Moduł 49. Dwa ekrany: sumowanie oporów trzech szczelin

**Cel:** obliczysz strumień w modelu z dwoma ekranami i sprawdzisz, dlaczego drugi ekran nie musi znów dzielić strumienia przez dwa.

## Teoria

Dwie czarne płyty o stałych temperaturach są duże i równoległe. W każdej szczelinie powierzchnie widzą się w całości; wykluczamy przewodzenie przez szczelinę i konwekcję. Nieprzezroczyste, cienkie ekrany są szare, rozpraszają promieniowanie i mają emisyjność ε po obu stronach. Dla pary powierzchni opór znormalizowany wynosi **1/ε₁ + 1/ε₂ − 1**. Przy stałym przepływie przez wszystkie szczeliny dodajemy te opory. Różnicę potencjału promienistego **ΔE = σ(T gorąca⁴ − T zimna⁴)** dzielimy przez ich sumę. Nie mnożymy współczynników redukcji obliczonych oddzielnie dla całego układu.

## Rozwiązany przykład

Jeżeli ΔE = 84 W/m² i ε = 0,5, jeden ekran daje dwie szczeliny o oporze 2 każda, więc q = **21 W/m²**. Dwa ekrany dają opory **2, 3 i 2**; środkowa szczelina ma dwie szare strony. Otrzymujemy 84/7 = **12 W/m²**, a nie 21/2.

## Zadanie

W fikcyjnym modelu ΔE = 151 W/m², a emisyjność obu ekranów wynosi 0,4. Oblicz strumień z jednym ekranem i z dwoma. Wskaż opór szczeliny między ekranami. Podaj wyniki z dokładnością do 0,1 W/m².

## Odpowiedź i uzasadnienie

Jeden ekran: opory 2,5 + 2,5 = 5, więc **30,2 W/m²**. Dwa ekrany: środkowy opór to 2,5 + 2,5 − 1 = **4**. Suma trzech to 2,5 + 4 + 2,5 = 9, więc **16,8 W/m²**. Wynik dotyczy idealizowanych płyt, nie bezpośrednio rzeczywistych osłon ani ciała.

Źródło metody: [NPTEL, Radiation Shields](https://archive.nptel.ac.in/content/storage2/courses/103103032/module7/lec32/1.html).
