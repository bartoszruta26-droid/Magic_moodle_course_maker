# Klucz prowadzącego: status, błąd i pilne ostrzeżenie (8 pkt)

1. A: „Zapisano szkic”, np. w aktualizowanym `role="status"`, bez przenoszenia fokusu. Nie przerywaj odczytu zwykłym komunikatem tła.
2. B: „Nie oddano pracy. Wpisz tytuł”. Wskazówka jest widoczna przy tytule i programowo powiązana z nim, np. przez identyfikator w `aria-describedby`. Sam kolor nie mówi, które działanie naprawia problem, i nie przekazuje tekstu technologiom asystującym.
3. C: „Za minutę edycja wygaśnie. Zapisz lub skopiuj tekst teraz”. Krótki komunikat wymagający szybkiej reakcji może być ogłoszony przez `role="alert"`, bez automatycznego przenoszenia na niego fokusu. Alert nie zastępuje dostępu do akcji zapisania ani ewentualnych wymagań dotyczących limitu czasu.
4. Przykład klawiatury: zapis roboczy nie odbiera fokusu z używanego pola, a po nieudanym oddaniu można dotrzeć do tytułu i go poprawić. Przykład odsłuchu: spokojny status nie przerywa czytania, a pilne ostrzeżenie jest wypowiedziane zrozumiale i nie jest bez potrzeby powtarzane przez wiele regionów.

## Kryteria

- 2 pkt: po 1 pkt za zwięzły rezultat A i wybór spokojnego sposobu ogłoszenia bez przerywania pisania.
- 2 pkt: 1 pkt za tekst i powiązanie z konkretnym polem, 1 pkt za uzasadnienie, czemu kolor nie wystarcza.
- 2 pkt: 1 pkt za krótkie ostrzeżenie z wykonalną czynnością, 1 pkt za uzasadnienie pilności.
- 2 pkt: po 1 pkt za sprawdzalne zachowanie klawiatury i czytnika.

Akceptuj równoważne komunikaty. Próba dotyczy fikcyjnego formularza i nie poświadcza zgodności całej witryny.

[W3C: ARIA19](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA19).
