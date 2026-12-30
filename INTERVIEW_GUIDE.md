# Explaining ThirstyCloud

I screened 51 districts for a closer look. I used water pressure, cooling exposure and the power mix. Hassan narrowly led Mysuru. A 3.71-point lead is small enough that I would investigate both.

## Walkthrough
Start with the raw tables. Match stations to the correct district within each state. Check that every join is unique and every power subtotal reconciles. Exclude incomplete comparisons. Convert each factor so higher means better, combine them and test other weights. Use clustering to describe similar risks. Finally, translate electricity use into water demand for a hypothetical cooling design.

## Ten interview questions

1. **Why districts?** Extraction data comes at this level. Joining finer points to it cannot reveal individual site conditions.
2. **How did you prevent duplicate records?** I checked each source key, enforced a one-to-one climate join and allowed many districts to share a state power record.
3. **What did you do about missing data?** I excluded Madurai and Nagapattinam and checked for unexpected exclusions on every run.
4. **What does extraction above 100% mean?** Reported annual abstraction exceeds the estimated annual extractable groundwater resource.
5. **Why does Hassan win?** Its lower mean maximum temperature offsets its higher extraction stage. Both leading districts share Karnataka's power score.
6. **Why those weights?** Water is the main screening question. Temperature affects cooling. The broader state proxy gets less influence.
7. **What does 81.6% mean?** Hassan ranked first in 816 weight combinations. This measures sensitivity to preferences. It gives no probability of commercial success.
8. **Why four clusters?** Four was the design brief. I minimised within-group squared distance across 64 starts. The narrow power range makes heat and water more influential.
9. **How do you calculate water demand?** One continuous MW consumes 24,000 kWh daily. At 0.36 litres per kWh that gives 8,640 litres per MW-day. Multiply by average IT MW. Avoid summing a single hypothetical facility across districts.
10. **What would you add next?** Verify a local water budget, measured cooling performance and grid connection capacity. Expand boundary and basin coverage before comparing more states.
