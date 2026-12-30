# Rwanda grid atlas

An interactive map of Rwanda's electricity grid, with a simulated typical day and what-if tests.

By Gilbert Urinzwenimana.

To just see it, open `index.html` in a browser. It needs no server. Without internet, only the font changes.

## Files

| File | What it does |
|---|---|
| `index.html` | The finished page, with code and data inside. Don't edit this one; it is generated. |
| `src/tpl.html` | The page: layout, styles, map drawing, buttons and all the text |
| `src/model.js` | The simulation: demand curve, plant dispatch, DC power flow |
| `src/proj.js` | Planned projects used in the What if view |
| `src/build.py` | Plants, access rates, population and network links; writes `src/data.json` |
| `src/est.py` | Estimated positions of the small sources, with confidence and basis |
| `src/ways.txt` | Power line routes from OpenStreetMap (id, kV, circuits, points as degrees x 10000) |
| `src/pack.py` | Combines page, model and data into `index.html` |
| `src/test.js` | Checks the model |
| `data/` | District (adm2) and sector (adm3) boundaries |
| `rwanda_small_sources_coordinates.csv` | Small source positions, ready for QGIS |

## Rebuild after a change

You need Python 3 and, for the checks, Node.js.

```
pip install -r requirements.txt
cd src
python build.py
python pack.py
node test.js
```

If you change only `tpl.html`, `model.js` or `proj.js`, you can skip `build.py`.

## Common changes

- **Text, colours, your name:** `src/tpl.html`
- **Demand curve:** `SHAPE` at the top of `src/model.js`
- **Line and transformer limits:** `RATE` in `src/model.js`
- **Order in which plants run:** `dispatch` in `src/model.js`
- **Plant capacity or position:** the plant table in `src/build.py`
- **Access rates by district:** `tot` and `off` in `src/build.py`

The findings under the map are typed text in `tpl.html`. They don't update when the model changes, so run `node test.js` and correct them by hand.

## How the model works

1. Demand for each hour is the evening peak times `SHAPE`. It is shared between substations by population and grid access, with Kigali fixed at 50%.
2. Plants run in a set order until demand is met. Any gap is unserved demand, shared equally across the connected area.
3. A DC power flow gives the MW and direction on each line.

It ignores voltage, line losses, stability and the 30 and 15 kV networks. Line limits, impedances and the demand curve are assumptions. Don't use it for grid operation, investment or safety decisions.

## Data credits

- Lines and most locations: © OpenStreetMap contributors, ODbL. Keep this credit on anything you share.
- Boundaries: geoBoundaries
- Plants, projects and access rates: Rwanda Energy Group (REG)
- Peak demand and generation: RURA Annual Report 2025/26
- Population: NISR census 2022
- Jabana 1 position: WRI Global Power Plant Database

No open licence was found for the REG and RURA documents, so check their terms before publishing widely.

Inspired by StromAtlas by Hillol Sarker Jogesh: https://hillol.de/stromatlas/

Code written with Claude (Anthropic).
