# Moduł 107. Czy wyłączenie gestu działa na kolejnych ekranach? (8 pkt)

**Cel:** rozpoznasz dwie odrębne cechy dostępnego sterowania i zaprojektujesz krótką próbę, która wykryje nieskuteczny wyłącznik.

## Teoria i przykład

Gdy zwykłą czynność interfejsu uruchamia przechylenie urządzenia lub gest użytkownika, WCAG 2.2, 2.5.4 wymaga także dostępnej kontrolki oraz możliwości wyłączenia reakcji na ruch, z określonymi wyjątkami. W fikcyjnym przykładzie przechylenie przechodzi do następnego ekranu tekstowej instrukcji. Przycisk **Dalej** zapewnia alternatywę, ale sam nie wyłącza gestu. W tym ćwiczeniu nie zakładamy żadnego wyjątku. Źródło: [W3C, Motion Actuation](https://www.w3.org/WAI/WCAG22/Understanding/motion-actuation.html).

## Zadanie

Makieta ma trzy ekrany zwykłej lekcji czytania. Przechylenie może przejść do następnego fragmentu. Tester wyłączył gest przy rozpoczęciu sesji i nie zmieniał ustawienia.

| Ekran | Przycisk „Następny fragment” działa | Zaobserwowana reakcja na przechylenie po wyłączeniu |
|---|---|---|
| A | tak | brak reakcji |
| B | tak | przejście do następnego fragmentu |
| C | nie | brak reakcji |

1. Oceń każdy ekran pod kątem obu mechanizmów. Nie oceniaj całego kursu.
2. Zaproponuj po jednej poprawce dla B i C.
3. Opisz krótką próbę po przejściu z A do B, która pokaże, czy użytkownik nadal ma kontrolę i czy przycisk nie przestał działać po wyłączeniu gestu.
