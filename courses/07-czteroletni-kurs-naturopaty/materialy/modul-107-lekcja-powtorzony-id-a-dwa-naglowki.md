# Moduł 107 — Dwa takie same nagłówki nie powinny mieć tego samego identyfikatora

**Cel:** wykryć błędny odsyłacz do części lekcji i zaprojektować poprawną, jednoznaczną nawigację. Czas: 10 minut.

## Teoria
W kursie elektronicznym dwa nagłówki mogą mieć ten sam widoczny tekst, np. „Ćwiczenie”, lecz oznaczać różne sekcje. HTML wymaga, aby identyfikatory elementów `id` w jednym drzewie były unikalne. Odsyłacz z fragmentem `#nazwa` wskazuje element o takim identyfikatorze, a przy błędnych duplikatach wybierany jest pierwszy element w kolejności dokumentu. Sam opis odsyłacza nie zmienia jego celu. Dobrze jest rozróżnić również widoczny tekst nagłówków, aby osoba poruszająca się po liście nagłówków mogła wybrać właściwą część.

## Rozwiązany przykład
W dwóch częściach fikcyjnej lekcji zapisano:

```html
<h2 id="przyklad">Przykład — obliczenie</h2>
<h2 id="przyklad">Przykład — uzasadnienie</h2>
<a href="#przyklad">Przejdź do uzasadnienia</a>
```

Odsyłacz opisuje drugą część, lecz cel nie jest jednoznaczny w poprawnej strukturze: przeglądarka wybiera pierwszy pasujący element. Rozwiązanie: zmień drugi identyfikator na `przyklad-uzasadnienie` i odsyłacz na `#przyklad-uzasadnienie`. Po zmianie sprawdź każdy odsyłacz oraz treść, do której prowadzi. Nie wymieniaj samego opisu linku bez sprawdzenia celu.

## Ćwiczenie samodzielne

```html
<h2 id="teoria">Teoria</h2>
<h2 id="cwiczenie">Ćwiczenie</h2>
<h2 id="cwiczenie">Ćwiczenie</h2>
<a href="#cwiczenie">Praktyka z kartą A</a>
<a href="#cwiczenie">Praktyka z kartą B</a>
<a href="#teoria">Powrót do teorii</a>
```

1. Wskaż duplikat i przewidź, do której sekcji doprowadzą oba odsyłacze „Praktyka”.
2. Popraw fragment: pierwsza część dotyczy karty A, druga karty B. Zachowaj prawidłowy identyfikator teorii.
3. Na papierze przygotuj listę trzech odsyłaczy i ich oczekiwanych celów. Jeśli masz lokalną kopię ćwiczenia HTML, możesz dodatkowo przejść po nich klawiszem Tab i uaktywnić Enterem, sprawdzając widoczny nagłówek i treść. Nie zmieniaj działającego kursu.

## Odpowiedź i uzasadnienie

```html
<h2 id="teoria">Teoria</h2>
<h2 id="cwiczenie-a">Ćwiczenie — karta A</h2>
<h2 id="cwiczenie-b">Ćwiczenie — karta B</h2>
<a href="#cwiczenie-a">Praktyka z kartą A</a>
<a href="#cwiczenie-b">Praktyka z kartą B</a>
<a href="#teoria">Powrót do teorii</a>
```

W pierwotnej wersji oba odsyłacze praktyki kierują do pierwszego `cwiczenie`. W poprawionej wersji mapowanie: A → ćwiczenie A, B → ćwiczenie B, powrót → teoria. Cele mają po jednym identyfikatorze i rozróżnialnym nagłówku. Odczyt kodu pozwala przewidzieć ich rozwiązywanie, ale nie jest dowodem przeprowadzenia próby z czytnikiem ekranu.

Źródła: [WHATWG HTML — id](https://html.spec.whatwg.org/multipage/dom.html#the-id-attribute) i [fragment dokumentu](https://html.spec.whatwg.org/multipage/browsing-the-web.html#the-indicated-part-of-the-document), odczyt 23.12.2026. Przykład jest fikcyjny, bez danych pacjentów.
