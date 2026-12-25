# Cleaning decisions

| Step | Rows before | Rows after | Removed | Why |
| --- | --- | --- | --- | --- |
| Drop regions and groups (no iso_code) | 18332 | 16803 | 1529 | We compare countries only |
| Keep 1990 onwards | 16803 | 7349 | 9454 | Recent data is more complete |
| Drop missing co2_per_capita | 7349 | 7312 | 37 | It is the value we explain |

Columns: kept the 10 listed in validate.REQUIRED.

Missing values left in place (filled after the train/test split, to avoid leakage):
gdp 1937, energy_per_capita 141, fossil_share_energy 4547, renewables_share_energy 4547.