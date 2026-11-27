# KV: Kanāla vadība

Nedēļas kontroles atskaite, sarkanais protokols, ceturkšņa pārskats, manevrs, mērķu pārskats, pabeigšana vai uzturēšana.

Ieejas: KV1 (garantēts: PASE, GC); KV2 (garantēts: PASE, GC); KV2f (garantēts: PASE, GC); KV3 (garantēts: PASE, GC); KV4b (garantēts: PASE, GC); KV5 (garantēts: PASE, GC); KV6 (garantēts: PASE, GC).

## KV1 (skripts) Kontroles atskaite
Panelis (parametrs, mērķis, tagad, kļūda, tendence, zona); cik parametru katrā zonā; pie kuriem vārtiem kanāla video apstājas; plāns pret faktu; divas prognozes; bīstamākais notikums ar datumu; neatbildētie jautājumi; rezerve; izmaksas. Secība pēc informācijas ranga. Ja kanālā ir video, kura reģistrā nav, ieliek rindā publicēšanas ierakstu. Ieplāno nākamo nedēļu.
Lasa: G, S, E, zonu_stavoklis, plani, nolasijumi, prognozes_kanals, gaida_ipasnieku, rezerve, kalibracija, izmaksas, rezims, sistemas_zona, kanala_dati, video_registrs, kanala_varti, piekluves_cels, pulkstenis. Raksta: prognozes_kanals, bistamakais_notikums, atskaite, izvade, zurnals, notikumu_rinda.
Tālāk: sagatavota → ATGRIEZ.
Kanons: §14, §4.4, §3.7, §7.7

## KV2 (sistēma) Tūlītēja bīstamība?
Sarkanais protokols, 1. solis: vai ir tūlītēja bīstamība (platformas brīdinājums, likums, obligātas saistības).
Lasa: notikums, zonu_stavoklis, kanala_dati. Raksta: zurnals.
Tālāk: ir → KV2a; nav → KV2b.
Kanons: §3.4

## KV2a (īpašnieks) Ziņo nekavējoties
Ziņo īpašniekam nekavējoties; aizsargdarbība ir viņa rokās.
Lasa: ipasnieka_atbilde. Raksta: lemumi, izvade.
Tālāk: pieņemts zināšanai → KV2b; nav atbildes: protokols turpinās → KV2b.
Kanons: §3.4

## KV2b (sistēma) Iesaldē otršķirīgo
Iesaldē otršķirīgo darbu; ja sarkanie ir vairāki, pirmais ir tas, kas draud ar tuvāko neatgriezenisko zaudējumu, tad pēc mērķa ranga.
Lasa: zonu_stavoklis, G, bistamakais_notikums. Raksta: iesaldets, zurnals.
Tālāk: iesaldēts → KV2c.
Kanons: §3.4

## KV2c (sistēma) Rīcības priekšlikums
Sviras, kas iedarbojas uz sarkano parametru, vispirms pie pirmajiem neizietajiem vārtiem; atļauta darbību pakete; pārbauda sviru mijiedarbību.
Lasa: sviras, raditaju_kede, noteikumi, hipotezes, zonu_stavoklis, kanala_varti. Raksta: sarkana_plans, izvade.
Tālāk: sagatavots → KV2c1.
Kanons: §3.4, §4.7

## KV2c1 (pārbaudītājs) Neatkarīgs pārbaudītājs
Aģents ar tīru kontekstu pārbauda rīcības priekšlikumu pret datiem un kanonu; slēdziens iet pie īpašnieka kopā ar priekšlikumu.
Lasa: sarkana_plans, nolasijumi, zonas, komplekta_faili. Raksta: parbauditaja_sledziens.
Tālāk: slēdziens pievienots → KV2d.
Kanons: §2.7

## KV2d (īpašnieks) Apstiprina rīcību
Īpašnieks apstiprina vai maina rīcību.
Lasa: sarkana_plans, parbauditaja_sledziens, ipasnieka_atbilde. Raksta: lemumi, plani, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: apstiprina → KV2e; maina → KV2c; nav atbildes → GAIDA.
Kanons: §15.3

## KV2e (sistēma) Incidenta atskaite
Incidenta atskaite; izejas nosacījums: parametrs atgriezies vismaz dzeltenajā pēc izejas sliekšņa; pārbaude pēc katra nākamā nolasījuma.
Lasa: sarkana_plans, zonas, pulkstenis. Raksta: atskaite, zurnals, notikumu_rinda, izvade.
Tālāk: sagatavota → ATGRIEZ.
Kanons: §3.3, §3.4

## KV2f (skripts) Izejas pārbaude
Pārbauda izejas nosacījumu; ja izpildīts, atsaldē darbu un pieraksta; ja nav, ieplāno nākamo pārbaudi.
Lasa: zonu_stavoklis, zonas, nolasijumi. Raksta: iesaldets, zurnals, izvade, notikumu_rinda.
Tālāk: izpildīts: atsaldēts → ATGRIEZ; nav izpildīts: protokols turpinās → ATGRIEZ; nav izpildīts pēc noteiktā nolasījumu skaita: rīcība jāpārskata → KV2c.
Kanons: §3.3, §3.4

