# Douwe-S R6 — hekdetails

`hek6.build(mesh,surface,line,group,ref,main_z,bak_z)` gebruikt mm vanaf AP, CL (+BB) en BL. Bron SC4458-100-05 DWG via `ga.data()`, factor 5400/12.06228. Oorsprongen profiel (−116.19671; 195.21916), plan (−116.19671; 170.6644), dwars (112.92054; 195.21916). Alle maten zijn aflezingen, geen fabricagematen. Handles staan per object in `bron`.

## 19_Hekdetails
- Twee open casingvlakken: rechte planlijnen 4A3AA en 4A3A9 gecombineerd met profiel 49580/4C42F en 49517. Alleen vanaf Z 9341; achter tot de knik 10985, voor tot 13459. Ongewijzigde breedte over deze hoogte is een interpretatie. Geen verbinding met dek of doorgetrokken breedte naar de schoorsteenkap.
- Navigatiebalk: profiel 533CA/533BF en dwars 5346C/D op Z 18630 en 18830, open rechthoekige mantel. Steunlijnen en scannercontouren in dwarsvlak X 6526 van 532E0; SB-langsprofiel op Y −2015 van 5370C. Koppeling via onderzijde scanner Z 20126 en voet Z 20081. BB heeft een ander peil. Alleen losse kanten, geen apparaatvolume of bevestiging. De lichtassen van `mast4` blijven leidend voor de lichten.
- Dakplatform: rechte bovenranden 49D1A en 4ABDD op Z 18067 als vlak gecombineerd; hoekvorm en dikte onbekend.

## Alleen in de referentiegroep
Het hoofddekplan rond de casing volgt `main_z`. Schoorsteen, uitlaat, vrijevalboot met lanceerframe en tweede boot met stoelen en vermoedelijke davit zijn afzonderlijke selecties uit het zijaanzicht op Y=0. Dit is geen onderbouwde montagepositie. De planlijnen bij de voet bepalen niet de breedte van de kap of de ligging van de boten. Daarom geen export van deze profielen en geen verzonnen doorsneden. Alleen rechte DWG-segmenten; bogen, onderbrekingen en overlappende symbolen kunnen de contour onvolledig maken. Geen passing- of constructiecontrole.
