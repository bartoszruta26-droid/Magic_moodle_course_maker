# Moduł 63. Powtórzona godzina a zaliczenie wpisu do okna analizy

**Cel:** rozpoznać, kiedy jedna godzina lokalna odpowiada dwóm możliwym chwilom, i pokazać wpływ tej niepewności na ocenę kompletności danych.

## Teoria

Godzinę UTC otrzymujemy, odejmując od czasu lokalnego zapisane przesunięcie. Jeżeli w fikcyjnym rejestrze zegar cofnięto z 03:00 na 02:00, godzina 02:15 może wystąpić dwa razy: raz przy przesunięciu +02:00 i raz przy +01:00. Sama godzina ani kolejność wierszy w eksporcie nie rozstrzyga, o które wystąpienie chodzi. Gdy nie da się odzyskać przesunięcia, pokaż oba wyniki klasyfikacji zamiast wybierać wygodniejszy.

## Przykład rozwiązany

Okno przeglądu trwa od 01:00 UTC włącznie do 01:30 UTC wyłącznie. Zapis 02:15+02:00 przekłada się na 00:15 UTC i jest poza oknem. Zapis 02:15+01:00 to 01:15 UTC i mieści się w oknie. Dwa identyczne wskazania zegara lokalnego mogą więc opisywać różne chwile.

## Ćwiczenie samodzielne

W tym samym oknie analizujesz trzy różne fikcyjne formularze. A wpisano o 02:10+01:00, B o 02:20 bez przesunięcia (na pewno było to jedno z dwóch wystąpień tej godziny), C o 02:30+01:00. Przelicz możliwe czasy. Ile formularzy na pewno mieści się w oknie, a ile może się w nim mieścić? Co wystarczyłoby do rozstrzygnięcia wpisu B?

## Odpowiedź i uzasadnienie

A to 01:10 UTC i wchodzi do analizy. B to 00:20 albo 01:20 UTC, więc może wypaść poza oknem albo w nim. C to 01:30 UTC, wyłączona górna granica. Do okna na pewno trafia 1 z 3 formularzy, a może trafić 2 z 3. Wpis B rozstrzygnie wiarygodny zapis UTC albo zapis oryginalnego przesunięcia przypisany do tego właśnie wpisu. Samo odtworzenie i ponowne zapisanie 02:20 nie wystarczy.

Ćwiczenie dotyczy jakości fikcyjnych materiałów, bez wniosków o skuteczności którejkolwiek praktyki.

Źródło: [IETF RFC 3339, sekcja 4.2](https://datatracker.ietf.org/doc/html/rfc3339#section-4.2).
