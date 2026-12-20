# Obraz tekstu a możliwość zmiany jego wyglądu

Moduł 107 · Zadanie oceniane · 8 pkt

**Cel:** rozpoznasz, kiedy osadzony obraz słów nie zastępuje zwykłego tekstu, i odróżnisz wymagania WCAG 2.2 na poziomach AA i AAA.

## Zasada i rozwiązany przykład

Jeżeli dostępna technologia pozwala uzyskać potrzebny wygląd, kryterium **1.4.5 (AA)** wymaga użycia tekstu do przekazania informacji zamiast obrazu tekstu. Wyjątki to m.in. obraz, którego wygląd użytkownik może dostosować do swoich potrzeb, oraz sytuacja, kiedy właśnie wygląd liter jest istotą informacji. Znak słowny stanowiący część logotypu jest przykładem drugiego wyjątku. W **1.4.9 (AAA)** samo dostosowanie nie wystarcza: obraz tekstu może służyć wyłącznie dekoracji lub wtedy, gdy szczególny wygląd jest niezbędny do przekazania informacji.

Przykład: data zajęć jest zapisana tylko w zwykłym pliku PNG i powtórzona w tekście alternatywnym. Tekst alternatywny pomaga odczytać znaczenie, ale nie pozwala widzącemu uczestnikowi zmienić wyglądu daty na obrazku. Jeżeli ten sam wygląd można uzyskać zwykłym tekstem i stylem, datę należy wyświetlić jako tekst.

## Ćwiczenie

Fikcyjna strona kursu wykorzystuje trzy elementy:

- A: PNG z terminem konsultacji, z identycznym tekstem alternatywnym. Termin można równie dobrze wyświetlić zwykłym tekstem HTML.
- B: podpis będący integralną częścią logotypu kursu; jego wygląd wyraża tożsamość znaku.
- C: informacyjny obraz tekstu generowany na bieżąco, pozwalający użytkownikowi zmienić m.in. krój, rozmiar i kolor zgodnie z potrzebami. Znaczenie treści nie zależy od konkretnego wyglądu.

1. Co zmienisz w A i dlaczego alt nie rozwiązuje tego konkretnego problemu? **2 pkt**
2. Czy B może pozostać obrazem w ocenie 1.4.5? Czy wyjątek zwalnia z oceny innych kryteriów? **2 pkt**
3. Jak oceniasz C oddzielnie według 1.4.5 i 1.4.9, przy założeniu opisanej możliwości dostosowania? **2 pkt**
4. Jaką próbę wykonasz po poprawieniu A, by sprawdzić, czy termin jest naprawdę tekstem, a nie tylko powiększonym obrazem? Wskaż oczekiwany wynik. **2 pkt**

Źródła: [WCAG 2.2, 1.4.5](https://www.w3.org/TR/WCAG22/#images-of-text), [1.4.9](https://www.w3.org/TR/WCAG22/#images-of-text-no-exception).
