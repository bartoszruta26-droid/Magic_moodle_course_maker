# Moduł 107. Zadanie oceniane: blokada orientacji czy problem z rozmiarem widoku?

**Cel:** rozpoznać, kiedy autor blokuje orientację urządzenia, i zaprojektować próbę rozróżniającą blokadę od układu responsywnego.

## Teoria i przykład

Kryterium WCAG 2.2 1.3.4 (AA) wymaga oglądania i obsługi treści bez ograniczania jej przez autora do jednej orientacji, chyba że jest ona niezbędna. Blokada orientacji wybrana przez użytkownika nie jest blokadą autora. Zmiana układu wynikająca z szerokości widoku sama nie jest dowodem naruszenia tego kryterium.

**Przykład rozwiązany:** w telefonie z włączoną blokadą pionową formularz powinien nadal działać. Jego pola mogą ułożyć się w jednej kolumnie zamiast dwóch. Jeżeli autor zamiast formularza pokazuje tylko „Obróć ekran”, blokuje działanie w pionie, niezależnie od tego, kto włączył blokadę w ustawieniach urządzenia.

## Zadanie (8 pkt)

W fikcyjnej platformie kursu są trzy strony:

- **A:** strona oddawania pracy działa w pionie i poziomie; przy małej szerokości przyciski przechodzą do kolejnego wiersza.
- **B:** karta planu powtórek ma czytelną wersję pionową, ale aplikacja celowo ją blokuje komunikatem „Obróć urządzenie”, choć zadanie to tylko zaznaczenie pola i zapis.
- **C:** numer kroku jest ucięty przy szerokości 320 pikseli CSS niezależnie od orientacji; nie pojawia się komunikat o obrocie.

1. Wskaż stronę, która blokuje orientację, i uzasadnij (2 pkt).
2. Wyjaśnij różnicę między A i C. Czy sam błąd C rozstrzyga wynik kryterium 1.3.4? (2 pkt)
3. Zaproponuj poprawkę B i oceń, czy powód „w poziomie wygodniej mieści się karta” uzasadnia wyjątek (2 pkt).
4. Podaj dwie próby odbioru B: jedną na urządzeniu zablokowanym w pionie i drugą w poziomie. Co ma potwierdzić każda? (2 pkt)

[W3C: WCAG 2.2, orientacja](https://www.w3.org/WAI/WCAG22/Understanding/orientation.html).
