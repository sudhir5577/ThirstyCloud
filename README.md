# ThirstyCloud | Where should India's next AI data centre go?

**Investigate Hassan and Mysuru first among 51 districts in six states.** Hassan has a cooler climate. Mysuru has a lower extraction stage and more consistent top-ten placement.

Open **Dashboard.html** locally. No installation is required. Select a state, choose a district from the list or compare two candidates. The station map works offline. Optional street tiles require internet access.

![Interactive station map and ranking](screenshots/map.png)

## What changes the shortlist?

- Hassan scores **86.45** against Mysuru's **82.74**. Its mean daily maximum is 1.1°C lower, while extraction is 14.13 percentage points higher.
- Hassan ranked first in 816 of 1,000 weight trials. Mysuru held a top-ten place in 994 trials versus Hassan's 970. These frequencies measure sensitivity to analyst priorities.
- Fourteen districts exceed 100% extraction. For a continuous 100 MW IT load the illustrative water range is 864,000–1,152,000 litres per day. These estimates assume 0.36–0.48 L/kWh and exclude indirect electricity-related water use.

![District comparison](screenshots/compare.png)
![Water and weighting scenarios](screenshots/simulator.png)

## Architecture

```mermaid
flowchart TD
 A[CGWB and Jal Shakti] --> J[District joins and checks]
 B[IMD stations] --> J
 C[CEA state allocation] --> J
 J --> D[Score and cluster districts]
 D --> E[1000 random weight trials]
 E --> F[District CSV]
 G[STT city list] --> F
 F --> H[Interactive dashboard]
 F --> I[Tableau import]
```

## Reproduce

Use Python 3.11 or newer in this directory.

```sh
python -m pip install -r requirements.txt
python pipeline.py
python preview.py
python verify.py
```

The optional screenshot test uses Node.js, Playwright and Chrome. Run `npm install --no-save playwright` and `node render.cjs`. Tableau Public imported all 51 rows and 23 fields via Text File → data/final/districts.csv. The screenshots show the HTML dashboard.

## Method

The sample covers Karnataka (8), Kerala (3), Madhya Pradesh (16), Maharashtra (10), Rajasthan (6) and Tamil Nadu (8). The pipeline checks district keys, missingness, power totals and 35 additional groundwater ratios. Madurai lacked humidity and Nagapattinam had a saline classification. No values were imputed.

Water and heat each use 100 × (sample maximum − value) / sample range. The score weights lower extraction at 50%, cooler mean highs at 30% and renewable share including hydro at 20%. State power stays on its original percentage scale. A uniform Dirichlet draw with seed 42 varies all three weights jointly. K-means uses 64 starts on the three component scores. Cluster names describe group averages.

| Risk profile | Districts | Mean stage | Mean high | Renewable share |
|---|---:|---:|---:|---:|
| Cooler, higher renewable share | 7 | 89.93% | 30.33°C | 63.69% |
| Extreme extraction | 3 | 279.63% | 33.63°C | 69.71% |
| Hot, moderate extraction | 16 | 79.66% | 33.96°C | 53.48% |
| Lower extraction, lower renewable share | 25 | 62.83% | 32.28°C | 46.44% |

## Limits

This is a purposive screening sample. Extreme values such as Jaisalmer's 357.67% extraction compress differences among lower-stage districts. Rankings change when the sample changes. IMD stations approximate local conditions. Morning humidity is descriptive. Aqueduct stress and district polygons were unavailable. CEA allocated capacity cannot establish hourly clean energy supply. STT coverage is incomplete. Verify local water permissions, cooling design, fibre, flood risk, land and grid connections before any site decision.

See [sources](SOURCES.md), [decisions](DECISIONS.md) and [interview guide](INTERVIEW_GUIDE.md).
