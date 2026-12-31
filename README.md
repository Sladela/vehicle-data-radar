# Vehicle Data Radar

Free tools with official open data about vehicles. No account and no cookies. Visits are counted without knowing who you are, with [GoatCounter](https://www.goatcounter.com/).

**Open the website:** https://sladela.github.io/vehicle-data-radar/

| Tool | What it does | Page |
|---|---|---|
| Vehicle recalls | Search a brand or model and see its official recalls in six regions | `recalls.html` |
| Part recalls | Search recalls of tyres, child car seats, helmets, brakes, lights and other products | `parts.html` |
| Part numbers | Write a part number, see the numbers of other manufacturers for the same part, and search it in their official catalogues | `cross.html` |
| New registrations | Compare new vehicles by country, year and type of energy | `registrations.html` |
| Industry news | What the makers of vehicles and parts publish on their own pages, and what the press writes. Follow only the companies you choose | `news.html` |
| Trade fairs | Fairs of the industry by month, type of vehicle and country | `fairs.html` |
| Countries | A sheet for each country: people, economy, trade in vehicles and parts, import duties, agreements, approval and barriers | `countries.html` |
| Industry directory | Companies by country and by official type of vehicle, with associations, trade fairs and news with a short summary | `industry.html` |
| Workshops | Workshops by country, type of vehicle, type of work, town and network | `workshops.html` |

In preparation: real fuel use compared with the official figure.

## Sources

| Data | Source | Since |
|---|---|---|
| Recalls, Europe | Safety Gate, European Commission | 2005 |
| Recalls, United States | NHTSA | 1966 |
| Recalls, Canada | Transport Canada | 1975 |
| Recalls, United Kingdom | DVSA | 1992 |
| Recalls, Japan | MLIT (2025 is missing) | 2012 |
| Recalls, Israel | Ministry of Transport | 2000 |
| Part recalls | NHTSA, Transport Canada, Safety Gate, DVSA, MLIT | 1969 |
| Part numbers | PUB LOG, US Defense Logistics Agency | Edition of November 2026 |
| New registrations, Europe | Eurostat | 2012 or 2013 |
| Industry news | The page of each company, trade magazines and the GDELT Project | Last 13 months |
| Industry directory | United Nations (M49 and R.E.3), public lists of members of the associations, Wikidata, and the page of each company | December 2026 |
| Workshops | © OpenStreetMap contributors (ODbL), All the Places (CC0), GeoNames (CC BY 4.0). The files of `data/workshops` are under the ODbL | December 2026 |
| Workshop registers of Spain (`data/workshops/r`) | Government of Catalonia, open licence with attribution; Junta de Castilla y León, CC BY 4.0. Only companies | December 2026 |
| Workshop registers of Czechia (`data/workshops/r`) | Ministry of Transport, open data; ÚNMZ, public register | December 2026 |
| Workshops of Poland (`data/workshops/r`) | GUM, public register of tachograph workshops; the finders of ProfiAuto Serwis, MaXserwis, Nexus Auto and EuroWarsztat | December 2026 |
| Workshops of the United Kingdom (`data/workshops/r`) | DVSA, list of MOT test stations, Open Government Licence v3.0; nidirect, tachograph centres of Northern Ireland | September and December 2026 |
| Workshops of the Netherlands (`data/workshops/r`) | RDW, recognised companies, open data in the public domain; the finder of TruckXL | December 2026 |
| Workshops of Slovakia (`data/workshops/r`) | TESTEK, inspection stations; S-EKA, emission stations; ÚNMS SR, authorised tachograph workshops: public official lists; the pages of the network Q-Service | December 2026 |
| Workshops of Hungary (`data/workshops/r`) | Public partner list of Continental tyres: dealers and tyre workshops | December 2026 |

## How it works

1. The notebooks in `notebooks` download the official files, clean them and make the files in `data`. Every step is explained inside.
2. The pages have no server. They read the small files in `data`.

## Update the data

GitHub updates most of the data by itself (`.github/workflows`):

| Data | When |
|---|---|
| Industry news | Several times a day |
| Vehicle recalls, part recalls | Every day |
| Workshops from OpenStreetMap | Twelve countries every day, so every country comes round in about three weeks |
| Registrations | Every Monday, when the source has new figures |
| Websites of the companies | Every Monday. A link that is not found for four weeks is taken away |
| Official registers of workshops: United Kingdom, Netherlands, Sweden | On the 3rd of each month |

New data goes online only if it is complete. If a source fails, the last good data stays.

By hand, now and then: the part numbers, the networks of workshops and the registers of other countries, because they have no file that a program can download.

You can also run a notebook in Google Colab and replace the folder `data/recalls`, `data/parts` or `data/registrations` with its output.

For the part numbers, download PUB LOG from the US Defense Logistics Agency and run the scripts in `tools/cross`.

## Limits

- Industry directory: it is not complete.
- Recalls: only the manufacturer can confirm if one vehicle is affected, using its VIN.
- Recalls: do not add the countries together. The same defect is often recalled in several places.
- Recalls: more recalls does not mean a worse brand.
- Part recalls: the product groups are made for this project with word rules. Japan covers only tyres and child seats.
- Part numbers: strong in trucks, engines, filters and bearings, with few parts of European and Asian cars. "Same part" does not say that the part fits your vehicle. Always check with the manufacturer.
- Part numbers: the links to the catalogues of the manufacturers only open their public search pages. We copy no data from them, and we do not know which ones have your part.
- Part numbers: the list of manufacturers by country was written by hand and is not complete.
- Registrations: some countries do not send every year or every type of energy. The page shows what is missing.
- Registrations: the source has no brands or models.

## Licence

The code is under the MIT licence (see `LICENSE`). The data keeps the licence of each source:

- Safety Gate, the EU rapid alert system for dangerous non-food products, European Commission.
- NHTSA, United States.
- Contains information licensed under the Open Government Licence – Canada. Source: Transport Canada.
- Contains public sector information licensed under the Open Government Licence v3.0. Source: DVSA, United Kingdom.
- MLIT, Japan. Edited and cleaned for this project.
- Ministry of Transport and Road Safety, Israel (data.gov.il), Creative Commons Attribution. Categories translated.
- Eurostat, European Union. Energy groups calculated for this project.
- PUB LOG, public catalogue of the US Defense Logistics Agency. Brand names belong to their owners.

This project is independent and is not endorsed by any of these organisations.
