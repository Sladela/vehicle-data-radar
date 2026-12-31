# How the country sheets are made
`build_countries.py <folder>` reads these files, all of them open to the public:
- `wb.json`: World Bank, https://api.worldbank.org/v2 (newest value of each indicator)
- `wd.json`: Wikidata, capital, currency, languages and side of the road
- `baci.json`: sums of CEPII BACI (HS22), https://www.cepii.fr/DATA_DOWNLOAD/baci/data/
- `tp/`: WTO tariff profiles, https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TariffProfiles_E.zip
- `rta.xlsx`: WTO trade agreements, https://rtais.wto.org/UI/ExportAllRTAList.aspx
- `un58.txt`: parties of the 1958 agreement, UN Treaty Collection, chapter XI-B-16
- `bar.json`: barriers of Access2Markets, https://webgate.ec.europa.eu/barriers/public/v1/barriers
The very new agreements of the European Union are written by hand in the file: check them with each update. Then run `page.py` and `tools/menu.py`.
