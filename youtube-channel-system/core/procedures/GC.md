# GC: Galvenais cikls

Pieņem notikumus, izpilda ietvaru, šķiro, izsauc procesu, pārbauda izvadi, ieraksta, atbild.

Ieejas: GC1 (garantēts: nekas).

## GC1 (sistēma) Gaida notikumu
Gaida notikumu: īpašnieka komanda, termiņš no grafika vai datu notikums. Sesijas sākumā vispirms: ja iepriekšējais process ir palicis iesākts (sesija pārtrūka), tā notikums tiek ņemts no jauna; tad nokavētie termiņi. Neveiksmju skaitītāju noliek uz nulli.
Robeža: cikls ir bezgalīgs ar nolūku: solis gaida nākamo notikumu.
Lasa: notikumu_rinda?, aktivais_process?, ipasnieka_komanda, pulkstenis. Raksta: notikums, neveiksmju_skaits.
Tālāk: apturēšanas komanda → GC9; jebkurš cits notikums → GC2.
Kanons: §0.2

## GC2 (sistēma) Komandas ietvars
Izpilda komandas ietvaru (vārti, kontrolsummas, enkurs, atļaujas, sistēmas zona).
Izsauc: KI.
Lasa: notikums, ki_ok. Raksta: neko.
Tālāk: ietvars izpildīts, kanāla mape ir → GC3 [garantē: INIT]; ietvars izpildīts, kanāla mapes vēl nav → GC3a; ietvars apturēja darbu → GC8 [garantē: izvade].
Kanons: §15.4

## GC3 (sistēma) Šķirošana
Šķiro: kuram mērķim notikums pieder, kurā zonā ir parametrs, vai tas ir svarīgāks par iesākto; izvēlas procesu pēc maršrutēšanas noteikumiem un pieraksta to kā iesāktu. Ja teiktais atbild uz noparkotu jautājumu, atjauno tā notikumu un izsaukumu ķēdi, un maršruts ir noparkotais solis. Ja nav skaidrs, vai tā ir atbilde vai jauna komanda, pārjautā.
Lasa: notikums, G?, zonu_stavoklis?, sistemas_zona, iesaldets, macisanas_aptureta, pase_versija, gaida_ipasnieku. Raksta: marsruts, notikums, aktivais_process, zurnals.
Tālāk: maršruts izvēlēts → GC4.
Kanons: §0.2, §3.5

## GC3a (sistēma) Pirmā palaišana
Kanāla mapes vēl nav: maršruts ir Sākums (SA1); citas komandas pagaidām netiek pieņemtas.
Lasa: notikums. Raksta: marsruts.
Tālāk: maršruts ir Sākums → GC4.
Kanons: §11

## GC4 (sistēma) Izpilda procesu
Izpilda izvēlēto procesu no tā ieejas soļa vai atsāk noparkoto soli. Process atgriežas, kad ir pabeigts vai kad noparko jautājumu īpašniekam.
Izsauc: SA, IV, VC, AT, NP, PM, KV, SP, AP.
Lasa: marsruts. Raksta: izvade.
Tālāk: process atgriezies vai gaida īpašnieku → GC5 [garantē: INIT].
Kanons: §0.1

## GC5 (skripts) Izvades pārbaude
Pārbauda izvadi: prompta pašpārbaudes saraksts; skripts salīdzina katru skaitli un datumu ar datu failiem. Noteikumu maiņai, mērķu maiņai un sarkanajam protokolam neatkarīga pārbaude notiek pašā procesā (NP7, IV21b, KV2c1).
Robeža: pēc otrās neveiksmes pēc kārtas darbs iet uz GC6b, nevis atpakaļ uz GC6.
Lasa: izvade, nolasijumi, prognozes_zurnals, G?, noteikumi, zurnals, neveiksmju_skaits. Raksta: izvade_ok, neveiksmju_skaits.
Tālāk: kārtībā → GC7; kļūda, pirmā reize → GC6; kļūda, otrā reize pēc kārtas → GC6b.
Kanons: §15.2, §15.4

## GC6 (sistēma) Labo izvadi
Diagnoze secībā: dati, aprēķins, noteikumu versija, kanons; izlabo izvadi.
Lasa: izvade, nolasijumi, noteikumi. Raksta: izvade, zurnals.
Tālāk: izlabots → GC5.
Kanons: §15.4

## GC6b (sistēma) Incidents
Reģistrē incidentu; sistēmas zona kļūst sarkana; mācīšanās apturēta; labošana ieliek rindā; īpašniekam tiek pateikts tikai tas, kas ir pārbaudīts.
Lasa: izvade. Raksta: sistemas_zona, macisanas_aptureta, notikumu_rinda, aktivais_process, zurnals, izvade.
Tālāk: reģistrēts → GC8.
Kanons: §15.4

## GC7 (sistēma) Ieraksts
Ieraksta notikumu vadības žurnālā, pārbūvē enkuru, pieraksta izmaksas, noņem iesāktā procesa zīmi. Izmaiņas, kam vajag īpašnieka jā, to jau ir saņēmušas procesā.
Lasa: izvade, izvade_ok, pulkstenis. Raksta: zurnals, enkurs, enkurs_laiks, izmaksas, aktivais_process.
Tālāk: ierakstīts → GC8.
Kanons: §15.6

## GC8 (sistēma) Atbilde
Atbild īpašniekam viņa valodā: rezultāts pirmajā teikumā; jautājums, ja process gaida.
Lasa: izvade, valoda?. Raksta: neko.
Tālāk: atbildēts → GC1.
Kanons: §15.3, §15.7

## GC9 (sistēma) Apturēts
Apturēšana: visi nolasījumi un mācības pēc grafika izslēgti; ieraksts žurnālā, ja kanāla mape ir; sistēma atbild tikai uz atsākšanas komandu.
Lasa: pulkstenis. Raksta: zurnals, notikumu_rinda.
Tālāk: īpašnieks atsāk → GC1.
Kanons: §15.6
