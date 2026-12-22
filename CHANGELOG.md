# Changelog

All notable changes to the cs2-osm-toolkit. The format is loosely based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project
follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- **Riga, Latvia**: zoning for Old Riga and the art nouveau quarter on the
  Daugava, with Ķīpsala and Pārdaugava across the river: 53,230 polygons and
  232 vector tiles, using the requested bounding box. Requested by
  @polspeter2504-dotcom (#167).
- **Bishkek, Kyrgyzstan**: zoning for the Soviet street grid of the centre, the
  railway that splits it and the newer districts on every side: 95,751 polygons
  and 152 vector tiles, using the requested bounding box. Requested by
  @Zaika1234 (#169).
- **Nantes, France**: zoning for the old centre and the Île de Nantes on the
  Loire, with Rezé and Saint-Herblain around it: 116,223 polygons and 168 vector
  tiles, using the requested bounding box. Requested by @Ynryo (#170).
- The collection now covers **102 cities in 40 countries**.

## [v3.7.0] — 2026-12-06 — Tall buildings no longer zoned as industry, plus 22 new cities

### Added

- **Ottawa, Canada**: zoning for Parliament Hill, the Rideau Canal and the city
  inside the Greenbelt, with Gatineau across the Ottawa River, read from both the
  Ontario and Quebec extracts: 181,071 polygons and 259 vector tiles, using the
  requested bounding box. Requested by @MatRanc (#138).
- **Budapest, Hungary**: zoning for Buda and Pest on both banks of the Danube,
  with Margaret and Csepel islands: 220,441 polygons and 401 vector tiles,
  using the requested bounding box (it came in lon/lat order and was flipped).
  Requested by @farrvince (#139).
- **Lafayette, USA**: zoning for downtown Lafayette and West Lafayette with
  Purdue across the Wabash River: 38,361 polygons and 122 vector tiles, using
  the requested bounding box. Requested by @mrtachyon (#143).
- **Abu Dhabi, United Arab Emirates**: zoning for the Corniche, the downtown
  island grid, Al Reem and Mina Zayed, with Al Lulu Island offshore, read from
  the GCC States extract: 14,562 polygons and 63 vector tiles, using the
  requested bounding box. OpenStreetMap has few buildings mapped there.
  Requested by @abdullamohdalshateri-lgtm (#144).
- **Nærbø, Norway**: zoning for the farmland of Jæren around Nærbø, out to Obrestad on the coast:
  3,253 polygons and 116 vector tiles, using the requested bounding box (it
  came in Web Mercator meters and was converted). Requested by
  @erikueland95-cmd (#145).
- **Petah Tikva, Israel**: zoning for Petah Tikva and the Segula industrial
  zone, out to Tel Aviv, Ramat Gan, Bnei Brak and Yarkon Park: 124,472
  polygons and 222 vector tiles, using the requested bounding box. Requested by
  @inon053838-tech (#146).
- **Carlsbad, USA**: zoning for Carlsbad Village, the beaches and lagoons, up to
  downtown Oceanside and inland toward Vista: 72,737 polygons and 97 vector
  tiles, using the requested bounding box. Requested by @cptjohnnyo (#149).
- **Dublin, Ireland**: zoning for the Liffey and the Georgian centre, from Phoenix
  Park to the Docklands and Dublin Bay: 188,454 polygons and 194 vector tiles,
  using the requested bounding box. Requested by @EoghanGibbons (#150).
- **San José de las Matas, Dominican Republic**: zoning for the mountain town in
  the foothills of the Cordillera Central: 306 polygons and 16 vector tiles,
  using the requested bounding box. OpenStreetMap has little land use mapped
  there. Requested by @MrAntontv (#151).
- **Nuremberg, Germany**: zoning for the walled Altstadt on the Pegnitz, out to
  Fürth in the west and Röthenbach in the east: 85,788 polygons and 186 vector
  tiles, using the requested bounding box (its longitudes came wrapped, -349 for
  11, and were unwrapped). Requested by @Killerken41 (#152).
- **Stavanger, Norway**: zoning for the harbour and old town, out to Hundvåg and
  the Hafrsfjord shore: 40,296 polygons and 191 vector tiles, using the
  requested bounding box. Requested by @JackRyker (#153).
- **Santo André, Brazil**: zoning for downtown Santo André with São Caetano, São
  Bernardo and the ABC Paulista industrial belt: 85,514 polygons and 94 vector
  tiles, using the requested bounding box. Requested by @MateusNasc22 (#154).
- **Dortmund, Germany**: zoning for the inner ring, Phoenix-See and the stadium,
  with the canal port and the university: 94,613 polygons and 171 vector tiles,
  using the requested bounding box. Requested by @Weetzel934 (#155).
- **Marrakech, Morocco**: zoning for the Medina, Gueliz and Hivernage and the
  neighbourhoods around them: 48,822 polygons and 111 vector tiles, using the
  requested bounding box. Requested by @elhkhaw1-ship-it (#156).
- **Asunción, Paraguay**: zoning for the historic centre and the bay on the
  Paraguay River, out to Lambaré and Fernando de la Mora: 166,654 polygons and
  108 vector tiles, using the requested bounding box. Requested by @carcareo (#157).
- **Newcastle, Australia**: zoning for the harbour and beaches, Stockton and
  Kooragang Island, inland to Wallsend: 18,340 polygons and 89 vector tiles,
  using the requested bounding box. Requested by @jkyeoman (#158).
- **Lisbon, Portugal**: zoning for the hills and the Tagus waterfront, from Belém
  and Monsanto to Parque das Nações: 98,910 polygons and 113 vector tiles, using
  the requested bounding box (it came in lon/lat order and was flipped).
  Requested by @davidalbertonogueira (#160).
- **Yekaterinburg, Russia**: zoning for the centre on the Iset River and its
  ponds, from Uralmash to the southern districts: 34,682 polygons and 213 vector
  tiles, using the requested bounding box (its corners came swapped and were
  reordered). Requested by @DandelionDanil (#161).
- **Coimbra, Portugal**: zoning for the university hill and the old town above
  the Mondego, with Santa Clara on the south bank: 15,163 polygons and 62 vector
  tiles, using the requested bounding box. Requested by @andrepcg (#162).
- **Opole, Poland**: zoning for the old town and Pasieka island on the Oder, with
  the districts around them: 28,718 polygons and 139 vector tiles, using the
  requested bounding box (it came in lon/lat order and was flipped). Requested
  by @juzek1000 (#163).
- **Chattanooga, USA**: zoning for downtown on the Tennessee River, Lookout
  Mountain and the Georgia side down to Rossville, read from both the Tennessee
  and Georgia extracts: 62,317 polygons and 167 vector tiles, using the
  requested bounding box (it came in lon/lat order and was flipped). Requested
  by @tacosauseman101 (#164).
- **Orlândia, Brazil**: zoning for the town in northern São Paulo state and the
  fields around it: 4,781 polygons and 33 vector tiles. The request had no
  bounding box, so this one is about 11 km a side around the town. OpenStreetMap
  has little land use mapped there. Requested by @Thiago19984 (#148).
- The collection now covers **99 cities in 38 countries**.

- **A visit counter on the site**, with [GoatCounter](https://www.goatcounter.com),
  which sets no cookies and stores no personal data. It counts the landing and
  each city map, one entry per city whatever view the link carries, and where
  each visit came from. The site root still redirects to the landing, but now
  keeps the referrer and any `?ref=` or `utm_` parameters on the way, so a link
  to the root shows up under the site that sent it. Nothing is counted off
  osyanne.github.io, so a local server, the tests and forks send nothing, and
  the thumbnail captures block the counter.

### Fixed

- **Tall buildings without a use tag** are no longer zoned as industry. A
  building tagged only `building=yes`, outside any land use area and with a
  footprint of 1,500 m² or more, came out as Industrial Manufacturing whatever
  its height, so in New York the Stock Exchange, the Woolworth Building and the
  Federal Reserve were industry. Now its measured height or floor count
  decides: 4 to 6 floors is Low Density Offices and 7 or more High Density
  Offices, and a medium footprint of 7 floors or more is High Density Housing
  instead of Medium. When the outline has no height, the tallest
  `building:part` inside it counts, since towers mapped in 3D keep their height
  there. New York was extracted again: 958 buildings moved out of industry and
  3,851 towers from Medium to High Density Housing. Other cities with measured
  heights get this when they are next updated.

### Docs

- **The guides follow today's pipeline.** The Quick Start, Troubleshooting and
  adapting guides add the city to `cities.json` with its `pbf_region`, extract
  it with `extract-zoning --city` and open it with `generate-landing` and a
  local server. They no longer offer the `--bbox`/`--slug` shortcut, which
  doesn't work.
- **The city request form explains bboxfinder correctly**: pick Lat / Lng
  under Coordinate Format before drawing the box. It pointed to boxes the site
  doesn't have, and many recent requests arrived in lon/lat order.
- The READMEs, `METHODOLOGY.md` and the zone reference match the code and the
  published data again. `METHODOLOGY.md` gained sections on infrastructure
  (§22) and PBF extraction (§23).
- The v3.4.2 release notes are now in this changelog too.

## [v3.6.1] — 2026-11-02 — Row houses with a measured height, plus Amersfoort and Reston

### Added

- **Amersfoort, Netherlands**: zoning for the medieval center inside its
  canal ring, the neighborhoods around it, Soest, Baarn and Leusden, and
  Hoevelaken and Nijkerk across the border with Gelderland, read from both the
  Utrecht and Gelderland extracts: 88,192 polygons and 184 vector tiles, using
  the requested bounding box. Requested by @styx06 (#132).
- **Reston, USA**: zoning for the planned town and its village centers,
  Reston Town Center, Herndon and Dulles airport to the west and Vienna and
  the edge of Tysons to the east, with the Maryland bank of the Potomac in the
  northeast corner: 44,264 polygons and 138 vector tiles, using the requested
  bounding box (it came in lon/lat order and was flipped). Requested by
  @dte324 (#133).
- The collection now covers **77 cities in 31 countries**.

### Fixed

- **Row houses with a measured height** now show as Row Housing. Philadelphia
  and New York have measured building heights in OpenStreetMap, and those
  heights reach the top of the roof, so the extractor counted one floor too
  many and most row houses came out as Medium Density. It now takes 2.5 m off
  for the roof before counting 3 m floors, and a building of up to three floors
  and 150 m² that shares walls with its neighbours is Row Housing. Checked
  against each city's property records, the zone now fits the kind of building
  for 81% of the homes in Philadelphia (13% before) and 67% in New York (43%
  before). Two-story detached houses stay Low Density, and New York has 1,945
  fewer High Density zones, nearly all of them buildings of six floors or less.
  Both maps were extracted again; other cities with measured heights get this
  when they are next updated.

## [v3.6.0] — 2026-10-30 — Compare, zone size and Request this area, plus 31 new cities

### Added

- **Vancouver, Canada**: zoning for the downtown peninsula and Stanley Park,
  the port on Burrard Inlet, UBC on Point Grey, the North Vancouver waterfront
  and YVR airport on Sea Island: 135,456 polygons and 166 vector tiles, using
  the requested bounding box. The first city in Canada.
  Requested by @dylanweicker (#90).
- **Detroit, USA**: zoning for downtown and Midtown, the radial avenues that
  fan out from the riverfront, Belle Isle, Hamtramck and Highland Park, and
  Windsor across the river, read from both the Michigan and Ontario extracts:
  92,264 polygons and 153 vector tiles, using the requested
  bounding box. Requested by @robinsonkwame (#91).
- **Kyiv, Ukraine**: zoning for both banks of the Dnipro and the islands
  between them: the center, Podil and Pechersk on the high right bank, Obolon
  to the north and the left bank from Troieshchyna to Darnytsia and Osokorky:
  99,556 polygons and 466 vector tiles, using a trimmed version of the
  requested bounding box. The first city in Ukraine.
  Requested by @SDR259 (#92).
- **Munich, Germany**: zoning for the Altstadt and the Isar, the Englischer
  Garten, Schwabing and the Olympiapark, out to the edge of the city:
  174,289 polygons and 298 vector tiles, using the requested bounding box.
  Requested by @bpwned (#94).
- **Ljubljana, Slovenia**: zoning for the old town under the castle hill, the
  Ljubljanica and the districts between the hills: 49,970 polygons and 152
  vector tiles, using the requested bounding box. The first city in Slovenia.
  Requested by @nakljucnoime (#95).
- **Chișinău, Moldova**: zoning for the historic center grid, the Bîc valley
  with Valea Morilor and Valea Trandafirilor, and the Soviet-era
  micro-districts: 59,517 polygons and 245 vector tiles, using the requested
  bounding box. The first city in Moldova. Requested by @warpmd (#96).
- **Marseille, France**: zoning for the Vieux-Port, the port basins, the
  northern districts and the coast down to the Calanques: 135,266 polygons
  and 193 vector tiles, using the requested bounding box. Most of the city
  sits inside one large residential area in OSM, so the light background
  also covers the hills. Requested by @mister351 (#97).
- **Galway, Ireland**: zoning for the medieval center on the Corrib, the
  canals, Salthill and the bay: 35,617 polygons and 180 vector tiles, using
  the requested bounding box (it came in longitude/latitude order and was
  flipped). Requested by @FruitJuice (#98).
- **Houston, USA**: zoning for Downtown, Uptown and the Texas Medical Center,
  east along the Ship Channel to Pasadena: 297,400 polygons and
  308 vector tiles, using a trimmed version of the requested
  bounding box (the original covered about 6,500 km²).
  Requested by @Riggest (#99).
- **Milan, Italy**: zoning for the Duomo and the historic center, Porta Nuova,
  CityLife and the districts around them: 112,027 polygons and 253 vector
  tiles, using the requested bounding box. The first city in Italy.
  Requested by @WhiteTuskk (#100).
- **Clermont-Ferrand, France**: zoning for the old town on its volcanic hill,
  Montferrand and the Michelin works: 49,813 polygons and 120 vector tiles,
  using the requested bounding box. Requested by @M4rsten (#101).
- **Ghent, Belgium**: zoning for the medieval center on the Leie and the
  Scheldt, the port canal and the 19th-century districts around it:
  121,256 polygons and 180 vector tiles, using the requested
  bounding box. Requested by @nysjo85-creator (#102).
- **Hamburg, Germany**: zoning for both banks of the Elbe, the harbor,
  HafenCity and the Speicherstadt, St. Pauli and the Alster: 43,618
  polygons and 123 vector tiles, using the requested bounding box.
  Requested by @ne0exe (#103).
- **Bremen, Germany**: zoning for the old town on the Weser, the Viertel,
  Überseestadt and the Weserstadion, read from the Bremen and Lower Saxony
  extracts because the south edge reaches Stuhr and Weyhe: 67,658
  polygons and 149 vector tiles, using the requested bounding box.
  Requested by @ne0exe (#104).
- **St. Louis, USA**: zoning for downtown and the Gateway Arch on the
  Mississippi, Forest Park, the Hill and the inner suburbs out to Clayton,
  read from the Missouri and Illinois extracts because the east edge crosses
  the river: 68,289 polygons and 242 vector tiles, using the
  requested bounding box (it came in lon/lat order and was flipped).
  Requested by @itsbentex (#106).
- **Denizli, Türkiye**: zoning for the Aegean textile hub, its dense center,
  the foothill districts and the industrial zones: 8,402 polygons
  and 109 vector tiles, using the requested bounding box. The
  first city in Türkiye. OSM has few buildings mapped in the center, so
  most of it shows as one residential area; the industrial zones to the north
  are mapped lot by lot. Requested by @muhlisgursoy (#107).
- **Cagayan de Oro, Philippines**: zoning for downtown on the Cagayan River,
  the coast on Macajalar Bay from Opol to Tagoloan and the uplands out to
  Lumbia: 104,091 polygons and 113 vector tiles. The requested box (in lon/lat
  order, flipped) covered about 35 × 66 km of mostly mountains and sea, so it
  was trimmed to the city. Most buildings in OSM carry no use tag there, so they
  show as low density housing. The first city in the Philippines.
  Requested by @reddishdakota (#109).
- **Wrocław, Poland**: zoning for the old town on the Oder islands, its bridges
  and the 19th-century districts around it: 60,938 polygons and 148 vector
  tiles, using the requested bounding box. Requested by @sdejnert (#110).
- **Elche, Spain**: zoning for the medieval center, the grid districts and the
  Palm Grove inside the ring of highways: 7,855 polygons and 40 vector tiles,
  using the requested bounding box (it came in Web Mercator meters and was
  converted). The first city in Spain. Requested by @apocalexnow (#111).
- **Málaga, Spain**: zoning for the historic center under the Alcazaba, the
  port, the airport and the eastern beaches: 50,237 polygons and 100 vector
  tiles, using the requested bounding box. Requested by @juanjharo (#112).
- **Singapore**: zoning for the whole island, from Marina Bay and the CBD to
  the HDB new towns and Jurong's industry, plus a strip of Johor Bahru across
  the strait: 157,155 polygons and 343 vector tiles, using the requested
  bounding box (it came in lon/lat order and was flipped). The first city in
  Singapore. Requested by @jackfood2004-blip (#113).
- **Cardiff, United Kingdom**: zoning for the compact center, the terraced
  neighborhoods, the docklands and Cardiff Bay: 78,079 polygons and 167 vector
  tiles, using the requested bounding box.
  Requested by @chrismansell2008-coder (#114).
- **Sydney, Australia**: zoning for the harbour and the CBD, the inner west,
  Parramatta, the airport on Botany Bay and the beaches from Manly to Bondi:
  151,557 polygons and 312 vector tiles. The requested box (in lon/lat order,
  flipped) ran from Penrith to the coast, about 64 × 51 km, so it was trimmed
  to the inner city. The first city in Australia and in Oceania.
  Requested by @JulianRifkin (#116).
- **Groningen, Netherlands**: zoning for the canal-ringed old town, the city
  districts and the villages of the countryside out to Hoogezand, read from the
  Groningen and Drenthe extracts: 144,192 polygons and 676 vector tiles, using
  the requested bounding box. Requested by @LauraKruithof (#117).
- **Gothenburg, Sweden**: zoning for the old town and its canals, both banks
  of the Göta älv, the port and Hisingen: 61,425 polygons and 312 vector tiles,
  using the requested bounding box (it came in lon/lat order and was flipped).
  The first city in Sweden. Requested by @Stewjon7 (#119).
- **Rotterdam, Netherlands**: zoning for the rebuilt center, both banks of the
  Maas and the port basins out to Pernis: 164,896 polygons and 238 vector
  tiles, using the requested bounding box. Requested by @tsuba42 (#120).
- **Toronto, Canada**: zoning for downtown, the Toronto Islands and Billy
  Bishop airport, and the neighborhoods from Etobicoke to Scarborough's edge:
  254,173 polygons and 201 vector tiles. The requested box covered about
  91 × 173 km, most of it Lake Ontario, so it was trimmed to the old city.
  Requested by @StuMinkus (#121).
- **Reims, France**: zoning for the cathedral city, the center rebuilt after
  the First World War and the suburbs around it: 52,226 polygons and 116 vector
  tiles, using the requested bounding box (it came in lon/lat order and was
  flipped). Requested by @ItsKandar (#122).
- **Białystok, Poland**: zoning for the Branicki palace and park, the center
  and the housing estates around it: 60,565 polygons and 241 vector tiles,
  using the requested bounding box. Requested by @callmebobr (#123).
- **Tulsa, USA**: zoning for the Art Deco downtown, both banks of the
  Arkansas River, midtown and the neighborhoods out to the airport: 36,010
  polygons and 118 vector tiles, using the requested bounding box. OSM has
  no land use or buildings mapped in many of its residential neighborhoods,
  so parts of the map are empty. Requested by @Cubature1 (#127).
- **Timișoara, Romania**: zoning for the baroque old town, the Bega canal, the
  housing estates and the villages at the city limits, from Săcălaz to
  Moșnița Nouă: 52,664 polygons and 183 vector tiles. The request only gave the
  city's center point, so the box was drawn around the municipal boundary.
  Requested by @darko0904-cpu (#126).
- The collection now covers **75 cities in 31 countries**.
- **Compare** on the city map, for cities with an official plan (Minneapolis
  for now): a third button next to `OSM-derived` and `Official plan` keeps the
  OSM zones as the fill and draws the plan's districts on top as outlines in
  their zone colour. Hovering or tapping a building shows both zones, or "same
  zone" when they agree; where there is no building it shows the plan's
  district, and outside the city it says the plan doesn't cover it. The layer
  switches and the category filters apply to both, and `src=compare` travels
  in the link. Differences aren't marked as errors: the plan is what the city
  intends, OSM is what is built (stage 5 of the viewer plan).
- **Zone size** in the details of a selected zone: its area and the
  equivalent in 8 × 8 m CS2 zoning cells (`≈ 1,200 m² · ≈ 19 cells`). The
  area is of the whole polygon, worked out before it is cut into tiles, and
  is stored with two significant figures (tiles grow about 7 %). Cells are
  area ÷ 64, an equivalence: how many you can zone depends on the roads.
  The tiles of all 44 cities are rebuilt with it.
- **Request this area** on the city map: with the playable area on, move it
  off the published cities (the search finds any place) and a button opens a
  city request on GitHub with the box filled in, at the exact size of a CS2
  playable area. The request card, the README and the request form say how.
- A sitemap of the landing and every city map, `visualizer/sitemap.xml`,
  written by `generate-landing`.
- `process-cities` runs a batch of city requests in one command. Before
  downloading anything it checks each box: degrees in range, at most 50 km a
  side, the center inside, and inside its Geofabrik regions, which catches a
  box in lon/lat order, a lost minus sign or a missing neighbouring extract.
  Then it downloads the PBFs, extracts three cities at a time, regenerates the
  landing, takes the thumbnails against a local server and prints the
  polygons, tiles and published size of each city and of the site.

### Changed

- The site no longer publishes the full zoning, road and Google building
  files of each city. The map reads those layers from the vector tiles and
  only used the files when the tiles failed to load, and they took up half of
  the site, which GitHub Pages caps at 1 GB. The files stay in the
  repository, where `build-tiles` reads them.
- The landing page says what you get: a map image with the playable area,
  a line on seeing which CS2 zone goes on every block and exporting a PNG
  for the Image Overlay mod, and three steps to get there. The old "browser
  generator in development" badge is gone, the page is declared in English,
  and seven city descriptions that were still in Spanish are now in English.
- Links to the landing, the city maps and the site root show a title, a
  description and a preview image when shared on Reddit, Discord or X.
- The map has an `Export for CS2` button next to `Share`: the first click
  turns on the playable area and the next opens the export. The export
  window explains what to do with the PNG in Image Overlay, and a short line
  about starring the repository shows up after a download.
- The README opens with what the map does, the same image and links to open
  the map, request a city and use it in CS2. The Image Overlay steps come
  first and the city list is folded.
- The request card and the README say that new cities go out in weekly
  batches.
- The search on the city map also finds places outside the city, with the
  city's own results first, and turning on the playable area away from the
  city puts it where you are looking instead of back on the city. Both are
  what `Request this area` needs.
- The registry test checks that every city is published (zoning, thumbnail,
  a sane box, the deployed registry up to date, no orphaned city folders)
  instead of listing all 75 by name, so adding a city no longer means
  editing it.

### Fixed

- **New York and Philadelphia** now read the New Jersey extract too. New
  York's box crosses the Hudson, and Jersey City, Hoboken and Union City had
  no zoning: the map now has 175,725 polygons, 44,066 of them in New Jersey,
  and 119 vector tiles. In Philadelphia, Camden across the Delaware was
  already on the map and now stays there when the city is updated. Both maps
  were extracted again from current OSM data, so they also get the housing
  density from height and shape (v3.4.14): most homes that showed as low
  density are now medium density or row housing.

## [v3.5.0] — 2026-10-13 — Playable area, PNG export and search, plus four new cities

### Added

- **Lyon, France**: zoning for the Presqu'île between the Rhône and Saône,
  Villeurbanne and La Doua, extending north to Sathonay: 133,478 polygons
  and 276 vector tiles, using the requested bounding box.
  Requested by @lolo-0-5 (#70).
- **Zürich, Switzerland**: zoning for the old town on the Limmat, the lower
  lake, Uetliberg and the airport at Kloten: 137,945 polygons and 418 vector
  tiles, using a trimmed version of the requested bounding box.
  Requested by @Beleggrodion (#76).
- **Leipzig, Germany**: zoning for the historic city center and the
  Leipzig/Halle Airport area to the northwest: 112,534 polygons and 413 vector
  tiles, using the requested bounding box.
  Requested by @fabiandrechsler00-hue (#83).
- **Edinburgh, United Kingdom**: zoning for the Old Town and New Town, Leith,
  the airport and the Forth bridges, across the firth to the Fife coast from
  Dunfermline to Burntisland: 165,812 polygons and 553 vector tiles, using a
  trimmed version of the requested bounding box. The first city in the UK.
  Requested by @Mrlopezio (#85).
- The collection now covers **44 cities in 20 countries**.
- **Playable area** on the city map: a button next to `Fit city` draws the
  14.336 m square of a CS2 map with its 23 × 23 tile grid and dims what falls
  outside. Drag it by the handle, or move the map and press `Center here`, to
  decide which part of the city goes into the game. It stays where you left it
  and travels in the link as `frame=` (stage 6a of the viewer plan).
- **Export PNG** for the Image Overlay mod: the playable area panel saves
  what's inside the square as a 2048, 4096 or 8192 px PNG (8192 when the
  graphics card allows it), with the map or a transparent background and an
  optional tile grid. The mod scales it to the playable area by itself, so it
  lines up in game. Attribution goes in a corner of the image. The README
  explains where to put the file (stage 6b, #75).
- **Measure in 8 m cells**: the map scale now reads in metres and CS2 zoning
  cells (`200 m · 25 cells`). A `Measure` button next to `Playable area` lets
  you click or tap points and labels every stretch and the total in metres and
  cells. The measurement stays on the map until `Clear` and is left out of the
  exported PNG (stage 6c).
- **Search** on the city map: a magnifier next to the city name finds streets
  and places inside the city with Nominatim and frames the result with a pin
  and the street highlighted. It follows Nominatim's usage policy: it only
  searches on Enter, at most once a second, caches repeated searches and
  identifies the site. The service lives in `visualizer/search-config.json`, so
  it can be switched or turned off without a code change (stage 6d).

### Fixed

- The landing and the city map have a tab icon. Without one, the browser
  asked for `/favicon.ico` and got a 404.

## [v3.4.14] — 2026-09-30 — Housing density from height and shape

### Changed

- **Housing density from height and shape.** Many residential buildings in
  OSM don't say what kind of housing they are, and they all ended up as Low
  Density Housing. In Antwerp that was 93% of the map, old town included.
  Now a building's `building:levels` or `height` decides its density when it
  has one. When it doesn't, the extractor looks at how it sits among its
  neighbors: buildings that share walls in a densely built block become
  Medium Density Housing (Mixed Housing if a shop is mapped inside), smaller
  attached ones become Row Housing, and detached houses stay Low Density.
  Pointed out by u/Pamani_ on Reddit.
- Antwerp, Beverlo, Kiel and Minneapolis were extracted again with the new
  rule. In Antwerp, Low Density Housing goes from 93% of the map to 18%.
  Minneapolis, mostly detached houses, stays at 87%. Other cities pick up the
  change the next time they are extracted.
- Clicking a building tells you when its zone came from its height ("From
  building height") or from its shape ("Inferred from building shape"), and the
  hover tooltip flags the shape-inferred ones.

### Added

- `extract-zoning --morphology-report <file.csv>` writes the measurements
  behind each decision (shared walls, how built-up the surroundings are,
  levels, old and new zone) to tune the thresholds in
  `src/zoning/morphology_config.py`.

## [v3.4.13] — 2026-09-29 — Share view, plus Seattle and Sioux Falls

### Added

- **Seattle, WA** — zoning for downtown, Lake Union and the neighborhoods
  along Lake Washington: 160,010 polygons and 187 vector tiles. Requested
  by @lightningbolts (#66).
- **Sioux Falls, SD** — zoning for downtown and the neighborhoods around
  the Big Sioux River: 48,546 polygons and 164 vector tiles. Requested by
  @DekiDeveloper (#58).
- Both maps use the requested bounding boxes. The collection now covers
  **40 cities in 17 countries**.
- **The address keeps your view.** Where the map is, the zoning source
  (OSM or the official plan), which layers are on, dimmed or off, the zones
  you hid and the basemap now live in the page address. Reloading brings
  back exactly what you were looking at, and a link someone sends you opens
  their view without touching your own saved settings.
- **Share view.** A button next to the city name shares that view. On a
  phone it opens the share sheet; on a computer it copies the link. If the
  browser won't copy it, the link shows up ready to copy by hand.
- A browser test for all of this (`tests/visualizer/`). It needs the
  `thumbnails` group and network, so it runs by hand, not in CI.

### Changed

- The map also remembers whether you last looked at the OSM zones or the
  official plan, like it already did with the layers and the basemap.

## [v3.4.12] — 2026-09-27 — Point at a building to see its zone

### Added

- **Point at a building to see its CS2 zone.** On a computer, the building
  under the cursor gets an outline and a small label with its zone, plus
  "Guessed from size" when that's how it was classified. Its row lights up in
  the layers column.
- **Click to pin it.** A "Selected" card in the column shows the zone and
  where it comes from: OSM tags, OSM land use, guessed from size, Google or
  Microsoft footprints, or the official plan. It has `Only this zone` and
  `Explore on OSM ↗`. "Also here" lists the roads, services, transit lines
  and utilities at the same spot. `Esc`, `✕` or a click on an empty spot
  clears it. With the column folded the card floats at the bottom left; on
  phones the tray's line shows the zone you tapped.

### Removed

- The map popups: the "Selected" card replaces them.

## [v3.4.11] — 2026-09-27 — One layers column, with On, Dim and Off

### Changed

- **One layers column replaces the legend, the layers panel, the buttons at
  the top and "Switched off".** On a computer it sits on the left and the map
  shrinks beside it instead of being covered. `«` folds it away and
  `☰ Layers` brings it back; small windows start with it folded, and it
  remembers your choice. The basemap switch (Dark / Satellite) is at its
  foot. While you scroll through the zones, the other layers (Roads,
  Services…) stay pinned at the bottom of the column with their `On` / `Dim`
  / `Off`, and the confidence key ("How sure is the zone?") folds into one
  line.
- **Each layer is `On`, `Dim` or `Off`.** Dim keeps it on the map, faded, as a
  reference under the zones. It replaces "Switched off", a single setting for
  every switched-off layer at once.
- **`Only` shows a single zone or road type**, or a whole group (Residential,
  Main roads…), in one click, and `Restore` brings back what you had before.
  A line at the top of the layer says what is showing ("Showing 1 of 13
  zones"). Every zone, road type, service, transit line and utility network
  has its own checkbox; transit and utilities couldn't be filtered before.
- **Quieter counts**: small and grey, next to each name. With the official
  plan selected they count the plan's areas instead of the OSM buildings.
  Zones a city doesn't have are folded into "N not in this city" at the end
  of the list instead of a column of zeros.
- **A calmer first visit**: zoning on, roads dimmed, everything else off. The
  map remembers your layers and basemap for each city (settings saved by
  earlier versions start over).
- **On phones the layers live in a tray at the bottom**, folded to one line
  that says what is on ("Zoning · Roads dimmed"). Tap it to open half the
  screen; rows are finger-sized and `Only` is always visible. With the phone
  sideways it opens as a full-height drawer on the left instead.
- If Transit or Utilities can't download, their row says "Couldn't load —
  reload to retry" instead of a red padlock.

## [v3.4.10] — 2026-09-26 — The map in English, with a way back to the city list

### Added

- **A way back to the city list** from the map: the `‹ Cities` button next
  to the city name. Until now a map opened from Reddit was a dead end.
- **`Fit city`** under the zoom buttons brings the whole city back into view.
- **A scale bar in metres**, the unit CS2 uses.

### Changed

- **The map is in English throughout.** Layer names, the loading screen,
  popups and the legend still had Spanish text ("Fondo", "Red vial",
  "Servicios", "Sin nombre"…). Services use their CS2 names (Healthcare &
  Deathcare, Fire & Rescue, Police & Administration…), and their map markers
  now read F for Fire and P for Police, with a tree for Parks & Recreation.
- **The confidence legend matches what the map draws**: solid areas come from
  OSM tags or land use, faint dashed ones are guessed from their size. It used
  to show blue, green and brown swatches that appear nowhere on the map.
- Street and neighbourhood names on the dark basemap are easier to read.
- Numbers use the same format for everyone (161,815).

### Removed

- The bar at the bottom of the map ("295,854 polígonos · datos OSM"): it
  added roads and services to the polygon count and repeated the city name.

### Fixed

- **The map shows buttons only for the layers a city has.** Transit and
  Utilities used to appear with a padlock in every city, and only Minneapolis
  has them: in the other 37 the padlock never opened.
- **Transit and Utilities remember being switched off.** They load after the
  rest of the map, and when they arrived they turned themselves back on.
- **The layer buttons show their names** on desktop, instead of icons you had
  to guess.
- **The layer buttons stay put** when you switch one off: the "Fondo" control
  that appears then used to push them sideways, so a second click could land
  on the wrong button.
- If Transit or Utilities fail to download, their button says so instead of
  staying locked.
- **City thumbnails show only the map.** The script that takes them was
  meant to hide the title, layer buttons and legend, but looked for an element
  that doesn't exist, so every card showed the viewer's controls. All 38
  thumbnails were retaken.

## [v3.4.9] — 2026-09-26 — Six more cities, and the first in India

### Added

- **Six new cities from the request queue** (zoning), 38 in total, in 17 countries:
  - Lübeck, Germany (#52), 76,080 polygons. The box reaches north-east to
    take in Travemünde and its ferry port, which the request mentions. Its
    east side crosses into Mecklenburg-Vorpommern, so it reads both state
    extracts.
  - Pune, India (#53), 128,407 polygons, the first Indian city.
  - Recife, Brazil (#54), 107,747 polygons, with Olinda to the north.
  - Buenos Aires, Argentina (#55), 43,282 polygons. OSM maps only about
    33,000 buildings there, so most of the city shows as whole residential
    blocks.
  - Carmel, IN (#56), 24,517 polygons.
  - Kansas City, MO (#57), 120,931 polygons, with Kansas City, KS across
    State Line: it reads the Missouri and Kansas extracts, like Cincinnati.
- India maps to the Asia filter on the landing.

## [v3.4.8] — 2026-09-26 — Scranton, and a star button

### Added

- **Scranton, PA** (#51), from the request queue (zoning), 32 cities in total.
  The request carried a single point downtown, so the box is a 14.3 km square
  (the playable area of a CS2 map) centred on it. It takes in Dunmore, Taylor
  and Old Forge around the city.
- The map, landing page and city request form now invite players to star the GitHub repo.

## [v3.4.7] — 2026-09-26 — The dark basemap holds up close

### Fixed

- Zooming in on the dark Esri basemap showed "Map data not yet available"
  because its tiles stop at z16. The map now stretches the last available tile.

## [v3.4.6] — 2026-09-26 — Roscommon, Philadelphia and La Plata

### Added

- **Three new cities from the request queue** (zoning), 31 in total:
  - Roscommon, Ireland (#43).
  - Philadelphia, PA (#44).
  - La Plata, Argentina (#45): the planned 1882 core, grid, diagonals and
    plazas. OSM maps only about 2,300 buildings there, so it also gets Google
    Open Buildings like Valparaíso: +49,853 footprints, with 2,260 that OSM
    already had left out.
- Ireland maps to the Europe filter on the landing.

## [v3.4.5] — 2026-09-26 — Valparaíso fills in, and releases publish themselves

### Added

- **Releases publish themselves.** `.github/workflows/release.yml` runs on
  every push to `main` that touches `CHANGELOG.md` or `src/pyproject.toml`. Each
  CHANGELOG version without a tag gets an annotated tag on the first `main`
  commit where `src/pyproject.toml` had that version, and a GitHub release
  titled and filled from its section. It can also be run by hand from Actions
  (`workflow_dispatch`, tag + commit).

- **Valparaíso gets Google Open Buildings.** OSM maps about 36k buildings for
  Valparaíso, Viña del Mar and Concón, a metro area of ~700k people, so the
  hills showed residential zones with nothing inside. Google's ML footprints add
  111,028 buildings (confidence ≥ 0.75, ≥ 50 m²); the city goes from 29,173 to
  140,201 polygons.

### Fixed

- `extract-google-buildings` added buildings that OSM already had, and the map
  drew them twice. It now reads every OSM building in the bbox and skips a
  Google building when its centroid falls inside one, or when it contains an OSM
  building's centroid. In Valparaíso that is 27,712 duplicates left out.
- The PBF reader emitted every closed way twice: once as a way and once as the
  area osmium builds from it, typed as a relation with the same id. Each
  building was classified twice and the logged counts were inflated (Valparaíso:
  54,600 elements for 27,331 buildings); the outputs were only right because
  the extractors dedup by id. Now only multipolygon relations come out as areas,
  and a closed way still takes osmium's cleaned ring when its own has spikes or
  repeated nodes (#39).
- With that fixed, `extract-google-buildings` no longer dedups OSM buildings by
  bare id, which could drop a real building when a way and a relation share a
  number (#39).
- The tile tests compare paths with `/`, so they pass on Windows too (#39).

## [v3.4.4] — 2026-09-25 — Six new cities, and the map works on phones

### Added

- **Six new cities from the request queue** (zoning), 28 in total:
  - Atlanta, GA (#24): the request carried a single point in Midtown, so the
    box is a 14.3 km square (the playable area of a CS2 map) centred on it,
    from Downtown and the West End up to Buckhead and east to Decatur.
  - Yogyakarta, Indonesia (#26): the bbox arrived longitude-first and was
    flipped.
  - Drammen, Norway (#29).
  - Køge, Denmark (#30).
  - Valparaíso, Chile (#31): Valparaíso, Viña del Mar and Concón.
  - Denton, TX (#32).
- Denmark and Indonesia map to the Europe and Asia filters on the landing.

### Fixed

- **The map is usable on phones.** The legend covered most of the screen and
  could not be closed (reported on Reddit). It now has a **Legend** button that
  folds it away. On phones (≤ 640 px wide, or ≤ 500 px tall in landscape) it
  starts folded. Each browser remembers whether the legend was left open or
  folded. When open on a phone, the legend stops below the module toolbar and
  scrolls inside.
- On phones the module toolbar no longer covers the zoom-out button, the status
  bar (which sat on top of the legend and the layers button) is hidden, and the
  map attribution wraps instead of running over the legend button. Between
  641 and 1000 px wide the legend sits above the status bar instead of under it.
- The map height uses `100dvh`, so the bottom controls aren't hidden behind
  the mobile browser's address bar.

## [v3.4.3] — 2026-09-25 — Cities open fast

Big cities used to freeze the tab: Minneapolis took ~18 s to open, used
~950 MB of memory and froze for 3-8 s on every zoom. The work went in three
steps, each one usable on its own.

### Changed

- **Vector tiles + MapLibre GL.** The viewer no longer builds one Leaflet
  object per building and road. `src/shared/tiles.py` cuts zoning (plus
  Google buildings) and roads into Mapbox Vector Tiles
  (`visualizer/cities/<slug>/tiles/<z>/<x>/<y>.mvt.gz` + `tiles.json`). MapLibre
  draws them on the GPU and downloads only what is on screen. Small modules
  (services, transit, infrastructure, official zoning) load as GeoJSON. Every
  UI piece carries over: module pills, background modes, legend, layer
  control, official/OSM source switch, popups, persisted state.
- **Compact data format.** `datos_zonificacion`, `datos_vial` and
  `datos_external_buildings` are now lossless compact JSON
  (`src/shared/compact.py`): delta-encoded integer coordinates and properties
  stored per column. `visualizer/cities/` went from 435 MB to 119 MB of data,
  plus 74 MB of tiles.
- The extractors for zoning, roads and Google buildings write the compact
  format and rebuild the city's tiles when they finish.
- `thumbnails.py` hides the MapLibre controls and launches Chromium with
  software WebGL allowed.

### Added

- `uv run build-tiles [--city <slug>]` and
  `uv run convert-legacy-data [--city <slug>]` (migrates old `.js` data and
  verifies the round trip before deleting anything).
- Manifest fields: `modules.<m>.file` (which file to load) and `tiles`.
- Fallback: a city without tiles (data from an older toolkit) still opens,
  drawn from its full data files.
- Support links: the landing's **Support ▾** button opens a menu with Ko-fi,
  GitHub Sponsors and Patreon, and the footer and READMEs list all three.
  `.github/FUNDING.yml` adds the **Sponsor** button to the GitHub repo.

### Fixed

- Zoning and road popups never opened in cities with services: a second
  canvas sat on top and swallowed every click.
- OSM names in zoning popups were inserted without escaping.
- "Fondo: Atenuado" overwrote the dashed style of low-confidence polygons.
- Switching the zoning source (OSM / official) showed zoning again while its
  pill was off.
- `extract-official-zoning` rewrote Minneapolis' manifest on every test run,
  pointing it at a file that doesn't exist. It now only updates the manifest
  of the city folder it writes to (new `--visualizer-root` option).

### Performance

Minneapolis, headless Chromium, local files. Main-thread JavaScript time is
the part that freezes the page on any machine. The container has no GPU, so
MapLibre's wall-clock times here include software rendering and are not
representative.

| | Before | Off-map build + zoom gates | + compact data | Vector tiles |
|---|---|---|---|---|
| JS time to open | 14.3 s | 4.2 s | 3.9 s | 1.2 s |
| JS time, 6 zooms + 3 pans | 29.3 s | 25.6 s | 24.0 s | 1.1 s |
| JS heap | 949 MB | 782 MB | 556 MB | 125 MB |
| Zoning + roads download (gzip) | 8.8 MB | 8.8 MB | 4.9 MB | 0.6 MB (6 tiles) |

Madison: memory 190 MB → 12 MB, download 1.9 MB → 0.2 MB.

## [v3.4.2] — 2026-09-20 — 22 cities, three new layers, faster pipeline

The first GitHub release since v3.3.3, in May: v3.4.0 and v3.4.1 were tagged
but never got a release, so these notes also cover those two.

### Added

- **From 6 cities to 22**, every new one from a request: Bacău, Fayetteville
  NC, Sacramento, New York, Hollister, Butterworth, Antwerp, Łódź, Kiel,
  Kursk, Cincinnati, Pittsburgh, Hong Kong, Little Rock, Beverlo and Chicago.
  Thanks to @VasileStelian, @brooklyn85knight-sys, @jwkueb, @ooo-89S,
  @gileslcaleb-67, @ansehelm, @tomdelamontagne, @Telduu, @bamboucha1,
  @gandonuebanovic14-spec, @caleb2656, @WARning296, @Tableisnottable,
  @rlprice5525, @Hobbel1968 and @Alan-March for asking.
- **Transit**: light rail, commuter rail, BRT and bus routes, live for
  Minneapolis.
- **Official zoning**: the city's own planning data next to the OSM-derived
  zoning, with one pluggable source per city. Live for Minneapolis, with its
  2040 Plan.
- **Infrastructure**: power, water, waste and telecom, live for Minneapolis.
- **Zoning can read several extracts for one city**: `pbf_region` also takes
  a list. Cincinnati asked for Covington as well, which sits across the river
  in Kentucky, and Geofabrik cuts its extracts at the state line.
- **Tests run on every push and pull request to `main`**, without the
  `network` ones. The suite was at 458 passing tests.
- A credits section in the README names everyone who requested a city.

### Changed

- **The zoning, roads, services and Google buildings extractors read local
  `.osm.pbf` extracts** instead of Overpass (v3.4.0). Reading each extract in
  a single pass instead of once per category made zoning extraction roughly
  ten times faster, and rounding coordinates to 5 decimals and leaving out
  polygons under 50 m² shrank data files by up to half. Transit and
  infrastructure still query Overpass.
- Redesigned landing (v3.4.1), in-map HUD and loading screen.
- Thumbnails show zoning only, so the gallery reads consistently.

### Fixed

- **The dark basemap moved to Esri** (Dark Gray Canvas): CARTO started
  stamping "API KEY REQUIRED" on anonymous tiles, and it showed on every
  published map.
- **Maps no longer open at world zoom.** The view was fitted before the map
  had been measured, so a heavy city could land on the whole planet, with its
  data loaded but nowhere in sight. The map now opens on the city's center and
  zoom from `cities.json`.

Release notes on GitHub: [v3.4.2](https://github.com/Osyanne/CitiesSkylines2-osm-toolkit/releases/tag/v3.4.2).

## [v3.4.1] — 2026-05-22 — Landing redesign

### Added

- New visual identity for the hosted landing page (Linear/Cal.com inspired):
  hero with gradient headline + animated v3.5 badge, 4-column stats banner,
  region filter pills + search input, 3-column card grid with module dots,
  dedicated "Request your city" card at end of grid, empty-state with
  conversion fallback.
- `country_code` field (optional ISO 3166-1 alpha-2) added to all 10 cities
  in `cities.json` for flag emoji rendering in the gallery.
- Region-based filtering helpers in `src/shared/landing.py`:
  `COUNTRY_TO_REGION` map, `country_to_flag()`, `region_counts()`,
  `build_stats()`, `_read_version_short()`.
- New `visualizer/assets/landing.css` extracted from the inline styles
  (cacheable, ~400 lines).
- Inline vanilla JS (~30 lines) for client-side filter + search across
  the card grid.
- Missing thumbnails generated for Fayetteville NC, Sacramento CA, and
  New York — city requests #8/#9/#10 were merged on 2026-05-20 without
  their thumbs; checklist documented in Obsidian to prevent recurrence.

### Changed

- `_card_html()` rewritten: `<img loading="lazy">` instead of
  `background-image`, flag emoji from `country_code`, module dots replace
  text badges, precomputed `data-search` attribute for fast client filter.
- `build_landing_html()` rewritten with new full-page structure.
- `cities.json` deployed mirror (`visualizer/cities.json`) carries the new
  `country_code` field.

### Accessibility

- WCAG AA contrast verified (text 17.5:1, muted 7.1:1, dim 4.3:1).
- `prefers-reduced-motion` disables pulse + hover transforms.
- `:focus-visible` rings on all interactive elements.
- `aria-pressed` on filter pills, `aria-label` on module dots,
  `<label class="sr-only">` for the search input.

### Performance

- Thumbnails lazy-loaded via `<img loading="lazy">` — page weight on
  initial load drops from ~3–4 MB to ~1.5 MB.
- Google Fonts via `<link rel="preconnect">` + `font-display: swap`.

### Docs

- Design spec: `docs/specs/2026-05-22-landing-redesign-design.md`.
- Implementation plan: `docs/superpowers/plans/2026-05-22-landing-redesign.md`.
- Mockups (3 explored directions): `docs/mockups/landing-redesign/`.
- Thumbnail generation checklist for future city requests in Obsidian.

## [v3.4.0] — 2026-05-19

### Added

- **PBF-based extraction (default):** All four `extract-*` commands now read
  from local `.osm.pbf` files downloaded from Geofabrik by default, instead
  of the Overpass API. Faster per city, no rate limits, fully reproducible,
  and aligned with OSM community guidance against bulk-extracting from
  Overpass.
- New `pbf_region` field in `cities.json` per city (e.g.
  `"north-america/us/minnesota"`).
- New `src/shared/pbf_cache.py`: downloads + caches regional PBFs in
  `~/.cache/cs2-osm-toolkit/pbf/` with a 7-day TTL. `--refresh-pbf` flag
  forces a re-download.
- New `src/shared/pbf_filters.py`: structured filter spec types
  (`FilterSpec`, `Clause`, `TagMatcher`, `SpatialJoin`) that replace
  Overpass QL strings as the filter contract.
- New `src/shared/pbf_client.py`: PBF reader using `pyosmium 4.x`
  `FileProcessor` API. Emits Overpass-compatible JSON so existing
  classification + output code is unchanged. Exposes both `query()`
  (single FilterSpec) and `query_batch()` (multiple specs, single pass).
- `build_pbf_filters()` siblings in `zoning/zones.py`, `vial/zones.py`,
  `services/zones.py` — return structured filter specs equivalent to the
  existing `build_queries()` / `build_*_query()` Overpass QL builders.
- `--source pbf|overpass` and `--refresh-pbf` CLI flags on
  `extract-zoning`, `extract-vial`, `extract-services`, and
  `extract-google-buildings`.
- Opt-in parity integration test (`tests/integration/test_pbf_overpass_parity.py`)
  comparing PBF and Overpass element counts per source key (±20%
  tolerance). Run with `CS2_PARITY_TEST=1`.

### Changed

- Default extraction source is now `pbf` for every `extract-*` command.
- Added `osmium>=3.7.0` (pyosmium) to dependencies. Resolves to 4.3.1 in
  practice; use the 4.x API surface.
- Bumped `version` to `3.4.0` in `src/pyproject.toml`.
- Test suite grew from 184 to 281 passing tests (+97), all green.

### Deprecated

- `--source overpass` mode is kept as a fallback but will be removed in
  v4.0.0.
- `src/shared/overpass_client.py` will be removed in v4.0.0.

### Performance

Single-pass extraction via `query_batch()` (added late in v3.4.0
development after the per-source re-read approach was measured at 100+
min for Minneapolis). Measured Minneapolis zoning:
**1169 s (19 min 29 s)** for 10 source categories on a cached 262 MB
Minnesota PBF, producing 204,493 classified polygons. Subsequent cities
in the same region (e.g., Madison) skip the download and reuse the PBF.

### Known Limitations

- **Longitude buffer approximation in spatial join:** 1° latitude ≈ 111 km
  is used for both axes, overstating longitude at non-equatorial latitudes
  (~40% at 45°N). Acceptable for 5–10 m "around" semantics used in the
  mixed-apartments matcher; revisit if larger buffers are introduced.
- **Compound-tag regex approximation:** Overpass patterns like
  `["building:use"~"residential"]` are approximated as list-equality in
  PBF filters (`["residential", "residential;commercial"]`). Some rare
  multi-value `building:use` tags may go unmatched.

### Migration Notes

Existing users: re-run any `extract-*` command — it will auto-download the
regional PBF for your city's `pbf_region` on first use, then reuse the
cache. To opt back into Overpass temporarily: append `--source overpass`.

If your city in `cities.json` does not have `pbf_region`, the extractor
will exit with a clear error telling you to add it or fall back to
`--source overpass`. The seven default cities (Minneapolis, Amsterdam,
Madison, Charleston, Mafra, Trondheim, Bacau) all have `pbf_region`
preconfigured.

---

## [v3.3.x] and earlier

See git history (`git log --oneline`) for changes prior to v3.4.0. The
toolkit was renamed from `cs2-minneapolis-osm-toolkit` to
`CitiesSkylines2-osm-toolkit` in May 2026, and the multi-city architecture
landed across the v3.x series.