## KV3 (sistēma) Ceturkšņa pārskats
Cikla 1. līdz 4. posma jautājumi; trīs nobīdes; plāns pret faktu; vai mainīt plānu vai režīmu.
Lasa: G, S, E, plani, faktori, nisas_virziens, prognozes_kanals, noteikumu_zurnals, sistemas_raditaji. Raksta: atskaite, izvade.
Tālāk: sagatavots → KV3a.
Kanons: §6, §9.6, §10

## KV3a (īpašnieks) Plāns vai manevrs
Īpašnieks: paturēt plānu, mainīt plānu vai sākt manevru.
Lasa: atskaite, ipasnieka_atbilde. Raksta: lemumi, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: paturēt → KV3c; mainīt plānu → KV3b; manevrs → KV4; nav atbildes → GAIDA.
Kanons: §9.2

## KV3b (sistēma) Pārstrādā plānus
Pieci jautājumi katram plānam, pāru pārbaude, atpakaļgaitas tabula; pases versija plus viens.
Lasa: G, sviras, apstakli, faktori, lemumi. Raksta: plani, pase_versija.
Tālāk: pārstrādāts → KV3c.
Kanons: §5.2, §12.5, §9.2

## KV3c (sistēma) Ieraksts un termiņš
Ieraksts žurnālā; nākamais pārskata termiņš.
Lasa: pulkstenis. Raksta: zurnals, notikumu_rinda.
Tālāk: ierakstīts → ATGRIEZ.
Kanons: §9.6

## KV4 (sistēma) Manevra projekts
Palaišanas nosacījumi kā izmērāmi notikumi; pieļaujamo kļūdu koridors ar kontrolpunktiem; izaugsmes manevrs tikai tad, ja nav sarkano parametru.
Lasa: G, zonu_stavoklis, lemumi, prognozes_kanals. Raksta: manevrs.
Tālāk: nav sarkano, vai tas ir atveseļošanās manevrs → KV4a; ir sarkanie un tas ir izaugsmes manevrs: atlikts → KV3c.
Kanons: §9.4, §9.5

## KV4a (īpašnieks) Apstiprina manevru
Īpašnieks apstiprina vai noraida manevru; apstiprinot mainās mērķu trajektorija un režīms.
Lasa: manevrs, ipasnieka_atbilde. Raksta: lemumi, rezims, G, pase_versija, notikumu_rinda, gaida_ipasnieku, izvade.
Tālāk: apstiprina → KV3c; noraida → KV3c; nav atbildes → GAIDA.
Kanons: §1.8, §9.5

## KV4b (skripts) Manevra kontrolpunkts
Fakts pret manevra koridoru šajā kontrolpunktā; ieplāno nākamo kontrolpunktu.
Lasa: manevrs, nolasijumi, G, pulkstenis. Raksta: zurnals, atskaite, izvade, notikumu_rinda.
Tālāk: koridorā → ATGRIEZ; ārpus koridora: pārskats ārpus kārtas → KV3; pēdējais kontrolpunkts sasniegts → KV4c.
Kanons: §9.4

## KV4c (sistēma) Manevrs pabeigts
Ieeja jaunajā režīmā, kā apstiprināts manevra plānā: režīms atkal ir līdzsvars; ieraksts.
Lasa: manevrs. Raksta: rezims, zurnals, izvade.
Tālāk: ierakstīts → ATGRIEZ.
Kanons: §9.4

## KV5 (sistēma) Mērķu pārskats
Reizi 6 līdz 12 mēnešos, vai kad mainījušies apstākļi vai prioritātes.
Lasa: G, lemumi, faktori. Raksta: izvade.
Tālāk: sagatavots → KV5a.
Kanons: §9.2, §9.6

## KV5a (īpašnieks) Vai mērķi mainās
Īpašnieks: vai mērķi vai to secība mainās.
Lasa: ipasnieka_atbilde. Raksta: lemumi, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: mainās → KV5b; nemainās → KV3c; nav atbildes → GAIDA.
Kanons: §1.2

## KV5b (sistēma) Mērķu maiņa
Izsauc ieiešanas vadībā mērķu daļu (no mērķu kandidātiem līdz pases apstiprinājumam); pieraksta mērķu maiņu.
Izsauc: IV:IV10.
Lasa: neko. Raksta: neko.
Tālāk: mērķu daļa pabeigta vai noparkota → KV3c.
Kanons: §1.8, §9.2

## KV6 (sistēma) Pabeigt vai uzturēt
Sērijas vai projekta beigas: kas uztur rezultātu; retāks ritms.
Lasa: G, plani, kalendars. Raksta: kalendars, izvade.
Tālāk: sagatavots → KV6a.
Kanons: §6 (8. posms)

## KV6a (īpašnieks) Apstiprina
Īpašnieks apstiprina jauno ritmu; grafiks tiek pārplānots.
Lasa: ipasnieka_atbilde. Raksta: lemumi, zurnals, notikumu_rinda, gaida_ipasnieku, izvade.
Tālāk: apstiprina → ATGRIEZ; noraida: ritms paliek līdzšinējais → ATGRIEZ; nav atbildes → GAIDA.
Kanons: §15.3
