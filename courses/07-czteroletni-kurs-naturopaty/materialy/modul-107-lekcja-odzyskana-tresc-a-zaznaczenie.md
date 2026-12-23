# Moduł 107. Odzyskana treść a odtworzone zaznaczenie

**Cel:** sprawdzić osobno odzyskanie szkicu zajęć, fokusu klawiatury oraz zaznaczonego fragmentu tekstu.

## Teoria

Szkic ma treść i identyfikator. Pole edycji ma również bieżący stan interakcji: czy przyjmuje klawiaturę, gdzie stoi kursor i która część tekstu jest zaznaczona. To różne informacje. Ponowny odczyt tych samych zdań potwierdza treść, lecz nie odtworzenie zaznaczenia. Po zmianie tekstu stare pozycje znaków mogą wskazywać inne słowo. Nie należy obiecywać powrotu do miejsca pracy, jeśli sprawdzono jedynie treść.

## Rozwiązany przykład

W fikcyjnym projekcie P7 przed zamknięciem pole „Cel ćwiczenia” zawiera „Porównaj oba opisy” i zaznaczono słowo „opisy”. Po otwarciu P7 zdanie jest identyczne, ale kursor stoi na początku pola i brak zaznaczenia. Treść odzyskano. Nie potwierdzono odtworzenia miejsca pracy. Komunikat „Odzyskano treść szkicu P7” jest trafniejszy niż „Przywrócono wszystko”.

## Ćwiczenie samodzielne

Przed zamknięciem szkicu K2 pole „Instrukcja” zawiera „Najpierw przeczytaj przykład”, a klawiatura jest aktywna w tym polu i zaznaczone jest słowo „przykład”. Po trzech osobnych otwarciach tester notuje:

| Próba | Treść pola | Fokus klawiatury | Zaznaczenie |
|---|---|---|---|
| A | Najpierw przeczytaj przykład | Instrukcja | brak, kursor na końcu |
| B | Najpierw przeczytaj przykład | przycisk Podgląd | nie sprawdzono |
| C | Uważnie przeczytaj przykład | Instrukcja | „przykład” |

Dla każdej próby powiedz, co potwierdzono w porównaniu ze stanem wyjściowym. Wskaż jedną metodę powtórzenia testu bez wpisywania tekstu ani wysyłania szkicu.

## Odpowiedź i uzasadnienie

A: zgodna treść i pole z fokusem, ale brak zaznaczenia; kursor na końcu to nie to samo co wybrany fragment. B: zgodna treść, fokus w innym miejscu, a zaznaczenie nieustalone. C: fokus i zaznaczone słowo w tej samej kontrolce są zgodne, ale treść zdania się zmieniła. Z tego nie wynika, że odzyskano właściwą wersję treści. Przy ponownej próbie zapisz treść, nazwę aktywnej kontrolki i wybrany fragment przed zamknięciem; po otwarciu odczytaj te trzy rzeczy oddzielnie. Można użyć widocznego wskaźnika i narzędzi inspekcji, bez edycji lub wysyłania formularza.

Źródła: [WHATWG HTML, zaznaczenie i kursor w polach tekstowych](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#textFieldSelection) oraz [W3C, kolejność fokusu](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html). Źródła objaśniają stany interfejsu; ćwiczenie nie zakłada obowiązku przywracania zaznaczenia w każdej aplikacji ani zgodności całej strony z WCAG.
