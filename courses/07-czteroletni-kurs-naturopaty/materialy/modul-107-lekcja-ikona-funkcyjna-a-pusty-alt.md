# Moduł 107. Ten sam obraz może wymagać dwóch różnych opisów

**Cel:** dobrać opis alternatywny ikony na podstawie jej funkcji, a nie jej wyglądu.

## Teoria

W HTML atrybut `alt` obrazu powinien przekazać to, co obraz robi lub wnosi w konkretnym miejscu. Gdy ikona jest jedyną treścią odsyłacza, jej opis powinien wskazywać cel odsyłacza. Jeśli w tym samym odsyłaczu jest już widoczny tekst o tym samym znaczeniu, powtarzanie go w ikonie jest zbędne. W takim przypadku można użyć `alt=""`, by czytnik pominął ikonę, a przeczytał tekst odsyłacza. Brak atrybutu i celowo pusty atrybut to nie to samo.

## Rozwiązany przykład

W projekcie kursu ta sama ikona lupy pojawia się dwa razy. Pierwszy odsyłacz składa się tylko z lupy, więc obraz dostaje `alt="Przeszukaj kurs"`. Drugi odsyłacz zawiera lupę i własny tekst „Przeszukaj kurs”; jeśli ikona niczego nie dodaje, dostaje `alt=""`. Jeśli tekst „Przeszukaj kurs” jest tylko obok osobnego odsyłacza, nie zastępuje jego nazwy.

## Zadanie samodzielne

Na fikcyjnej stronie projektu końcowego występują trzy użycia tej samej ikony kartki:

1. Jedyna zawartość odsyłacza do arkusza oceny projektu.
2. Ikona obok tekstu „Otwórz arkusz oceny projektu” w obrębie tego samego odsyłacza; nie zawiera dodatkowej informacji.
3. Nieklikalny ozdobny element obok nagłówka.

Podaj `alt` dla każdego użycia i uzasadnij, dlaczego te wartości nie są wszystkie takie same.

## Odpowiedź i uzasadnienie

1. `alt="Otwórz arkusz oceny projektu"`, bo obraz musi nadać odsyłaczowi zrozumiałą nazwę.
2. `alt=""`, bo funkcję wyjaśnia tekst tego samego odsyłacza; nie dublujemy go.
3. `alt=""`, bo ozdoba nie wnosi informacji. Nie pomijamy całego atrybutu.

Próba do projektu: sprawdź nazwę pierwszego i drugiego odsyłacza w drzewie dostępności albo przy użyciu czytnika ekranu. Nie wnioskuj o całej stronie z jednej kontroli.

Źródła: [W3C WAI: obrazy funkcyjne](https://www.w3.org/WAI/tutorials/images/functional/) i [obrazy dekoracyjne](https://www.w3.org/WAI/tutorials/images/decorative/).
