# 12.4. Dłuższe okno wykrywalności ułatwia trafienie na przesiew

[Program kursu: badania przesiewowe i wczesne wykrywanie](../course.md#124-badania-przesiewowe-i-wczesne-wykrywanie) · 10 minut

**Cel:** w modelu kalendarza pokażesz, dlaczego przesiew może częściej wykrywać zmiany dostępne do wykrycia przez dłuższy czas.

## Teoria

Przesiew przeprowadzony w pojedynczej chwili ma większą szansę natrafić na zmianę, która jest wykrywalna przez długi czas jeszcze przed objawami. To błąd doboru związany z długością okna wykrywalności (*length bias*). Różni się od błędu wcześniejszego rozpoznania (*lead-time bias*): tam wcześniejsze postawienie rozpoznania samo wydłuża liczony od niego czas, nawet gdy dalszy przebieg się nie zmienia. Tutaj zmienia się przede wszystkim **skład zbioru wykrytych przypadków**.

## Rozwiązany przykład

W zabawie losujesz jedną z 12 jednakowo prawdopodobnych kart miesięcy. Żeton X jest widoczny na 6 kartach (miesiące 2–7), a żeton Y tylko na 2 (miesiące 4–5). Przy idealnym odczycie modelu szansa trafienia na X wynosi **6/12**, na Y **2/12**. Oba żetony istnieją w modelu, ale do wyników pomiaru łatwiej trafia X.

## Przećwicz samodzielnie

1. Na nowym arkuszu żeton P jest widoczny w miesiącach 1–8 włącznie, a Q w miesiącach 5–7 włącznie. Wybierasz jeden z 12 miesięcy tak jak wcześniej. Oblicz szansę wykrycia każdego żetonu.
2. Które żetony zobaczysz, jeśli wypadnie miesiąc 6? A miesiąc 10? Czy pusty wynik w miesiącu 10 oznacza, że w modelu nie było żadnego żetonu?
3. Fikcyjny program częściej wykrywa zmiany z długim oknem, a wśród wykrytych osób odnotowuje dłuższe przeżycie. Czy te dwie informacje wystarczają do stwierdzenia, że program zapobiega zgonom? Uzasadnij.

## Klucz

1. P: **8/12 = 2/3**, Q: **3/12 = 1/4**. Liczymy obie granice okna.
2. W miesiącu 6 widoczne są **P i Q**. W 10 nie widać żadnego. To brak wykrycia w tym miesiącu, a nie brak żetonów w modelu.
3. Nie. Grupa wykryta przez program może już na wejściu zawierać więcej zmian o długim oknie. Dłuższy czas liczony od rozpoznania nie rozstrzyga też, czy liczba zgonów się zmieniła. Do oceny tej korzyści potrzebne jest odpowiednie porównanie grup, a nie same wyniki osób wykrytych.

Model nie opisuje rzeczywistej częstotliwości przesiewu ani ustawień badania. Źródło: [NCI, omówienie błędów w interpretacji statystyk przesiewowych](https://www.cancer.gov/about-cancer/screening/research/what-screening-statistics-mean).
