# 107. Zadanie: klawiatura a ruch zależny od toru

**Cel:** rozpoznać, czy brak obsługi klawiaturą wynika z istoty działania, czy tylko z użytej techniki wejścia.

## Teoria

WCAG 2.2, kryterium 2.1.1 Klawiatura (A), wymaga dostępu do funkcji przez interfejs klawiaturowy bez konieczności wciskania pojedynczych klawiszy w określonym tempie. Wyjątek dotyczy funkcji, której wynik rzeczywiście zależy od całego toru ruchu. Nie wystarczy, że autor wybrał sterowanie przez przeciąganie albo pisanie rysikiem.

## Rozwiązany przykład

W kursie uczestnik wpisuje nazwę pliku odręcznie, a aplikacja zachowuje tylko rozpoznany tekst. Funkcja polega na wpisaniu tekstu, więc potrzebuje obsługi klawiaturą, choć rysik może zostać. Natomiast gdy zadanie polega na narysowaniu dowolnej krzywej, a środek toru jest częścią wyniku, wyjątek może dotyczyć samego rysowania. Nie rozciąga się na przycisk zatwierdzający.

## Zadanie samodzielne

W fikcyjnym Module 107 są cztery elementy:

- A: przeniesienie kafelka do pola „Do poprawy”; położenia po drodze nie są zapisywane.
- B: ćwiczenie odwzorowania krzywej; punkty pośrednie toru są oceniane.
- C: przycisk „Wyczyść” obok ćwiczenia B; działa tylko po kliknięciu.
- D: zmiana wyboru z klawiatury, ale tylko po dwóch naciśnięciach w ciągu 150 ms. Nie ma innej drogi klawiaturowej.

Dla każdego elementu zdecyduj, czy wyjątek dotyczy funkcji lub czy występuje opisany problem z 2.1.1. Uzasadnij i zaproponuj poprawkę tam, gdzie jest potrzebna. Oceniaj tylko podane zachowanie, nie zgodność całego modułu.

Źródło: [W3C, Understanding SC 2.1.1: Keyboard](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html).
