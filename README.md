Ghana's cocoa harvest halved in three years, from more than 1 million tonnes in 2021 to 530,000 in 2024. It is one of the world's biggest suppliers of the beans that chocolate is made from. This dataset shows how much cocoa each country has harvested every year since 1961, with the area and the yield, from the UN's Food and Agriculture Organization (FAO).

Updated annually, after FAO's release around the end of December (see Upkeep). The newest year is 2024.

## What stands out

- **Ghana fell furthest.** Its harvest dropped by 517,000 tonnes between 2021 and 2024, more than any other country's, to its smallest since 2003. Ivory Coast's fell by 338,000.
- **Ivory Coast is far ahead of everyone.** It grew 1.9 million tonnes in 2024, 36% of the world's cocoa. It passed Ghana in 1977 and has led ever since.
- **Ecuador's harvest has tripled.** It rose from 132,000 tonnes in 2010 to 404,000 in 2024, passing Brazil, Cameroon and Nigeria. Its yield doubled.
- **Malaysia has all but given up cocoa.** It was the fourth-largest grower in 1990, with 247,000 tonnes. In 2024 it harvested fewer than 500.

Ghana has picked up since. Its 2025/26 crop was about [771,000 tonnes](https://thedailyguardian.com/world/ghana-cocoa-output-hits-771000-tons-exceeding-forecast-report-says-759555/), Reuters reported, but its cocoa board [expects a fall](https://www.sabcnews.com/sabcnews/ghanas-cocoa-production-is-expected-to-fall-16-next-season/) of at least 16% in 2026/27.

## Data

- `data/summary.csv`: one row per country, with the 2024 harvest, share of the world, change over ten years and best year. Start here.
- `data/countries.csv`: one row per country and year, with tonnes harvested, hectares and yield. FAO's name for Ivory Coast is "Côte d'Ivoire".
- `data/regions.csv`: the same for the world, continents and country groups.

For prices, see [commodity prices](https://datahub.io/core/commodity-prices).

## Caveats

- **Years are not cocoa seasons.** The trade counts from October to September. For Ghana, FAO's 2021 matches the 2020/21 season, and so on to 2024. Other countries may differ.
- **Ghana's latest figures are not official.** FAO took 2022 to 2024 from an outside body. They match early [estimates](https://www.icco.org/wp-content/uploads/Production_QBCS-LI-No.-1.pdf) by the International Cocoa Organization (ICCO), which later [cut 2023/24](https://www.icco.org/production_qbcs-li-no-2) to 449,000 tonnes. A [US report](https://agriexchange.apeda.gov.in/MarketReport/0314905042025122912244477.pdf) has 531,000.
- **Smuggled beans may be missing.** Ghana's cocoa board said about [160,000 tonnes](https://www.businessday.co.za/bd/world/africa/2024-09-16-smuggling-eats-into-more-than-a-third-of-ghanas-cocoa-output/) were smuggled out in 2023/24.
- **Older Ghana figures have flaws.** FAO repeats the same number for 2014, 2015 and 2016. It has 700,000 tonnes for 2011, when the cocoa board counted [1.02 million](https://cocobod.gh/news/chief-executives-cocoa-day-message) for the 2010/11 season.
- **ICCO counts less cocoa.** For 2023/24 it has 180,000 tonnes in Indonesia, where FAO has 633,000 for 2024; 1.7 million in Ivory Coast, against 1.9 million; and 4.4 million worldwide, against 5.2 million. By ICCO's count Ghana, not Indonesia, was second in 2023/24.
- **Treat yields as rough.** FAO [warns](https://files-faostat.fao.org/production/QCL/QCL_methodology_e.pdf) of the "scarcity and unreliability of the area figures reported by the countries, as for example for cocoa and coffee".

## Source and licence

Source: FAO. 2025. [FAOSTAT: Crops and livestock products](https://www.fao.org/faostat/en/#data/QCL). Accessed on 23 December 2026. Licence: CC-BY-4.0. The rows used are in [`archive/`](https://github.com/datasets/cocoa-production/tree/main/archive).

Licence: CC BY 4.0. FAO's [database terms](https://www.fao.org/contact-us/terms/db-terms-of-use/en/) say: "Unless specified otherwise in their metadata or webpage, all datasets disseminated through FAO corporate statistical databases (see examples in Annex 1) are licensed under the Creative Commons Attribution-4.0 International licence (CC BY 4.0)". Further terms ask for the credit above, rule out suggesting FAO's endorsement and bar use to promote a company or its products. Shares and ten-year changes were worked out by DataHub; FAO does not endorse this copy.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/cocoa-production/blob/main/.github/workflows/update.yml) checks FAO's file every month. FAO adds a year around the end of December, last on 31 December 2025. The build stops if columns, units or countries change, figures disappear, or totals don't add up. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
