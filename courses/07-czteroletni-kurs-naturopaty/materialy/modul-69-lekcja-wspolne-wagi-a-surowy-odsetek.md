# Moduł 69. Surowy odsetek a porównanie przy wspólnych wagach

**Cel:** obliczyć surowe i standaryzowane odsetki oraz wyjaśnić zmianę kolejności, gdy grupy mają różny skład.

## Teoria

Surowy odsetek opisuje rzeczywistą mieszaninę osób w danej grupie. Gdy grupy mają inny udział początkujących i zaawansowanych, a wyniki tych dwóch kategorii są różne, surowe odsetki nie porównują grup przy tym samym składzie. W standaryzacji bezpośredniej liczymy odsetki wewnątrz kategorii i stosujemy **te same wagi** do obu grup. Wynik odpowiada na pytanie o wspólny, ustalony skład, a nie o rzeczywisty wynik uczestników. Wagi podajemy jawnie.

## Rozwiązany przykład

W fikcyjnych warsztatach zliczono ukończenia ćwiczenia.

| Grupa | Początkujący | Zaawansowani | Surowo |
|---|---:|---:|---:|
| A | 27/90 = 30% | 9/10 = 90% | 36/100 = 36% |
| B | 2/10 = 20% | 72/90 = 80% | 74/100 = 74% |

A ma wyższy odsetek w obu kategoriach, ale niższy ogółem, bo ma znacznie więcej uczestników początkujących. Przy wspólnych wagach 50% i 50% wyniki wynoszą **60% dla A** i **50% dla B**. Nie poprawiono danych: zmieniono pytanie z „jakie wyniki uzyskano przy faktycznym składzie?” na „jak wypada porównanie przy jednakowym składzie?”.

## Zadanie

| Grupa | Początkujący | Zaawansowani |
|---|---:|---:|
| P | 18 z 60 | 36 z 40 |
| Q | 4 z 20 | 64 z 80 |

1. Oblicz surowe odsetki dla P i Q.
2. Oblicz odsetki w każdej kategorii i porównaj P z Q przy wspólnych wagach 50%/50%.
3. Wyjaśnij zmianę kolejności i odpowiedz, czy standaryzacja dowodzi, że warsztat P powoduje lepszy wynik.

## Odpowiedź i uzasadnienie

1. **P: 54%, Q: 68%.**
2. P: 30% i 90%, po uśrednieniu przy wspólnych wagach **60%**. Q: 20% i 80%, po takim samym uśrednieniu **50%**.
3. Większy udział zaawansowanych podnosi surowy wynik Q. Standaryzacja uwzględnia jedną opisaną różnicę w składzie; nie usuwa automatycznie pozostałych różnic, doboru czy błędów pomiaru. Nie dowodzi przyczynowości.

Własne porównania raportuj jako „surowe” i „standaryzowane”, razem z kategoriami i wagami. Dane dotyczą wymyślonych warsztatów, nie leczenia. Metodę pokazuje [CDC/NCHS: standaryzacja bezpośrednia według wieku](https://www.cdc.gov/nchs/hus/sources-definitions/age-adjustment.htm); w ćwiczeniu zastosowano analogiczną arytmetykę dla poziomu zaawansowania.
