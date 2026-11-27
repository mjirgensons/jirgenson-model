# KI: Komandas ietvars

Pirms katras komandas pārliecinās, ka modelis ir ielādēts, nemaināmais slānis nav mainīts, konteksts nav zudis un darbība ir atļauta.

Ieejas: KI1 (garantēts: notikums).

## KI1 (sistēma) Nolasa modeli
Nolasa pilnībā kanonu YouTube kanāliem (§0 līdz §17) un darba promptu: sesijas pirmajā komandā, pēc konteksta saspiešanas un pēc enkura termiņa. Pārējās komandās pietiek ar atzīmi, ka šajā sesijā tas ir izdarīts; kontrolsummas pārbauda vienmēr.
Lasa: komplekta_faili. Raksta: kanons_ok.
Tālāk: nolasīts → KI2.
Kanons: §15.4

## KI2 (skripts) Kontrolsummas
Salīdzina nemaināmā slāņa failu kontrolsummas ar pierakstītajām.
Lasa: komplekta_faili, kanons_ok. Raksta: kontrolsummas_ok.
Tālāk: viss ir un sakrīt, kanāla mape ir → KI4 [garantē: INIT]; viss ir un sakrīt, kanāla mapes vēl nav → KI8a; kāds fails trūkst, ir nogriezts vai nesakrīt → KI3.
Kanons: §15.6

## KI3 (sistēma) Apstājas
Viens teikums īpašniekam; darbs netiek turpināts. Ja kanāla mape ir: incidents žurnālā, sistēmas zona sarkana, labošana ieliek rindā.
Lasa: neko. Raksta: ki_ok, zurnals, sistemas_zona, macisanas_aptureta, notikumu_rinda, izvade.
Tālāk: apturēts → ATGRIEZ.
Kanons: §15.4

## KI4 (sistēma) Enkura pārbaude
Nolasa enkuru, pases versiju un pēdējo žurnāla ierakstu; pārbauda, vai tie sakrīt un vai enkurs nav vecāks par noteikto laiku.
Lasa: enkurs, enkurs_laiks, pase_versija, zurnals, pulkstenis. Raksta: neko.
Tālāk: sakrīt un nav novecojis → KI6; nesakrīt vai novecojis → KI5.
Kanons: §15.4

## KI5 (sistēma) Pārbūvē enkuru
Pārbūvē enkuru no failiem (pase, noteikumi, zonas, žurnāls, noparkotie jautājumi).
Lasa: pase_versija, noteikumi, sistemas_zona, zonu_stavoklis?, zurnals, gaida_ipasnieku, pulkstenis. Raksta: enkurs, enkurs_laiks, zurnals.
Tālāk: faili savstarpēji saskan → KI6; faili nesaskan → KI3.
Kanons: §15.4

## KI6 (sistēma) Atļauju pārbaude
Pārbauda, vai notikumam vajadzīgā darbība ir atļauta šajā patstāvības līmenī.
Lasa: notikums, atlaujas, patstavibas_limenis. Raksta: neko.
Tālāk: atļauta → KI8; nav atļauta → KI7.
Kanons: §15.6

## KI7 (sistēma) Atļaujas jautājums
Noparko jautājumu īpašniekam kopā ar sākotnējo notikumu; darbība pagaidām netiek veikta. Atbildi apstrādā AP3, un tikai pēc jā notikums atgriežas rindā.
Lasa: notikums. Raksta: gaida_ipasnieku, ki_ok, notikumu_rinda, zurnals, izvade.
Tālāk: jautājums noparkots → ATGRIEZ.
Kanons: §15.3

## KI8 (sistēma) Sistēmas zona
Pārbauda sistēmas zonu; ja sarkana, atļauj tikai mērīt, ziņot un labot.
Lasa: sistemas_zona, kontrolsummas_ok. Raksta: macisanas_aptureta, ki_ok.
Tālāk: ietvars izpildīts → ATGRIEZ.
Kanons: §15.4

## KI8a (sistēma) Pirmā palaišana
Kanāla mapes vēl nav: ietvars izpildīts; atļauts tikai process Sākums.
Lasa: kontrolsummas_ok. Raksta: ki_ok.
Tālāk: ietvars izpildīts → ATGRIEZ.
Kanons: §15.6
