# Moduł 107. Czy cel łącza pozostaje jasny na liście odsyłaczy?

## Cel
Po lekcji potrafisz odróżnić czytelność łącza w jego kontekście od czytelności na liście złożonej z samych odsyłaczy.

## Teoria
Czytnik ekranu może wyświetlić listę odsyłaczy bez otaczających akapitów. Tekst „Pobierz” pojawiający się dziesięć razy nie pozwala wtedy wybrać konkretnego pliku. Kryterium WCAG 2.2 **2.4.4 (A)** dopuszcza ustalenie celu z tekstu łącza razem z kontekstem możliwym do ustalenia programowo. Kryterium **2.4.9 (AAA)** wymaga, by istniał sposób rozpoznania celu z samego tekstu łącza, z wyjątkiem celów niejasnych użytkownikom w ogóle. Można dać opisowy tekst od razu albo zapewnić działający mechanizm udostępniający pełne nazwy odsyłaczy. Zwykła bliskość opisu na ekranie nie zastępuje takiego mechanizmu.

## Rozwiązany przykład
W tym samym akapicie co opis „Karta obserwacji w PDF” jest link „Pobierz”. Czytelnik może ustalić cel z akapitu, lecz na osobnej liście odsyłaczy zobaczy tylko „Pobierz”. Jeśli kurs ma działający tryb „Pełne nazwy linków”, po jego włączeniu ten odsyłacz może brzmieć „Pobierz kartę obserwacji (PDF)”. Wtedy cel można odczytać z linku bez akapitu.

## Ćwiczenie samodzielne
Sprawdzasz dwa fikcyjne warianty lekcji. W A dwa odsyłacze „Otwórz” stoją w oddzielnych akapitach opisujących instrukcję ćwiczenia i arkusz odpowiedzi. Nie ma trybu pełnych nazw. W B domyślne etykiety są takie same, ale obsługiwany klawiaturą przełącznik udostępnia „Otwórz instrukcję ćwiczenia” oraz „Otwórz arkusz odpowiedzi” także na liście odsyłaczy. Który wariant pozwala ustalić cel tych linków poza kontekstem? Jak poprawić A bez dodawania przełącznika?

## Odpowiedź i uzasadnienie
Wariant **B** ma mechanizm, który udostępnia cele obu łączy z samej listy. W A akapity mogą dostarczyć kontekstu dla kryterium 2.4.4, lecz poza nimi dwa „Otwórz” nie rozróżniają dokumentów. Najprostsza poprawka to opisowe etykiety widoczne od razu, np. „Otwórz instrukcję ćwiczenia” i „Otwórz arkusz odpowiedzi”. Potwierdzenie tego warunku dla dwóch linków nie oznacza zgodności całej strony z WCAG.

Źródła: [W3C, WCAG 2.2, 2.4.4 Cel łącza w kontekście](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html) i [2.4.9 Cel łącza z samego tekstu](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-link-only.html).
