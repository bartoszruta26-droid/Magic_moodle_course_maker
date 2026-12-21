# Moduł 107. „Tak” i „Nie” potrzebują pytania

**Cel:** rozpoznać, kiedy podpisy opcji wystarczą, a kiedy uczestnik potrzebuje także etykiety lub instrukcji dla całej grupy.

## Teoria

WCAG 2.2, kryterium 3.3.2 (poziom A), wymaga etykiet lub instrukcji wtedy, gdy treść oczekuje wprowadzenia danych. Uczestnik powinien wiedzieć, co wybiera lub wpisuje. Każda opcja potrzebuje rozpoznawalnego znaczenia, ale ogólna etykieta grupy może być zbędna, gdy z samych etykiet i kontekstu jednoznacznie wynika cel. Opcje „Tak” i „Nie” bez pytania celu takiego nie wskazują.

Odróżnij dwie kontrole: **czy instrukcja w ogóle jest dostępna** (3.3.2) oraz **czy zależność między instrukcją i polami jest określona w kodzie** (1.3.1). Dobrze widoczne pytanie nie dowodzi jeszcze, że technologia asystująca poprawnie powiąże je z opcjami.

## Rozwiązany przykład

W formularzu fikcyjnego warsztatu są dwie opcje „Tak” i „Nie”, ale nad nimi widnieje tylko tytuł strony „Zgłoszenie”. Uczestnik nie wie, czy odpowiada na pytanie o materiał, termin, czy coś innego. Dodaj przed opcjami widoczne pytanie „Czy chcesz otrzymać dodatkową kartę ćwiczenia?” i powiąż je w strukturze z grupą (np. przez legendę grupy pól). Opcje nadal brzmią „Tak” i „Nie”, lecz mają jasny kontekst.

## Zadanie

Porównaj trzy fikcyjne wersje:

- **A:** pole ma dostępną przed wpisaniem etykietę „Data oddania karty”, ale przyjmuje wyłącznie nietypowy format `RRRR.MM.DD`. O formacie informuje dopiero błąd po wysłaniu.
- **B:** istnieją dwie jasne opcje „Pobierz kartę jako PDF” i „Pobierz kartę jako DOCX”. Kontekst dotyczy pobrania karty; szkoleniowy widok nie dodaje odrębnego widocznego pytania.
- **C:** przed grupą „Tak/Nie” widoczne jest właściwe pytanie, lecz w uproszczonym opisie kodu nic go nie wiąże z grupą. Na stronie są też inne identyczne opcje.

Wskaż problem i poprawkę w A oraz C. Wyjaśnij, czy brak oddzielnego nagłówka grupy w B sam w sobie przesądza o naruszeniu 3.3.2.

## Odpowiedź i uzasadnienie

- **A:** dodaj przed wpisaniem tekst „Format: RRRR.MM.DD, np. 2026.12.21”. Błąd po wysłaniu nie zastępuje instrukcji niezbędnej do wpisania poprawnej wartości za pierwszym razem.
- **B:** **nie przesądza**. W tym opisie opcje nazywają czynność i format, więc cel jest czytelny. Nadal osobno sprawdź ich powiązanie i działanie.
- **C:** wskazówka jest widoczna, ale nie wystarczy do potwierdzenia relacji 1.3.1. Powiąż pytanie z każdą właściwą grupą, np. legendą, aby przy powtarzanych odpowiedziach kontekst pozostał jednoznaczny.

Ćwiczenie dotyczy fikcyjnych materiałów projektu końcowego, nie oceny zgodności całej strony. Źródła: [W3C: WCAG 2.2, 3.3.2 Labels or Instructions](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html) oraz [1.3.1 Info and Relationships](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html).
