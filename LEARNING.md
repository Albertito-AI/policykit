# Did the factory use less electricity?

**RegNav · A 12-minute exercise in reading emissions figures.** All quantities, factors and organisations in this lesson are fictional. A calculator is optional.

A draft report for facility A says, “Electricity emissions fell from 500 to 200 kilograms, a 60% improvement.” The arithmetic is right. What would you need to check before accepting the sentence?

## Rebuild the two figures

Open the [training inventory](examples/esg/inventory.json). Find the two electricity entries under `activities`. Match each to its `factor_id` and `factor_version` under `factors`. Both entries give 2 megawatt-hours on 30 June 2025. The factors apply per kilowatt-hour, so first multiply 2 by 1,000.

| Basis in the inventory | Activity | Fictional factor in kg of carbon dioxide equivalent per kWh | Product |
| --- | ---: | ---: | ---: |
| Location-based | 2,000 kWh | 0.25 | 500 kg |
| Market-based | 2,000 kWh | 0.10 | 200 kg |

The two calculations differ by 300 kg. Dividing that difference by 500 gives 60%. Both rows carry the same date and facility. They supply alternative calculations for the exercise. There is no earlier observation from which to measure a fall.

## Try the review yourself

1. An editor adds the figures to give 700 kg for electricity. Explain what this assumes about the entries.
2. Rewrite the draft in one sentence that a reader could check.
3. Suppose next year's location-based factor drops to 0.20 while consumption stays at 2 MWh. Calculate the new estimate and the percentage change in electricity use.

<details>
<summary>Compare your review</summary>

1. The sum treats the two reporting bases as separate contributions. The [workbench guide](docs/ESG_WORKBENCH.md) keeps the two Scope 2 results separate. The fixture supplies no evidence of an additional 2 MWh purchase.
2. “For the 2 MWh example at facility A, the location-based estimate is 500 kg of carbon dioxide equivalent and the market-based estimate is 200 kg.”
3. In this hypothetical year the estimate is 400 kg, down 20% on the same basis. Electricity use changes by 0%. The factor explains the difference.

</details>

**Check your reasoning.** A complete answer identifies the unit, date, basis and factor version. A real review would still need the underlying readings, the reporting boundary and reasons for selecting each factor. This paper exercise provides no assurance about an actual inventory.

For a separate exercise on the wording and review of claims, see the [fictional source workshop](teaching/README.md).
