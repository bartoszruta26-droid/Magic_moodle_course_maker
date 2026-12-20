# 2.4. Kto podał informację, a kogo ona dotyczy?

**Cel:** rozdzielić osobę, do której wywiadu należy wpis, opisywanego krewnego oraz osoby przekazujące i zapisujące informację.

## Teoria

W wywiadzie rodzinnym można opisywać krewnego, którego w ogóle nie było przy rozmowie. W modelu HL7 FHIR R5 pole `FamilyMemberHistory.patient` wskazuje osobę, do której wywiadu należy wpis. Pole `relationship` określa pokrewieństwo opisywanej osoby względem niej. Z kolei `participant.actor` wskazuje uczestnika czynności związanych z wywiadem, a `participant.function` opisuje jego rolę. Rola uczestnika nie mówi, że stan dotyczył właśnie jego.

## Przykład rozwiązany

W fikcyjnym wywiadzie Leny jej ojciec mówi o stanie zdrowia babci Leny. Notatkę wprowadza pielęgniarka. Wywiad należy do Leny, opisywaną krewną jest babcia, źródłem relacji jest ojciec, a pielęgniarka jest osobą zapisującą. Zdania „ojciec miał ten stan” i „pielęgniarka potwierdziła rozpoznanie” dokładają twierdzenia, których relacja nie zawiera.

## Ćwiczenie samodzielne

W fikcyjnym wywiadzie Jana siostra opowiada o stanie zdrowia ich matki. Pracownik dokumentacji przepisuje notatkę, ale nie rozmawia z matką. Wskaż: (1) osobę, do której wywiadu wpisać informację, (2) opisywanego krewnego, (3) źródło relacji, (4) osobę zapisującą. Zaproponuj jedno zdanie, które nie zamienia relacji w potwierdzone rozpoznanie.

## Odpowiedź i uzasadnienie

1. Jan; 2. matka Jana; 3. siostra Jana; 4. pracownik dokumentacji. Przykład: „W wywiadzie rodzinnym Jana siostra podała informację o stanie zdrowia ich matki; wpis sporządzono na podstawie tej relacji”. Bez dodatkowego dowodu nie oznaczamy stanu jako niezależnie zweryfikowanego. Ćwiczenie dotyczy opisu ról, nie kodowania pełnego zasobu ani oceny klinicznej.

Źródło: [HL7 FHIR R5, FamilyMemberHistory — patient, relationship i participant](https://hl7.org/fhir/R5/familymemberhistory-definitions.html).
