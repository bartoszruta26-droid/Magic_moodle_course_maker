# 12.6. Jedno potwierdzenie a komplet potwierdzeń

**Cel:** sprawdzić, czy potwierdzenia obejmują wymaganą listę odbiorców oraz właściwą wersję załącznika. Ćwiczenie dotyczy fikcyjnej dokumentacji, nie podejmowania decyzji klinicznych.

W testowym przekazaniu Z2 zastępuje Z1. Lista wymaganych odbiorców na początku obejmuje A, B i C. Każdy wariant oceniaj według jawnie wskazanej listy.

| Zdarzenia | Co można potwierdzić? | Czego brakuje? |
| --- | --- | --- |
| A i B imiennie potwierdzili Z2. C potwierdziła wyłącznie Z1. | 2/3 wymaganych odbiorców potwierdziło zastępcę. | Potwierdzenia Z2 przez C. Jej potwierdzenie Z1 nie pokrywa tej luki. |
| A potwierdziła Z2 dwukrotnie, B i C nie odpowiedzieli. | 1/3 odbiorców, choć wpłynęły dwie wiadomości. | Potwierdzenia Z2 przez B i C. |
| A i B potwierdzili Z2; z konta zespołu wpłynęło „mamy Z2”. | 2/3 potwierdzeń imiennych. | Brak dowodu, że wiadomość zespołu obejmuje C. |
| Po zgodnej zmianie listy C zastąpiła D. A i B nadal są na liście; D potwierdziła Z2. | 3/3 dla nowej listy, przy zachowaniu tego samego pliku i tych samych ról A i B. | To nie potwierdza kompletności dla starej listy w jej pierwotnym terminie. |

**Pytanie kontrolne:** Czy trzy wiadomości dla Z2 to zawsze trzy wymagane potwierdzenia? Nie. Licz unikalnych wymaganych odbiorców, dla właściwej wersji i właściwej listy.

Zobacz też: [wycofanie załącznika a odbiór zastępcy](12_6_wycofanie_zalacznika_a_odbior_zastepcy.md).
