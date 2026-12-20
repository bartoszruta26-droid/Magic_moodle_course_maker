# Moduł 107. Cel łącza: co otworzy „Pobierz”?

Rok IV · Pedagogika medyczna i edukacja zdrowotna · 10 minut  
[Wróć do programu](../course.md)

**Cel:** rozpoznasz, kiedy widoczny kontekst wyjaśnia cel łącza także osobie korzystającej z technologii asystującej, i poprawisz dwa niejasne opisy.

## Teoria

Według WCAG 2.2, kryterium 2.4.4, cel łącza powinien wynikać z jego tekstu albo z tekstu i kontekstu możliwego do ustalenia programowo. Przykładowo opis i łącze mogą znajdować się w tym samym akapicie lub elemencie listy. Bliskość na ekranie jest niewystarczająca, jeżeli układ nie zapewnia rozpoznawalnego powiązania. Najprościej nadać łączu samodzielny opis: ułatwia to także wybór z listy samych łączy.

## Przykład rozwiązany

Na stronie są dwa przyciski wyglądające jak łącza „Pobierz”. Nad nimi wizualnie pokazano „Karta ćwiczeń” i „Instrukcja projektu”, ale teksty i łącza znajdują się w oddzielnych, niepowiązanych kontenerach. Popraw tekst samych łączy na **„Pobierz kartę ćwiczeń (PDF)”** i **„Pobierz instrukcję projektu (PDF)”**, jeżeli oba pliki rzeczywiście są PDF-ami. Wtedy nie trzeba odgadywać przeznaczenia na podstawie kolumny.

## Zrób samodzielnie

1. Na liście materiałów w jednym elemencie listy widnieje tekst „Transkrypcja filmu o prowadzeniu notatek” i zaraz za nim łącze „Otwórz”. Czy położenie w strukturze ma znaczenie? Zaproponuj tekst działający również bez kontekstu.
2. Dwa łącza „Przejdź” stoją obok etykiet „Spis modułów” i „Zadanie końcowe”, rozstawionych przez CSS. Kod nie wiąże etykiet z łączami. Przepisz teksty łączy i podaj jedną próbę odbioru.

**Odpowiedź:** 1. Tak: wspólny element listy może dostarczyć programowo ustalanego kontekstu. Lepszy samodzielny tekst: **„Otwórz transkrypcję filmu o prowadzeniu notatek”**. 2. Przykładowo **„Przejdź do spisu modułów”** oraz **„Otwórz zadanie końcowe”**. Odczytaj same teksty łączy bez etykiet i sprawdź, czy da się wybrać właściwe łącze przed jego otwarciem. Następnie sprawdź, czy faktycznie prowadzi do zapowiedzianego miejsca.

Ćwiczenie sprawdza cel łącza, nie pełną dostępność materiału. Źródło: [W3C, WCAG 2.2, „Link Purpose (In Context)”](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html).
