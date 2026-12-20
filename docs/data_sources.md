# Data sources

Every layer is compiled annually for 2001 to 2026, harmonised to a common grid, aggregated to
12 km2 hexagons by coverage-weighted zonal statistics, then to 50 km analysis units weighted by
land area. Input datasets remain under the licences of their original providers.

| Variable | Product | Native resolution | Role | Reference |
|---|---|---|---|---|
| Local forest heterogeneity (3 km) | Derived from the annual binary forest mask | 30 m | Hypothesis variable | Hansen et al. 2013, `10.1126/science.1244693` |
| Forest cover fraction | Global Forest Change | 30 m | Alternative exposure | Hansen et al. 2013 |
| Forest class and degradation | JRC Tropical Moist Forest | 30 m | Environmental | Vancutsem et al. 2021, `10.1126/sciadv.abe1603` |
| Travel friction | Global accessibility surface | 1 km | Detection control | Weiss et al. 2018, `10.1038/nature25181` |
| Rainfall, rainy and dry months | CHIRPS | 5 km | Environmental | Funk et al. 2015, `10.1038/sdata.2015.66` |
| Temperature, dew point, soil moisture | ERA5-Land | 9 km | Environmental | Munoz-Sabater et al. 2021, `10.5194/essd-13-4349-2021` |
| Surface water occurrence | JRC Global Surface Water | 30 m | Environmental | Pekel et al. 2016, `10.1038/nature20584` |
| Elevation and local relief | SRTM and derived terrain indices | 250 m | Environmental | Farr et al. 2007, `10.1029/2005RG000183`; Amatulli et al. 2018, `10.1038/sdata.2018.40` |
| Biome class | Terrestrial Ecoregions of the World | Vector | Environmental | Olson et al. 2001, `10.1641/0006-3568(2001)051[0933:TEOTWA]2.0.CO;2` |
| Protected area fraction | World Database on Protected Areas | Vector | Environmental | UNEP-WCMC and IUCN, Protected Planet |
| Night-time radiance | Calibrated night-lights composite | 500 m | Environmental | Elvidge et al. 2017, `10.1080/01431161.2017.1342050` |
| Settlement intensity | Building footprints | 10 m | Environmental | Provider documentation |
| Bat occurrence | Georeferenced biodiversity records | Point | Environmental | GBIF occurrence download |
| Satellite embeddings | Annual learned surface representation | 10 m | GeoAI representation | Collection documentation |
| Spillover events | Database of the geographic spread of past human ebolavirus outbreaks | Point and polygon | Response | Mylne et al. 2014, `10.1038/sdata.2014.42` |
| Health zone boundaries | GRID3 health zones | Vector | Areal matching for imprecise records | GRID3 |

Processing platform: Google Earth Engine (Gorelick et al. 2017, `10.1016/j.rse.2017.06.031`).

**To verify before publishing:** confirm the exact product and collection identifier used for the
digital elevation model, night-time lights, building footprints and the satellite embeddings
against your Earth Engine inventory, and add the embedding collection's own citation if it
specifies one.
