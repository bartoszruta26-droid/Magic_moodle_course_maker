# Klucz prowadzącego: format przed wpisaniem

Przykładowe etykiety i podpowiedzi: „Identyfikator grupy (wymagany). Wpisz dokładnie 4 cyfry, także zera z przodu, bez spacji, np. 0047”. „Data oddania (wymagana). Wpisz rok, miesiąc i dzień jako RRRR-MM-DD, np. 2026-02-09”. Podpowiedź powinna pozostać dostępna przed wpisaniem i podczas poprawiania. W HTML można powiązać ją z polem przez `aria-describedby`, obok właściwej etykiety. Sam atrybut bez treści nie rozwiązuje problemu.

`47` jest za krótkie, nawet jeśli liczbowo równa się `0047`; w ćwiczeniu chodzi o tekstowy identyfikator. `2026-2-9` nie spełnia zadanego formatu, a samo podanie powodu po odrzuceniu zostawia użytkownika bez informacji, gdy podejmuje pierwszą próbę. Test: zacząć pisać do obu pól, wrócić klawiaturą i sprawdzić, czy instrukcje nadal są widoczne i przypisane do właściwych pól, np. przy pomocy czytnika.

## Kryteria, 8 pkt
- 2 pkt: nazwa pierwszego pola oraz jawny wymóg czterech cyfr z zachowaniem zer, bez spacji, z prawidłowym przykładem (po 1 pkt).
- 2 pkt: nazwa drugiego pola oraz zapis kolejności, separatorów i zer z prawidłowym przykładem (po 1 pkt).
- 2 pkt: poprawne odrzucenie każdego z dwóch wpisów z właściwym powodem (po 1 pkt).
- 1 pkt: rozróżnienie pomocy przed wpisaniem od komunikatu po błędzie.
- 1 pkt: sprawdzenie dostępności instrukcji po rozpoczęciu edycji we właściwym polu.

Akceptuj równoważne teksty; nie wymagaj konkretnego kodu HTML. To nie audyt żywego formularza. [W3C: WCAG 2.2 3.3.2](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions).
