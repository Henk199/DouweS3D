# Douwe-S R4 — 04_Opbouw

Werkvlakken in mm vanaf AP, +X voor, +Y BB, Z boven BL. Nominale peilen
8300/11000/13700/16500 uit SC4458-110-02 FINAL, FR9–18 en hoofdvolume
5400–11700 × ±4800 als R3 (`opbouw.md`). Naam Accommodatie_Onder behouden
voor de voetcorrectie door bouw.py. Geen interieur, trappen, glas, plaat-
of profieldikte. Kaders zijn vlakke ringen. Geen productie- of snijmaten.

## Kalibratie en accommodatie

PDF-punten na rotatie 270° volgens bron4.py. Op SC4458-260-09B (7)
u FR9/18 en v CL op Maindeck 252,299/376,679 en 831,42; Boatdeck
308,279/432,599 en 225,48; Bridge 617,339/741,719 en 244,80.
Dus circa 19,74 pt/m. SC4458-300-01 (8) Maindeck 1048,559/1285,859
en 612,06; Bridge 129,599/366,899 en 615,42: 37,67 pt/m.

- Beide lagen front Y ±3000 (1800 uit de hoek) en CL. Zijkanten X
  5400+1685 en 11700−1323; onder BB alleen voorste, onder SB ook
  X 9064 (7: rechthoek u 319,62–329,52; 8: 1180,079–1198,919).
  Daarmee vervalt GA-profiel met twee per laag SB; GA-plan drie SB en
  één BB bevestigd, niet exact dezelfde harten. 12× nr.10 en 2× nr.12,
  wand 502/402 × 682 R126, licht 450/350 × 630. Remark 1 ‘1600 above
  top of inner bottom’ per laag als boven lokaal dek gelezen (GA-harten
  circa +1565). Nr.11 hoort bij Tweendeck, niet deze opbouw.
- Extra ongenummerd achtersymbool bij change room op 7 ontbreekt op 8
  en in telling, niet uitgesneden. Achterdeuren alleen referentielijnen:
  onder 8 draaicirkel 26,4 pt vanaf v 727,86 (7 geeft afwijkend
  scharnier); boven 7 v 250,56–264,42. Geen bevestigde hoogtes.

## Stuurhuis

7 en 8 stemmen overeen: rechte zijden ±3500, FR17 X11000, wang naar
FR18 van |Y|2235 naar 1450 (7 v 200,70–216,18), scherm tot 4800
(150,06). Dit vervangt de R3 taps toelopende zijden en negen GA-frontlichten.
A-A/B-B: knik +900, onderkant +1234, schuin 952, voor 15°, zijde 7°;
achter 7° ook in lijn met GA 4E059. Wang volgt beide frontknikken met
zijdelingse uitloop 93,5 per 952 uit nr.1; rechte extrapolatie tot dak.
Scherm 4 doorgetrokken over hele hoogte; verticale beëindiging niet bemaat.

- Detail 1–9 leidend, R126 en rand 26, nr.1 drieluik 2807→2994
  met midden 937 en stijlen circa 20. Nr.2 gecentreerd op wang,
  nr.3 vanaf 3500−173−1055 met uitloop 171 uit helling detail,
  nr.4 buitenkant op v154,14. Nr.5 eindigt 240 vóór FR17 (afgerond);
  6–8 starten op u668,639/645,959/622,259. Detail 952 breed bij
  6/7 i.p.v. lijst 1000, conform plansymbolen. Nr.9 binnenrand circa
  1600 uit plan; kleine kromming onderrand niet overgenomen. Lijst
  vraagt definitieve bevestiging; posities en hellingen zijn reconstructie.
- Beide deuren getekend op 7/8, hart X9550 uit u689,399–709,199.
  GA 100-05 SB 49C00–0A en 49C0E–10 volgens R3 (AP −116,19671,
  BL 195,21916, factor 5400/12,06228), +76 in X, zelfde hoogte en
  deurlicht toegepast BB. Deurblad volgt wandknik, geen beslag.

Venv-mock: 59 vlakken, 3652 driehoeken; geldig, projectieoppervlak
behouden en geen nuloppervlak in 3D. Geen Blender- of dekpassingstest.
