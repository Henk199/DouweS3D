# Douwe-S — uitrusting, open werkvlakken

`uitrusting.build(mesh,surface,line,group,ref)` werkt in mm, X vanaf AP naar voor, Y naar BB, Z boven BL. Alleen `06_Uitrusting` bevat vlakken. De callback `line` zet projecties in de niet-exportgroep. Geen solids, vrijgave, constructiecontrole of geverifieerde passing.

## Constructiematen
SC4458-110-01 NORMAL FRAME (SB mirror view) en SC4458-110-02 FINAL 07.10.23 blad 2/2, langsschot 5600 OFF CL PS, bekeken via `inspectie.page(2)` en `page(3)`. Blad 1/2 (`page(4)`) toont de afwijkende eindzones in hartdoorsnede en hoofddekplan.

- Vermeld: 5600 uit hart, 16 DH36, TOP OF COAMING 9300 a.BL, 440×30 DH36, railreferentie 6010, CL.1/2 FB150×20 DH36 en 2×500. Geïnterpreteerd als buitenwaartse stroken op nominale hoogten 9300, 8800, 8300; geen plaatdiktes geëxtrudeerd. Railhart alleen op topvlak; raildoorsnede, rijhoogte en eindstops niet overgenomen.
- Werkgrenzen X 22900–73080 conform gangboord in `bouw.py`, niet de uiteinden van het luikhoofd. Onderzijde Z 7830,56 via dezelfde lineaire dekhelling (7800 + 50×1100/1800). Aangenomen doorlopend binnen deze grenzen. Geen invulling van overgangen, afgeronde uiteinden, aansluitingen, dwarshoofden of plaatselijke onderbrekingen.

## Lijn-afgeleid, niet bemaat
SC4458-100-05 originele GA DWG via `ga.data()` / `ga.npz`. Schaal `5400/12.06228`, oorsprong profiel (−116.19671; 195.21916) als in `bouw.py`; planhart handle 4B79A, bakhart 4B852. Decimalen hieronder zijn tekenwaarden, geen maattoleranties.

- Tien velden van de gesloten pontonluiken, profiel 49530 t/m 49354 (expliciete reeks in `seams`), bovenzijde 49243 en 494EA–494F0, laatste kop gestippeld 49354–49356. X circa 17837–79704, Z 9289–9889. Plan 4A2B4–4A2BB geeft Y +5748/−5741; dwarsaanzicht 4AAD9/4AADA geeft breedte 11459 tegen plan 11489. Plan gekozen; geen symmetriecorrectie. Aangenomen vlakke rechthoekige buitenhuid op basis van beide aanzichten; geen bodem, tussenkoppen, voegbreedte, afdichtingen of gestapelde alternatieve standen. GA-onderrand ligt 11 mm onder nominale constructietop; bronnen niet kunstmatig uitgelijnd.
- Twee dubbele bolders op de bak: Y circa ±1970 uit 51D40/51F0E. Ronde mantel afgeleid uit bovenaanzicht (o.a. 51D3F/51D4E); assen X circa 88715 en 89593, breedtes 333 en 326 uit gestippelde zijlijnen 51C20/51C1B en 51C38/51C30. Dezelfde profielhoogten voor beide paren aangenomen, Z 10089–10852 vanaf 51BC5 tot getekende bovenrand. Plan verschoven via 4A8CC–4A3DC geeft circa 19 mm verschil in X; profiel leidend. Geen voet, dwarspennen, kopdetail of lokale dekpassing.

## Alleen bronlijnen
Luikenkraan, voormast, achtermast, anker, ankerlier en beslag: geselecteerde handlebereiken staan in `trace`-aanroepen en objectbron. Profielen op Y=0, bakplan op Z=0, mastdwarsaanzicht op X van 532E0 met hart 53447. Dit zijn **projectievlakken**, geen montageposities. Onvoldoende bevestigde dwarsdoorsneden, portaalbreedten, fundaties, diepte van het anker en hijsgeometrie voor verdere vlakken. Geen gegiste mastdiameters.

Alleen rechte GA-segmenten, inclusief mogelijke hulp- en streeplijnen; bogen en splines ontbreken. Exact gelijke segmenten ontdubbeld en aansluitende lijnen verbonden. Korte losse paden bij achtermast en ankerlier onder 150 mm en in bakplan onder 300 mm weggelaten om het objectaantal te beperken. Dit zijn selectiedrempels, geen scheepsmaten.

Mocktest met project-Python en Shapely: 44 vlakobjecten en 1114 lijnobjecten; namen uniek, coördinaten eindig, polygonen geldig en driehoeksoppervlakken gecontroleerd. Geen Blender-run.
