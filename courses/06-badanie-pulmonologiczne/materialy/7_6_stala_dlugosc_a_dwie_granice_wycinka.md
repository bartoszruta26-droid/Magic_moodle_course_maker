# 7.6. Dwie granice niepewne, długość wycinka stała

W fikcyjnym rejestrze nocnym są trzy znaczniki szkoleniowe: N1 o 02:01, N2 o 02:05, N3 o 02:12. Wycinek trwał dokładnie 10 minut. Początek wliczamy, koniec wyłączamy. Zachowany zapis dopuszcza trzy początki: 02:00, 02:02 albo 02:04.

| Wycinek | Wliczane znaczniki | Licznik |
| --- | --- | ---: |
| [02:00, 02:10) | N1, N2 | 2 |
| [02:02, 02:12) | N2 | 1 |
| [02:04, 02:14) | N2, N3 | 2 |

**Zadanie:** czy można wliczyć jednocześnie N1 i N3? Czy po przesunięciu początku o dwie minuty licznik zawsze się zmniejsza?

**Klucz:** nie. Wycinek od 02:00 do 02:14 obejmowałby oba znaczniki, ale nie jest dopuszczalny: trwa 14 minut. W dozwolonych wariantach licznik najpierw maleje, potem rośnie, bo razem przesuwają się obie granice. N2 jest pewny, a łączny licznik wynosi 1 lub 2. To przykładowe znaczniki szkoleniowe, nie zdarzenia kliniczne.

Zobacz też: [Pewny licznik i niepewny koniec wycinka](7_6_niepewny_koniec_wycinka_rejestru.md).
