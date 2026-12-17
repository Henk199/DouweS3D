# R4 – ruimdetails bij de FR105-variant

Alle maten in mm vanaf AP, CL en BL; +Y is BB. Werkmodel, geen snij- of lasplan.

## Sjorpunten

Bron: `Bron_R4/AI/SC4458-245-01 lashing hold arr.pdf` (index 6, 270°), langsschot BB met SB gespiegeld, doorsneden FR27 en FR115, Detail A, noten en stuklijst. Controle tegen SC4458-110-02 FINAL blad 2/2, langsschot 5600 uit CL. De stuklijst telt 67 LASHPOTs; de symbolen leveren onafhankelijk 2 × (18 + 10) + 7 + 4 = 67.

- Langsschotten Y ±5600: Z1800 FR29 t/m 97 stap 4; Z6750 FR29 t/m 101 stap 8. X = 18000 + (FR − 27) × 700. Geen extrapolatie tot de ruimuiteinden.
- FR27 X18000: Z1800 bij Y ±1220 en ±4504; Z6266 op CL en bij Y ±3956. Maatketen vanaf CL: 610 + 610 + 800 + 625 + 655 + 656 = 3956; plus 548 = 4504.
- FR115 X79600: Z1800 bij Y ±1220 en Z6750 bij Y ±1767 (1220 + 547).

Herleiding: in `bron4.lines(6)` liggen horizontale symboolassen van circa 4,5 PDF-punt (lijndikte 0,06) op v=375,06 en 238,56. FR27 u=122,459 en FR105 u=1628,219 geven 19,305 punten per spant. Op de dwarsaanzichten liggen de assen rond u=329,339 en 381,119 (CL), binnen circa 2 mm van bovenstaande maatketens. Maattekst gaat vóór plotresolutie; vooral FR27 boven niet gelijkstellen aan de langsrij.

Detail A: afgeronde referentieopening 139 × 254 R52. Op de langsschotten is ook de dwarse profielboog van de webuitsparing getekend, R127 met middelpunt 20 buiten het schotvlak. Geen afleiding van potdiepte, plaatdikte, lasvorm of beslag. De dwarsaanzichten verwijzen naar A, maar noot 2 noemt alleen langsschotten: op de dwarsschotten uitsluitend de frontcontour. Noot 1 laat de werkelijke opening afhangen van het product. Daarom alleen mesh-randen, geen gaten of overlappende vlakken op de R3-wanden.

## Tankbank en aansluiting

SC4458-110-02 FINAL 1/2 (CL, spantafstand), 2/2 (langsschot en bakdek, Y4750/2750 en Z3750), R3 `bouw.py` met GA-ruim en SC4458-245-01 Fr.115. Gekozen sprong FR105 X72600 tot FR115 X79600: 7000. Boordmeting 7040 (+40); meetvlakken onbekend, geen verschuiving of herschaling. Het afwijkende GA-profiel (FR106) is niet gevolgd.

R3 heeft tanktop, lage bank, hoge zijwand, overgang en eindschot tot Z7099,9626 al. Nieuw: twee halve schotvlakken FR115 vanaf die rand tot `main_z`, exact aansluitend op |Y|=2749,4719 uit R3. FR115 toont het schot tot nominaal Z7800; plaatselijke dekhoogte volgt R3. De aanduiding Z7100 is **SIDE STRING**, geen bewijs voor een doorlopend bankdeksel. Het 700-vak tussen |Y|≈2050 en 2750 en de lijn Z5000 zijn daarom alleen als doorsnedelijnen opgenomen. Geen nieuwe banktop, geen verlenging van deze sectie tot FR105 en geen omzetting van webafrondingen naar ruimhoeken.

## Integratie

Na de R3-ruimlus en vóór het objectregister: `ruim4.build(mesh, surface, line, group, ref, main_z, bak_z)`. Groep `09_Ruimdetails` ook opnemen in de exportselectie. HTML moet losse mesh-randen verwerken om de 67 sjorcontouren te tonen; alleen driehoeken volstaan niet. De vier referentielijnen via `line` blijven in de bestaande brongroep. Geen aanpassing van bestaande objecten vereist.
