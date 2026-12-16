# 12.6. Dwie etykiety minutowe nie wystarczą do powiązania doręczeń

W fikcyjnym rejestrze log O zapisuje minutę przez obcięcie sekund, a log Z przez zaokrąglenie do najbliższej minuty, z połówką w górę. Oba pokazują „12:00” dla raportu R7 v3 skierowanego do Q. W przykładzie zegary są zgodne. Nie wiadomo jeszcze, czy logi opisują tę samą próbę doręczenia.

| Co później ustalono? | Co wynika z zapisów? |
| --- | --- |
| Ten sam identyfikator doręczenia w obu źródłach. | Jeden czas mieści się w przecięciu zakresów: 12:00:00–12:00:29. |
| Dwa różne identyfikatory doręczenia. | Zachowaj osobno O: 12:00:00–12:00:59 i Z: 11:59:30–12:00:29. Nie przypisuj obu próbom wspólnego czasu. |
| Identyfikatora nadal nie ma. | Przecięcie jest wnioskiem warunkowym: obowiązuje tylko, jeśli chodzi o jedną próbę. |

**Zadanie:** czy zgodność adresata, wersji i wyświetlonej minuty wystarcza do wykluczenia zapisu O o 12:00:45? **Nie.** Taki czas odpada tylko w wariancie jednego doręczenia; przy dwóch próbach jest zgodny z regułą O. W dokumentacji odróżnij identyfikację zdarzenia od zawężenia czasu. To przykład szkoleniowy, nie zasada oceny sytuacji klinicznej.

Zobacz też: [Dwie reguły wyświetlania tej samej minuty](12_6_zaokraglenie_a_obciecie_minuty.md).
