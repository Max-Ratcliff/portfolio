---
title: "CSE185 Weather"
description: "Market prices versus issued guidance and human forecasts for daily-high temperature, and whether trading costs erase the edge"
date: "November 30 2026"
---

Final project for CSE 185E at UCSC. I compared three forecasts of the daily maximum temperature at Phoenix Sky Harbor: NBM guidance, human forecaster edits, and the implied mean recovered from Kalshi temperature-bucket prices.

The market's implied mean is the most accurate of the three, by 0.2855 F against guidance pooled over 6 cities and 4,206 city-days. The margin tracks how hard the day was, moving from -0.4288 F in the easiest tercile of guidance error to -1.0881 F in the hardest, though most of that spread is arithmetic: the terciles rank days by the same guidance error the margin subtracts. The edge does not survive trading: the Phoenix half-spread plus fees cost $0.0873 a day against a $0.0012 midpoint gain, and the rule returns -0.0129 dollars per traded day across 24 cities.

A separate ablation asked whether fresh observations from neighboring stations add skill. They leave MAE unchanged, +0.035 F with an interval spanning zero. Conditioning that aggregation on wind alignment produces a correction to the guidance that lowers CRPS from 1.415 to 0.879.

The paper: [Market Prices Beat Guidance on Average; Cheap Buckets Did Not Pay After Costs in Our Autumn Sample](/projects/CSE185-weather/RatcliffMaxFinalProjectDraft.pdf).
