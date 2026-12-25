# Features

- log_gdp_per_capita: income per person; log because it is skewed.
- log_energy_per_capita: energy used per person.
- log_population: size of the country.
- fossil_share_energy: % of energy from fossil fuels.
- renewables_share_energy: % of energy from renewables.
- years_since_1990: change over time.

Left out: co2, because co2 / population is the target (leakage).
Note: CO2 is estimated largely from fuel use, so the energy features are closely tied to the target.
Split: by country, so one country is never in both train and test.