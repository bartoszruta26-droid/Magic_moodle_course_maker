# Moduł 107. Długość wiersza a ustawienia czytelnika

## Cel
Po lekcji potrafisz sprawdzić, czy czytelnik może skrócić wiersze akapitu i wyłączyć pełne justowanie, oraz odróżnić tę próbę od pełnej oceny dostępności.

## Teoria
Długi wiersz może utrudniać odnalezienie początku następnego. Przy justowaniu do obu marginesów odstępy między wyrazami mogą być nierówne. Kryterium WCAG 2.2 **1.4.8 (AAA)** dotyczy bloków tekstu. Wymaga dostępnego mechanizmu uzyskania określonych ustawień; nie nakazuje, by taki wygląd był domyślny. Mechanizm może zapewniać także używana przeglądarka, jeśli rzeczywiście umożliwia osiągnięcie oczekiwanego wyglądu. Dla tej karty sprawdzamy tylko dwa warunki: wiersz do 80 znaków lub glifów (do 40 w przypadku pisma chińskiego, japońskiego lub koreańskiego) i brak pełnego justowania. Pełne kryterium obejmuje także dobór kolorów, odstępy oraz powiększenie bez przewijania w poziomie przy czytaniu wiersza w pełnoekranowym oknie.

## Rozwiązany przykład
W fikcyjnej lekcji o czytaniu etykiet najdłuższy wiersz polskiego akapitu ma domyślnie 96 znaków, a tekst jest wyrównany do obu marginesów. Przełącznik „Wąska kolumna” zmniejsza największą długość do 74 znaków. Niezależne ustawienie wyrównuje tekst do lewej; po włączeniu obu ustawień maksimum nadal wynosi 74. W tym sprawdzeniu da się uzyskać oba oczekiwane efekty. Nie jest to jeszcze potwierdzenie całego kryterium ani poziomu AAA.

## Ćwiczenie samodzielne
Sprawdzasz dwie wersje kolejnego polskiego materiału. Wersja A pozwala wyłączyć pełne justowanie, ale nawet przy najwęższym ustawieniu po zmianie wyrównania najdłuższy wiersz ma 83 znaki. Wersja B ma domyślnie 102 znaki w najdłuższym wierszu, ale oferuje tryb, w którym najdłuższy wiersz ma 79 znaków, a tekst nie jest justowany do obu marginesów. Która wersja daje w tym teście oba oczekiwane efekty? Zapisz krótki wniosek do protokołu, nie oceniając całego kursu.

## Odpowiedź i uzasadnienie
Wersja **B**: tryb czytania pozwala jednocześnie uzyskać 79 znaków i wyłączyć pełne justowanie. W wersji **A** wyrównanie da się zmienić, lecz 83 znaki przekraczają próg dla polskiego akapitu. Właściwy zapis: „W badanym akapicie wersji B potwierdzono możliwość skrócenia wierszy i wyłączenia pełnego justowania. Innych warunków kryterium 1.4.8 nie sprawdzano”.

Źródło: [W3C, WCAG 2.2, objaśnienie kryterium 1.4.8 Visual Presentation](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html).
