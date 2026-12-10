---
title: "CSE185 Weather"
description: "Market prices versus issued guidance and human forecasts for daily-high temperature, and whether trading costs erase the edge"
date: "November 30 2026"
---
Final project for CSE 185E at UCSC. I compared three forecasts of the daily maximum temperature at U.S. airports: NBM guidance, the local forecaster's number, and the forecast implied by Kalshi temperature-bucket prices.

The market's implied high lands 0.2855 F closer to the observed high than NBM does, pooled over 6 cities and 4,206 city-days, and it holds in Phoenix through the morning and at 09:00 and 13:00 on the settlement day. Miami is the one city where NBM edges ahead inside an interval that includes a tie. The edge is not uniform: on days NBM does not revise between its two evening runs the market's margin shrinks to zero, and on the hardest third of days it widens to -1.0881 F, though that split is partly arithmetic because the terciles rank days by the same NBM error the margin subtracts.

The accuracy does not pay. In Phoenix the midpoint rule gains $0.0012 a day and loses $0.0861 after the half-spread and fees; selling cheap interior buckets across 24 cities returns -0.0129 dollars per traded day, and no cheaper rule clears its costs either. For my own Phoenix model, adding six neighboring stations changes MAE by +0.035 F with an interval spanning zero, while training the model to correct NBM rather than predict the high lowers CRPS from 1.415 to 0.879.

The paper: [Prediction Markets Beat National Daily-High Temperature Forecasts, Yet Trading Them Lost Money After Costs](/projects/CSE185-weather/CSE185-weather-draft.pdf).

The poster: [CSE185 weather poster](/projects/CSE185-weather/CSE185-weather-poster.pdf).
