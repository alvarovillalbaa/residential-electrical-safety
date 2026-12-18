# EN-08 · What can the available fire records tell us about a residential garage?

**The household comparison is unresolved.** Denmark reports fewer fire callouts per registered electric or hybrid vehicle across all settings than per other vehicle. The available parking records cannot isolate risk in a private garage, identify charging as the cause or compare motor types. A stationary battery introduces a different exposure. Combining its incident rate with fleet averages would give an unsupported household estimate.

## What changes the conclusion?

The [Danish Emergency Management Agency parking report, pp. 1–3](https://www.brs.dk/globalassets/brs---beredskabsstyrelsen/dokumenter/forskning-statistik-og-analyse/2026/-faktaark-p-anlag-.pdf) covers 37 vehicle fires in covered parking facilities during 2017–25. The text reports 31 conventional, four electric and one hybrid vehicle fire. These sum to 36. We retain one unassigned incident and test allocation to either class. Eighteen incidents involved facilities associated with residential buildings. Without a cross-tabulation, anywhere from zero to five of the five identified electric or hybrid cases could belong to those facilities. Several incidents involved multiple vehicles. Involvement does not imply ignition origin.

Among classified cases, **the rate comparison flips at an electric and hybrid share of 13.89% of parked vehicle-hours**. If the combined group represented 10% of hours, its descriptive rate ratio would be 1.45. At 20% it would be 0.65. Assigning the extra incident to one class or the other moves the parity threshold to 13.51–16.22%. The split for electric vehicles alone versus conventional vehicles is 11.43% of that pair's exposure. For hybrid versus conventional vehicles it is 3.13%. All percentages are algebraic thresholds under the stated counting assumptions. Actual parked hours by class are unavailable.

The [2025 nationwide Danish report](https://www.brs.dk/da/nyheder/2026/data-fra-beredskabsstyrelsen-viser-at-el--og-hybridbiler-gar-sjaldnere-i-brand-end-fossilbiler/) gives 1.0 versus 4.0 fires per 10,000 vehicles, electric and hybrid combined versus other vehicles. Those rounded registration-normalized frequencies imply a ratio of 0.25. At that ratio, average harm per incident would have to be four times higher for equal expected harm per registered vehicle. **Four is a break-even calculation.** No severity multiplier was measured. Different fleet age, use and reporting can change the comparison.

## Stationary storage and consequences

[Hölting et al., pp. 6–7](https://publications.rwth-aachen.de/record/1010799/files/1010799.pdf) located 32 home storage incidents in Germany through 8 November 2023 using online reports. Their extrapolation of 37.5 incidents over an average 820,919 installations implies about **0.457 per 10,000 systems annually**. If only half the incidents were captured, the same denominator would imply 0.914. Neither reporting completeness nor an individual home's risk is established. The study also tests quarter and three-quarter capture. These are sensitivity scenarios, without claimed confidence coverage.

[FSRI's four garage experiments](https://fsri.org/research-update/considerations-fire-service-response-residential-energy-storage-system-incidents) show why severe fire and explosion outcomes merit separate study. The experiments do not estimate how often a household incident occurs. The [U.S. Fire Administration's EV charging guidance](https://www.usfa.fema.gov/prevention/vehicle-fires/electric-vehicles/) also identifies electrical injury as a distinct endpoint. The fire data do not quantify shock risk.

## Evidence needed next

Match garages by building type, geography, calendar time and installation characteristics. Record occupied hours for conventional, hybrid and battery-electric vehicles, separating parked and charging hours. Include homes with and without stationary storage and co-located vehicles. Capture installed energy, chemistry, prior damage, charging equipment, wiring, ignition origin, credible near misses, injuries and property loss. Only evaluate motor technology where those strata have adequate overlapping exposure. The present analysis leaves these quantities explicitly unidentified.

The calculations independently reconstruct each hypothetical rate ratio from a 10,000-hour exposure split, test missing and zero denominators, and retain uncertainty about the unclassified incident. They support study design and cannot certify a garage, vehicle or installation.

## Reproduction

Run `python3.12 -B run.py --verify` in this directory. It checks [frozen inputs](freeze.json), recomputes the [registered study](protocol.json) offline, runs the checks and requires byte-identical [results](result.json). The local freeze records identity without independent preregistration. A changed model or cohort needs a successor version.
