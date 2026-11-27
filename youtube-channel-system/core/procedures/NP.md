# NP: Noteikumu pārskats

Maina sviru iestatījumus tikai pēc mērījuma: paaugstina, izņem, pieliek, atgriež; jauna versija; prognožu precizēšana.

Ieejas: NP1 (garantēts: PASE, GC).

## NP1 (sistēma) Mācīšanās apturēta?
Pārbauda, vai mācīšanās nav apturēta.
Lasa: macisanas_aptureta. Raksta: neko.
Tālāk: nav apturēta → NP2; ir apturēta → NP1a.
Kanons: §15.4

## NP1a (sistēma) Atlikts
Ziņo: pārskats atlikts, kamēr sistēma nav salabota; pārskatu ieliek atpakaļ rindā.
Lasa: neko. Raksta: izvade, notikumu_rinda.
Tālāk: ziņots → ATGRIEZ.
Kanons: §15.4

## NP2 (skripts) Dreifa pārbaude
Pārlasa kanonu; pārbauda vēsturi pret rakstīšanas vārtiem: katram skaitlim avots; katram publicētam video prognoze pirms publicēšanas; mērķiem visi lauki.
Lasa: komplekta_faili, nolasijumi, prognozes_zurnals, video_registrs, G. Raksta: zurnals, sistemas_raditaji.
Tālāk: defektu nav → NP3; ir defekti → NP2a.
Kanons: §15.4

## NP2a (sistēma) Uz labošanu
Defektus nodod labošanai: sistēmas zona sarkana, mācīšanās apturēta; pārskatu ieliek atpakaļ rindā pēc labojuma.
Lasa: neko. Raksta: sistemas_zona, macisanas_aptureta, notikumu_rinda, zurnals, izvade.
Tālāk: nodots → ATGRIEZ.
Kanons: §15.4

## NP3 (skripts) Kohortu tabula
Viena rinda katrai noteikumu versijai, svērta pēc unikālajiem; zudums pa rindu tipiem; iepakojuma un tēmu rādītāji.
Lasa: nolasijumi, video_registrs, noteikumi, prognozes_zurnals. Raksta: kohortas.
Tālāk: sastādīta → NP4.
Kanons: §2.4, §2.5

## NP4 (sistēma) Spriedums par iepriekšējo
Ja iepriekšējās versijas kohortā ir 300 unikālie: palīdzēja, nepalīdzēja vai nav skaidrs.
Lasa: kohortas, noteikumu_zurnals. Raksta: noteikumu_zurnals, pieradijumi.
Tālāk: spriests vai nav pietiekami datu → NP5.
Kanons: §4.7

## NP5 (sistēma) Priekšlikums
Katram noteikumam pierādījumi un viens priekšlikums: paaugstināt, paturēt, izņemt, pielikt; atgriezt versiju, ja nepalīdzēja. Zem parauga sliekšņa: nav pietiekami datu, nekādu izmaiņu. Izmaiņu vietas vispirms aizņem noteikumi, kas iedarbojas uz kanāla pirmajiem neizietajiem vārtiem.
Lasa: kohortas, pieradijumi, noteikumi, nisas_paka, hipotezes, testi, kanala_varti. Raksta: izmainu_piedavajums.
Tālāk: sagatavots → NP6.
Kanons: §4.7, §9.2

## NP6 (skripts) Robežas
Ne vairāk par 3 izmaiņām; ne vairāk par 12 aktīviem amata noteikumiem; izmaiņas tikai jauniem scenārijiem.
Lasa: izmainu_piedavajums, noteikumi. Raksta: izmainu_piedavajums.
Tālāk: ir izmaiņu priekšlikumi → NP7; izmaiņu nav → NP10.
Kanons: §4.7

## NP7 (pārbaudītājs) Neatkarīgs pārbaudītājs
Aģents ar tīru kontekstu pārbauda priekšlikumu pret datiem un kanonu.
Robeža: pēc otrās nepiekrišanas priekšlikums vairs netiek pārstrādāts; lemj īpašnieks.
Lasa: izmainu_piedavajums, kohortas, komplekta_faili. Raksta: parbauditaja_sledziens.
Tālāk: piekrīt → NP8; nepiekrīt pirmo reizi → NP5; nepiekrīt otrreiz: abi viedokļi iet pie īpašnieka → NP8.
Kanons: §2.7

## NP8 (īpašnieks) Īpašnieka lēmums
Īpašnieks lemj par katru izmaiņu.
Lasa: izmainu_piedavajums, parbauditaja_sledziens, ipasnieka_atbilde. Raksta: lemumi, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: vismaz viena pieņemta → NP9; visas noraidītas → NP10; nav atbildes → GAIDA.
Kanons: §15.3

## NP9 (sistēma) Jauna versija
Jauna noteikumu versija ar datumu; žurnāla rinda: kas mainīts, kāpēc ar skaitļiem, kohortas skaitļi pirms. Ja pārskatā mainīts vārtu slieksnis, tas tiek ierakstīts ar jauno avotu un datumu.
Lasa: izmainu_piedavajums, lemumi, noteikumi, slieksni, kohortas, pulkstenis. Raksta: noteikumi, slieksni, noteikumu_zurnals, zurnals.
Tālāk: ierakstīta → NP10.
Kanons: §9.2

## NP10 (skripts) Prognožu precizēšana
Bāzes vērtības no paša kohortām; diapazona platums no līdzšinējām kļūdām; cik bieži fakts trāpa diapazonā.
Lasa: prognozes_zurnals, kohortas. Raksta: kalibracija, sistemas_raditaji.
Tālāk: precizēts → NP11.
Kanons: §7.6

## NP11 (sistēma) Pārskata atskaite
Atskaite: kohortas, pierādījumi, izmaiņas vai nav pietiekami datu, nākamais pārskats.
Lasa: kohortas, izmainu_piedavajums, noteikumi, kalibracija. Raksta: atskaite, izvade, zurnals.
Tālāk: sagatavota → ATGRIEZ.
Kanons: §14
