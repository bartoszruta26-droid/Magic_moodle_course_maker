# Moduł 107. Czy suwak 200% oznacza dwukrotnie większy tekst?

**Cel:** sprawdzić, czy zwykły tekst i kontrolki kursu można powiększyć zgodnie z WCAG 2.2, kryterium 1.4.4 (AA).

## Teoria

W zwykłym tekście, także w przyciskach i etykietach, trzeba umożliwić powiększenie do dwukrotnego rozmiaru bez utraty treści ani funkcji, bez dodatkowej technologii wspomagającej. Można użyć udostępnionego mechanizmu przeglądarki lub strony. Jeżeli ten mechanizm ma kroki pośrednie, one też nie powinny powodować utraty treści lub funkcji. Procent ustawiony w przeglądarce to nie zawsze procent faktycznego powiększenia tekstu, bo rozmiar może zmienić się po przełączeniu układu.

## Przykład rozwiązany

Przy 100% tekst przycisku ma rozmiar 18 px. Po ustawieniu 200% strona zmienia rozmiar w CSS na 12 px. W uproszczonym pomiarze efekt to 12 × 2 = 24, czyli 133% początkowego rozmiaru, a nie 200%. Gdy przy innym dostępnym ustawieniu tekst naprawdę osiągnie 36 i funkcja pozostanie dostępna także na krokach pośrednich, ten wynik może potwierdzić możliwość powiększenia do dwukrotnego rozmiaru.

## Zadanie (8 pkt)

W trzech fikcyjnych wersjach formularza poniżej testowano zwykły tekst, nie napisy do filmu ani obrazy tekstu. Każda wersja ma tylko opisany mechanizm, bez alternatywnej wersji strony.

1. **A:** przy 125% końcówka etykiety jest ucięta i niedostępna w żaden inny sposób; przy 200% przechodzi do nowego wiersza i jest kompletna. Czy test 1.4.4 przechodzi? Wskaż konkretny problem i jedną poprawkę.
2. **B:** przy 100% etykieta ma 16 px. Przy 200% i przy maksymalnym ustawieniu 250% układ ustawia ją na 12 px przed skalowaniem. Pomiary wszystkich kroków potwierdzają, że 30 to najwyższy zaobserwowany rozmiar. Oblicz względny rozmiar przy 200% i 250%. Czy osiągnięto cel?
3. **C:** tekst przycisku rzeczywiście osiąga dwukrotny rozmiar, etykiety i funkcje są dostępne przy każdym kroku, ale strona wymaga przewijania w poziomie. Co możesz stwierdzić o teście 1.4.4, a czego nie wnioskujesz o innym kryterium dotyczącym przeformatowania?

Źródło: [W3C, WCAG 2.2: Resize Text, 1.4.4](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html).
