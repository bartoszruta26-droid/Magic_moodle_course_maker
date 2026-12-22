# Zadanie oceniane 107. Co oznajmia przycisk odtwarzacza?

**Cel:** Rozpoznasz wzorzec przycisku ze stałą nazwą i stanem oraz wzorzec przycisku nazywającego następną akcję. Przygotujesz krótki test dla dwóch stron kursu.

**Teoria do zastosowania:** Przycisk według wzorca `aria-pressed` zachowuje nazwę, a zmienia się odczytywany stan. Zwykły przycisk może zamiast tego nazywać to, co zrobi następne naciśnięcie. Powtarzające się kontrolki o tej samej funkcji powinny dać się konsekwentnie rozpoznać w zestawie stron.

**Przykład:** Stałe „Napisy”, z programowym stanem `false` przy ukrytych napisach i `true` po ich pokazaniu, rozróżnia nazwę funkcji od jej aktualnego stanu.

## Zadanie

W fikcyjnym projekcie wszystkie odtwarzacze sterują tą samą funkcją, wyciszeniem lektora. Zespół chce w całym kursie **stałej nazwy i osobnego stanu**, a nie nazwy następnej akcji.

| Strona | Przy włączonym dźwięku | Przy wyciszeniu |
| --- | --- | --- |
| A | „Wyciszenie lektora”, `aria-pressed=false` | „Wyciszenie lektora”, `aria-pressed=true` |
| B | „Wyciszenie lektora”, `aria-pressed=true` | „Wyciszenie lektora”, `aria-pressed=false` |
| C | „Wycisz lektora”, bez `aria-pressed` | „Włącz dźwięk lektora”, bez `aria-pressed` |

1. Wskaż stronę, która już spełnia założenie projektu. Wyjaśnij, co oznacza stan wciśnięty.
2. Popraw oba stany na stronie B i wyjaśnij praktyczny skutek pomyłki.
3. Oceń wzorzec ze strony C. Czy sam brak `aria-pressed` jest tu błędem? Zapisz sposób ujednolicenia go z decyzją zespołu.
4. Zaproponuj dwa kroki sprawdzenia po poprawce. Jeden ma dotyczyć obsługi bez myszy i działania, drugi odczytanej nazwy i stanu na dwóch stronach.

Maksymalnie 8 punktów. Nie oceniaj zgodności całego kursu na podstawie jednej kontrolki. [W3C: Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/button/).
