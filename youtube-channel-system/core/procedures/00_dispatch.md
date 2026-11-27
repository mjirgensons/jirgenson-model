# Kā izpildīt procedūras

Šīs procedūras ir ģenerētas no algoritma avota; labojumus izdara avotā, ne šeit. Valoda pagaidām ir latviešu; pakotne klientam tiks pārtulkota angliski beigās.

- Katru notikumu apstrādā galvenais cikls: `GC.md`. Tas vispirms izpilda komandas ietvaru (`KI.md`; mehānisko daļu dara `core/scripts/gate.py`), tad izvēlas procesu pēc maršrutēšanas noteikumiem un nolasa tikai tā procesa failu.
- Solis: darītājs iekavās. Sistēma ir Claude kanona un prompta ietvarā; skripts ir kods no `core/scripts/`; īpašnieks ir lēmums vai atbilde; pārbaudītājs ir atsevišķs aģents ar tīru kontekstu.
- ATGRIEZ: process beidzas, vadība iet atpakaļ pie izsaucēja. GAIDA: jautājums, soļa id, izsaukumu ķēde un sākotnējais notikums tiek ierakstīti `schedule.json` (waiting_owner); kad īpašnieks atbild, process atsākas šajā solī.
- Lasa ar jautājuma zīmi: solim jāstrādā arī tad, ja mainīgā vēl nav. Kur katrs mainīgais glabājas: `01_data.md`.
- Katrs solis ir atkārtojams: pirms pielikt ierakstu failā, kas tikai pieaug, pārbaudi, vai tāds jau ir.
- Vārti, sliekšņu kārtība, jautājumu noteikumi un piekļuves ceļu salīdzinājums: `02_reference.md`.

## Notikumi

| Notikums | Kas to rada | Kur nonāk |
|---|---|---|
| E_KOMANDA: sākt | īpašnieks | SA1, ja kanāla mapes nav; citādi IV1 |
| E_KOMANDA: jauns scenārijs | īpašnieks | VC0 |
| E_KOMANDA: publicēts / E_PUBLICETS | īpašnieks; KV1 un AT3 (pamana jaunu video kanālā) | VC14 |
| E_KOMANDA: rezultāti / E_NOLASIJUMS | īpašnieks; VC16 (grafiks), AT1a (pārcelts), AT1c (piekļuves nav) | AT1 |
| E_KOMANDA: pārskats / E_PARSKATS | īpašnieks; AT15 (kohorta sasniegusi slieksni), NP1a un NP2a (atlikts), PM8 (noteikums atzīmēts) | NP1 |
| E_KOMANDA: mācies / E_MACIBU_TERMINS | īpašnieks; IV23, PM9, PM1a, NI9 (termiņš) | PM1 |
| E_NEZINAMS_RADITAJS | IV4, AT3 (datos lauks, kura katalogā nav) | PM1 |
| E_NEDELA | IV23, KV1 (nākamā nedēļa), KV6a (jaunais ritms) | KV1 |
| E_SARKANS | AT6 (parametrs iegājis sarkanajā) | KV2 |
| E_SARKANS_PARBAUDE | KV2e, KV2f (pēc katra nākamā nolasījuma) | KV2f |
| E_CETURKSNIS | IV23, KV3c | KV3 |
| E_MANEVRA_PUNKTS | KV4a, KV4b (manevra kontrolpunkta datums) | KV4b |
| E_MERKU_PARSKATS | īpašnieks; IV23 (termiņš), PM8 (mērķis atzīmēts) | KV5 |
| E_KOMANDA: pabeigt vai uzturēt | īpašnieks | KV6 |
| E_KONTROLES_TESTS | IV23, SP2 (nākamais termiņš) | SP2 |
| E_SISTEMA_SARKANA | GC6b, KI3, SA9, NP2a, SP2a, AT15 | SP1 |
| E_ENKURS | sesijas sākums, konteksta saspiešana, pulkstenis (noteiktais laiks) | SP4 |
| E_ATGADINAJUMS | jebkurš solis ar GAIDA; KI7; AP2 (nākamais atgādinājums) | AP2 |
| E_ATBILDE | īpašnieks atbild uz noparkotu jautājumu | noparkotais solis (process atsākas tur) |
| E_ATBILDE uz atļaujas jautājumu / E_KOMANDA: atļaujas | īpašnieks | AP3 |
| E_KOMANDA: jautājums | īpašnieks | AP1 |
| Atlikts notikums (jebkurš no augšējiem) | AP3 (pēc īpašnieka jā ieliek sākotnējo notikumu atpakaļ rindā) | tas pats apstrādātājs, kas sākotnējam notikumam |
| E_STOP / E_ATSAKT | īpašnieks | GC9 / GC1 (galvenajā ciklā) |

## Maršrutēšana (solis GC3), pēc prioritātes

1. Apturēšanas komanda: uzreiz GC9.
2. Kanāla mapes nav: atļauts tikai process Sākums (SA).
3. Vadības pase nav apstiprināta (pase_versija ir 0): atļauti tikai SA, IV ar NI, SP un AP. Jauni video nonāk auditā (IV3, IV4), nevis video ciklā; pārējie notikumi gaida rindā.
4. Sistēma ir sarkanā (sistemas_zona): drīkst tikai SP (labošana), AP (atbildes), AT (mērīšana) un KV1 (ziņošana). Viss pārējais tiek atlikts. Ja šajā laikā mērķa parametrs ieiet sarkanajā, īpašnieks to uzreiz redz atskaitē, bet rīcības priekšlikums (KV2) top tikai pēc labošanas.
5. Mērķa parametrs ir sarkans un protokols nav sākts: KV2 pirms jebkā cita (kanons §3.4).
6. Darbojas sarkanais protokols (iesaldets): VC pieņem tikai tēmas, kas iedarbojas uz sarkano parametru.
7. Pārējie notikumi pēc tabulas; ja gaida vairāki, vispirms tas, kas pieder augstāka ranga mērķim un sliktākai zonai (kanons §0.2, §3.5).

## Procesi

| Kods | Process | Ieejas | Fails |
|---|---|---|---|
| GC | Galvenais cikls | GC1 | `GC.md` |
| KI | Komandas ietvars | KI1 | `KI.md` |
| SA | Sākums | SA1 | `SA.md` |
| IV | Ieiešana vadībā | IV1, IV10 | `IV.md` |
| NI | Nišas izpēte | NI1 | `NI.md` |
| VC | Video cikls | VC0, VC14 | `VC.md` |
| AT | Atpakaļsaite | AT1 | `AT.md` |
| NP | Noteikumu pārskats | NP1 | `NP.md` |
| PM | Pašmācība | PM1 | `PM.md` |
| KV | Kanāla vadība | KV1, KV2, KV2f, KV3, KV4b, KV5, KV6 | `KV.md` |
| SP | Sistēmas pašvadība | SP1, SP2, SP4 | `SP.md` |
| AP | Atbildes, atgādinājumi un atļaujas | AP1, AP2, AP3 | `AP.md` |
