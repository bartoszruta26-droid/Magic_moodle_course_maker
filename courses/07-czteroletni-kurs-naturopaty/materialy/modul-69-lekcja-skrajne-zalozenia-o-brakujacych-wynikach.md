# Moduł 69. Czy skrajne założenia o brakach odwracają wynik?

**Cel:** obliczysz dolną i górną granicę różnicy odsetków po uwzględnieniu brakujących wyników binarnych. Przykład dotyczy fikcyjnej frekwencji na zajęciach, nie skuteczności terapii.

## Teoria

„Nie ma zapisu” to nie to samo co „nie ukończono”. Załóżmy, że znamy liczbę osób w obu grupach i że każdy brakujący wynik może oznaczać ukończenie albo nieukończenie. Dla różnicy odsetków A minus B dolną granicę daje scenariusz, w którym nikt z brakującym wynikiem w A nie ukończył, a wszyscy z brakującym wynikiem w B ukończyli. Górna granica odwraca oba założenia. Mianowniki to pełne liczebności grup.

Te granice pokazują, co może zrobić **nieznana treść brakujących zapisów w tej próbie**. Nie mówią, czy skrajny scenariusz jest wiarygodny, i nie są przedziałem ufności. Jeśli nawet dolna granica jest dodatnia, żaden z rozważanych sposobów uzupełnienia braków nie odwróci znaku w tej próbie. Nadal nie dowodzi to przyczynowości ani stabilności wyniku w innej próbie.

## Rozwiązany przykład

W A i B jest po 20 osób. W A potwierdzono 12 ukończeń i brakuje 3 wyników; w B potwierdzono 7 ukończeń i brakuje 2 wyników.

- Dolna granica: 12/20 − 9/20 = **+15 p.p.**
- Górna granica: 15/20 − 7/20 = **+40 p.p.**

Nawet najmniej korzystne dla A przypisanie braków daje dodatnią różnicę w tej próbie.

## Zadanie

W A jest 20 osób, potwierdzono 9 ukończeń i brakuje 4 wyników. W B jest 25 osób, potwierdzono 12 ukończeń i brakuje 3 wyników. Policz dolną i górną granicę różnicy A minus B. Czy znak jest odporny na wszystkie dopuszczone przypisania braków? Dlaczego nie można nazwać uzyskanego zakresu 95-procentowym przedziałem ufności?

## Odpowiedź i uzasadnienie

- Dolna granica: 9/20 − 15/25 = 45% − 60% = **−15 p.p.**
- Górna granica: 13/20 − 12/25 = 65% − 48% = **+17 p.p.**
- Znak zależy od przypisania braków. Granice uzyskano przez zmianę założeń o tych samych niepełnych zapisach, nie przez obliczenie niepewności losowej z ustalonym poziomem ufności. Nie ma podstaw do uznania każdego punktu zakresu za jednakowo prawdopodobny.

Źródła: [Cochrane Handbook, §8.5, braki wyników](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08#section-8-5) · [ICH E9(R1), §B.2, analiza wrażliwości](https://www.fda.gov/media/148473/download#page=20).
