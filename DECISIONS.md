# Scope and design
Rebuilt the analysis and workbook from scratch using only archived source inputs and provenance from the earlier collection. No prior scores or workbook objects were imported. See SOURCES.md for access failures. The sample is purposive and limited to six states. IMD station locations represent districts approximately. Aqueduct basin stress and district polygons were unavailable. Market coverage is incomplete and excluded from scoring.

Use annual mean daily maximum temperature for heat. Morning humidity is context because it is measured at a different time. Require complete rows for comparison. Map five station aliases explicitly in pipeline.py. Break exact ties in state and district order.

Water gets 50% because the question prioritises extraction pressure. Heat gets 30% as a cooling proxy. State power receives 20% due to coarse geography. Keep the renewable share on its natural percentage scale to avoid stretching a small six-state difference. Normalise water and heat within the pilot. These weights are analytical choices.

For scenarios use average continuous IT load. Multiply nameplate IT MW by utilisation before entry. The US WUE anchors illustrate sensitivity. No local consumption is inferred.
Expansion used readable IMD annual rows matched to the national CGWB report. The station aliases include Yavatmal and Kozhikode. Cluster labels use mean stage of at least 150% for extreme extraction, then temperature below 31 or at least 33 degrees for cooler and hotter groups. Other districts form the lower-extraction group. The simulator keeps the same sample.
