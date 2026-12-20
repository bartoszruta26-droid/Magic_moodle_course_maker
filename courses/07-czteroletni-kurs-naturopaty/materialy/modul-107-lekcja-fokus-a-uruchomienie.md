# Moduł 107. Fokus to jeszcze nie uruchomienie

**Cel:** sprawdzić klawiaturą, czy strona zmienia kontekst już przy przejściu na element, czy dopiero po jego świadomym uruchomieniu.

## Teoria

Fokus oznacza, że dany element jest gotowy przyjąć kolejne działanie, np. naciśnięcie Enter. Samo przejście klawiszem Tab nie jest poleceniem otwarcia strony. WCAG 2.2, kryterium 3.2.1 (poziom A), zabrania inicjowania zmiany kontekstu przez samo otrzymanie fokusu. Przykładami takiej zmiany są otwarcie nowej karty, automatyczne wysłanie formularza i samoczynne przeniesienie fokusu na inny element. Zmiana obrysu przycisku jedynie pokazuje położenie fokusu.

Nie myl tego z kryterium 3.2.2. Ono dotyczy automatycznej zmiany kontekstu po zmianie ustawienia, np. po zaznaczeniu innej wartości na liście. W tym drugim przypadku uprzedzenie przed użyciem kontrolki może spełnić warunek. Przy zmianie kontekstu po samym fokusie uprzedzenie nie jest wyjątkiem od 3.2.1.

## Rozwiązany przykład

W fikcyjnym projekcie kursu Tab przenosi fokus na łącze „Instrukcja karty pracy” i natychmiast otwiera nową kartę. Nad łączem widnieje zdanie „Przejście na łącze otworzy nową kartę”. To nadal narusza 3.2.1: uczestnik jedynie dotarł do łącza, a jeszcze go nie uruchomił. Poprawka: Tab pokazuje fokus, a Enter na łączu otwiera instrukcję.

## Zadanie

1. W wariancie A Tab przechodzi na „Pobierz kartę”, pokazuje obrys i pozostawia uczestnika na stronie. Dopiero Enter uruchamia pobranie.
2. W wariancie B Tab przechodzi na „Pobierz kartę”, po czym skrypt natychmiast przenosi fokus na stopkę. Adres strony się nie zmienia.
3. W wariancie C Tab niczego nie otwiera. Po zmianie wartości na liście „Wersja instrukcji” strona przechodzi do nowej instrukcji. O tym działaniu napisano przed listą, zanim uczestnik jej używa.

Dla każdego wariantu wskaż, co uruchamia zdarzenie, i określ, czy opis ujawnia problem z 3.2.1. Dla C wskaż dodatkowo właściwe kryterium dotyczące zmiany ustawienia.

## Odpowiedź i uzasadnienie

- **A:** działanie uruchamia Enter, nie fokus. Opis nie wskazuje naruszenia 3.2.1.
- **B:** sam fokus uruchamia przeniesienie do stopki, więc występuje naruszenie 3.2.1. Do zmiany kontekstu nie jest potrzebna zmiana adresu. Element powinien zachować fokus po dotarciu Tabem, o ile uczestnik sam nie przejdzie dalej.
- **C:** działanie uruchamia zmiana wartości, nie samo przejście Tabem. Opis nie wskazuje naruszenia 3.2.1; stosuje się 3.2.2, a opisane uprzedzenie spełnia jego warunek. Nie jest to ocena zgodności całej strony.

W swoim projekcie końcowym zanotuj oddzielnie: „po Tab” i „po uruchomieniu”. Sprawdź oba kroki od tego samego punktu na stronie testowej, bez prawdziwych danych.

Źródła: W3C, [WCAG 2.2: 3.2.1 On Focus](https://www.w3.org/WAI/WCAG22/Understanding/on-focus.html) i [3.2.2 On Input](https://www.w3.org/WAI/WCAG22/Understanding/on-input.html).
