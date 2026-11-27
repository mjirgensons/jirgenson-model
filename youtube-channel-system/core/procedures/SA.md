# SA: Sākums

Pirmā palaišana: kanāla mape, kontroles tests, atļaujas, piekļuve, patstāvības līmenis.

Ieejas: SA1 (garantēts: GC).

## SA1 (sistēma) Paskaidro
Pasaka īpašniekam, ko sistēma darīs un kādā secībā.
Lasa: ipasnieka_komanda. Raksta: izvade.
Tālāk: pateikts → SA2.
Kanons: §15.3

## SA2 (sistēma) Kanāla mape
Izveido kanāla mapi uz īpašnieka datora: tukša pase, reģistri, žurnāli, grafiks; no komplekta ieliek sākuma noteikumus, statistikas katalogu, avotu sarakstu, prasmes, sākuma normu paku, sākuma sliekšņus. Atļaujas sākumā: nekas nav atļauts; patstāvības līmenis: novērotājs; piekļuves nav; valoda ir tā, kurā īpašnieks uzrakstīja pirmo ziņu.
Lasa: komplekta_faili, ipasnieka_komanda, pulkstenis. Raksta: pase_versija, noteikumi, noteikumu_zurnals, statistikas_katalogs, avotu_saraksts, prasmes, prasmju_registrs, macibu_zurnals, nisas_paka, kalibracija, video_registrs, prognozes_zurnals, nolasijumi, hipotezes, testi, lemumi, zurnals, notikumu_rinda, gaida_ipasnieku, sistemas_raditaji, sistemas_zona, kontroles_tests, iesaldets, macisanas_aptureta, enkurs, enkurs_laiks, izmaksas, manevrs, aktivais_process, piekluves_cels, valoda, slieksni, atlaujas, patstavibas_limenis, piekluve_ok.
Tālāk: izveidots → SA3.
Kanons: §14

## SA3 (skripts) Kontroles tests
Izdzen kontroles testu ar zināmu atbildi (piecas ar nolūku ieliktas kļūdas), pirms īpašniekam tiek prasīts jebkas.
Lasa: komplekta_faili, pulkstenis. Raksta: kontroles_tests, sistemas_zona.
Tālāk: visas noķertas → SA4; kāda nav noķerta → SA9.
Kanons: §15.4

## SA4 (īpašnieks) Atļaujas
Prasa atļaujas: lasīt kanāla datus, analizēt, pētīt nišu, dot ieteikumus, rakstīt scenāriju; atsevišķi: automātiski nolasījumi un automātiska avotu apskate.
Lasa: ipasnieka_atbilde. Raksta: atlaujas, zurnals, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: lasīšana atļauta → SA4a; lasīšana nav atļauta → SA6; nav atbildes → GAIDA.
Kanons: §15.6

## SA4a (sistēma) Piekļuves ceļu salīdzinājums
Parāda trīs ceļus (pārlūks, API, rokas režīms): ko katrs var un ko nevar, ko vajag uzstādīt, cik svaigi ir dati; iesaka ceļu pēc īpašnieka situācijas un jautā, kā viņam ērtāk.
Lasa: atlaujas. Raksta: izvade.
Tālāk: parādīts → SA4b.
Kanons: §15.6, §15.8

## SA4b (īpašnieks) Izvēlas piekļuves ceļu
Īpašnieks izvēlas: pārlūks, API, abi vai rokas režīms. Izvēli vēlāk var mainīt.
Lasa: ipasnieka_atbilde. Raksta: piekluves_cels, lemumi, zurnals, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: pārlūks, API vai abi → SA5a; rokas režīms → SA6; nav atbildes → GAIDA.
Kanons: §15.3, §15.6

## SA5a (īpašnieks) Pieslēgšana
Sistēma ved īpašnieku soli pa solim cauri izvēlētā ceļa pieslēgšanai. Pārlūks: paplašinājums, ielogošanās, īstā kanāla izvēle. API: projekts, API ieslēgšana, piekrišana. Paroles un piekrišanu ievada tikai īpašnieks pats; sistēma tās neredz un neprasa.
Lasa: piekluves_cels, ipasnieka_atbilde. Raksta: zurnals, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: pieslēgts → SA5; neizdodas vai īpašnieks pārdomā → SA4b; nav atbildes → GAIDA.
Kanons: §15.6, §15.8

## SA5 (skripts) Piekļuves tests
Izmēģina izvēlēto ceļu ar vienu lasīšanas pieprasījumu un pārbauda, ka atvērtais kanāls ir tas, par kuru runā īpašnieks; platformā nekas netiek mainīts.
Lasa: kanala_dati, atlaujas, piekluves_cels. Raksta: piekluve_ok, zurnals.
Tālāk: izdodas → SA7; neizdodas: īpašnieks izvēlas citu ceļu → SA4b.
Kanons: §15.6

## SA6 (sistēma) Rokas režīms
Rokas režīms: dati tikai no īpašnieka (eksporti, ekrānuzņēmumi); pasaka, ko tas ierobežo.
Lasa: neko. Raksta: piekluve_ok, piekluves_cels, zurnals, izvade.
Tālāk: pierakstīts → SA7.
Kanons: §15.3

## SA7 (īpašnieks) Patstāvības līmenis
Īpašnieks izvēlas: novērotājs, padomdevējs vai operators.
Lasa: ipasnieka_atbilde. Raksta: patstavibas_limenis, zurnals.
Tālāk: izvēlēts → SA8; nav atbildes: paliek novērotājs → SA8.
Kanons: §15.6

## SA8 (sistēma) Uz ieiešanu vadībā
Pāriet uz ieiešanu vadībā.
Izsauc: IV.
Lasa: neko. Raksta: neko.
Tālāk: ieiešana vadībā pabeigta → ATGRIEZ.
Kanons: §11

## SA9 (sistēma) Sistēma sarkanā
Ziņo īpašniekam; darbs nesākas, kamēr pārbaudes nav salabotas; labošana ieliek rindā.
Lasa: neko. Raksta: sistemas_zona, macisanas_aptureta, notikumu_rinda, zurnals, izvade.
Tālāk: ziņots → ATGRIEZ.
Kanons: §15.4
