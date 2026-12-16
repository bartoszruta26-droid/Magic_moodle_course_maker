# Moodle 4.1: pytanie dodane ręcznie a losowanie z kategorii

**Cel:** w fikcyjnej kopii quizu endokrynologii odróżnić zmianę puli losowania od podmiany pytania dodanego ręcznie. Pytania P, Q i R mają fikcyjną treść. Kategorie A i B są odrębne, bez podkategorii i bez filtrów tagów. Przed zmianą w A są P i Q, a w B jest R. Przeniesiono P z A do B, nie zmieniając treści ani wersji P.

| Ustawienie pozycji quizu | Co sprawdzić w kolejnej nowej próbie |
| --- | --- |
| Pozycja ręcznie wskazuje pytanie P i nadal ma to samo odwołanie. | Pozycja nadal wskazuje P. Zmiana kategorii nie zamienia jawnego odwołania w losowanie. |
| Pozycja losuje jedno pytanie z kategorii A. | Po przeniesieniu Q pozostaje w przewidzianej puli. P już do niej nie należy. |
| Pozycja losuje jedno pytanie z kategorii B. | Możliwe są P lub R; pojedyncza próba z R nie dowodzi, że P nie jest kandydatem. |

**Klucz (3 punkty):** po 1 punkcie za odróżnienie jawnego wyboru od każdej z dwóch pul. W kopii testowej najpierw sprawdź ustawienia pozycji i zawartość obu kategorii. Dopiero potem rozpocznij nową, niezależną próbę. Nie używaj wznowionej ani wcześniej ukończonej próby do wnioskowania o nowej puli.

Źródła: [MoodleDocs 4.1, budowanie quizu i pytania losowe](https://docs.moodle.org/401/en/Building_Quiz#Adding_a_random_question) oraz [bank pytań](https://docs.moodle.org/401/en/Question_bank). Założenia i stanowiska sprawdzono w dokumentacji; nie dokonano importu ani zmian w Moodle.
