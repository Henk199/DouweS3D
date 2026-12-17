# Douwe-S — 04_Opbouw

Werkvlakken in mm, X vanaf AP naar voren, Y positief BB, Z boven BL. Geen
plaatdikten, glas, kozijnprofielen, dekken of trappen. Openingen zijn de
projectie van getekende contouren, geen bestelmaten of snijmaten.

## Bronnen en ijking

- SC4458-100-05 GA DWG, via `ga.data()` uit `ga.npz` (LINE en rechte
  LWPOLYLINE-segmenten). Factor `5400/12.06228` uit AP–FR9, AP u=-116.19671,
  FR9 u=-104.13443. Profiel BL v=195.21916, plan CL v=170.66438.
  Vooraanzicht CL u=112.92054 (4AABE, 4AACE), dezelfde BL en factor.
  Eén lijnstap is vaak circa 7,4 mm; geen millimeterprecisie claimen.
- SC4458-110-02 FINAL 07.10.23, `inspectie.page` 4 (blad 1/2, Model (2))
  en 3 (2/2, Model (3)), liggend gedraaid. **Vermeld:** dekpeilen
  8300 / 11000 / 13700 / 16500 en afstanden 2700 / 2700 / 2800.
  CL-profiel: v=391,98 / 347,70 / 303,42 / 257,52; 44,28 pt per 2700 mm.
  u=184,92 op FR9, u=288,24 op FR18: verschil 6300 mm.
  Blad 2 zoals `bouw.py`: u FR9 586,319 / 821,219 / 1001,939, 11,1 pt
  per 700 mm, CL v=847,605, 118,86 pt per 7500 mm. Dekranden niet
  zonder meer als wandvoet gebruikt. Geen foto's als maatbron.

## Interpretatie en conflicten

- **Lijnafgeleid:** GA-plan 4BB9C–E geeft X 5400–11696 en |Y| 4793.
  Vooraanzicht 4AA3B geeft 4793/4800. Beide lagen op FR9–18 en |Y| 4800
  gezet op basis van CL-profiel en doorlopende frontlijnen. 4AA3B begint
  zichtbaar pas op Z 9889; achter de voorliggende luiken is de wand tot
  8300 doorgetrokken. Achterwanden bruto; schachten, aansluitingen en
  doorgangen niet uitgewerkt. X 12489 (4954F) ligt vóór de wand, niet
  als accommodatiefront gebruikt.
- SB-profiel 4998A–499C5 geeft twee ramen per laag rond X 7145 en 9948.
  Onderste plan toont **drie** symbolen SB rond 7148, 9141 en 10578
  (4BBB6, 4C23F, 4BBB0) en één BB rond 10370 (4BBB3). Profiel gekozen
  vanwege gezamenlijke X/Z-informatie. Ook het onderste middenraam voor
  ligt in plan rond Y -185 (4C0F8), in aanzicht rond 0 (53C0A–C).
  Onderste frontrij: buitenlijn met gestippelde onderzijde; overige ramen
  binnenlijnen. Convexe omhulling van de per raam geselecteerde DWG-punten
  overbrugt streepjes en sluit hoeken met lijnstukken, zonder gekozen radius.
- Stuurhuis: GA 49547/49/4B/4C/50/52/56, 4E059, 4E076/78, 4E21A/229,
  4AA94/95. Knikken |Y| 2500 en 4500; achterbreedte half circa 3500
  naar 3700. Koppeling van aanzichten en rechte interpolatie tussen
  randen in `levels` zijn reconstructie, geen bemate uitslag. Achterlijn
  X 5215 op 16185 geïnterpoleerd uit 4E059. Bovenste achterbreedte
  3750 volgt kompasdekmaat; aansluiting van de overige randen op het
  afwijkende dekplan niet bevestigd. GA-knik 14681 en lijst 16185
  aangehouden; GA-deklijnen 13748 en 16489 vervangen door nominale peilen.
  CL-profiel 110-02 toont voor een andere helling (u 288,24 bij v 282,96
  naar circa 294 bij 261,36); GA leidend voor ruitband en helling.
- Negen voorruiten inclusief beide schuine wangen uit vooraanzicht.
  Schuin raam 49C11–13 in profiel niet nogmaals uitgesneden: de projecties
  geven geen eenduidige één-op-één koppeling met de twee wangruiten
  en de bovenlijnen liggen circa 100 mm uiteen. Vier SB-zijramen en
  deur met raam 49C00–10; deurblad in twee aansluitende vlakken door
  de knikhoogte, geen scharnier of opgelegde dikte. BB-zijwanden en
  achterzijde bruto, niet gespiegeld. Onbevestigde openingen niet invullen
  op basis van dit model.

Mockcontrole met venv/Shapely: 28 vlakken, 24 raamopeningen inclusief
deurraam, 406 driehoeken. Geldigheid, oppervlaktebehoud in projectie en
niet-ontaarde 3D-driehoeken getoetst. Geen Blender- of aansluitcontrole.
