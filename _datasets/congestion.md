---
area_of_interest: Delaware Valley Region
category:
- Planning / Zoning
- Transportation
created: '2024-08-05T19:04:06.439258'
license: DVRPC Data License
maintainer: Ian Schwarzenberg
maintainer_email: ischwarzenberg@dvrpc.org
maintainer_link: https://www.dvrpc.org
maintainer_phone: null
modified: R/P1Y
notes: "One measure used to analyze roadway reliability is the Planning Time Index\
  \ (PTI). It is the ratio of the 95th percentile travel time relative to the free-flow\
  \ (uncongested) travel time. PTI helps in understanding the impacts of nonrecurring\
  \ congestion from crashes, weather, and special events. It approximates the extent\
  \ to which a traveler should add extra time to their trip to ensure on-time arrival\
  \ at their destination. A value of 1.0 indicates a person can expect free-flow speeds\
  \ along their route. A 2.0 index value indicates a traveler should expect that the\
  \ trip could be twice as long as free-flow conditions. PTI values from 2.0 to 3.0\
  \ indicate moderate unreliability, and ones greater than 3.0 are highly unreliable.\
  \ \r\n\r\nThe data comes from aggregated Global Positioning System probe data—anonymized\
  \ data from mobile apps, connected vehicles, and commercial fleets—provided to the\
  \ Probe Data Analytics (PDA) Suite by INRIX, a travel data technology company. The\
  \ PDA Suite was created by a consortium of sponsors, including the Eastern Transportation\
  \ Coalition and the University of Maryland.\r\n\r\nPTI values by region, subregion,\
  \ and county are grouped either as highway facilities or local roads. Highways are\
  \ roadway segments classified as interstates, turnpikes, and expressways in the\
  \ PDA Suite. Local roads are segments classified as U.S. routes, state routes, parkways,\
  \ frontages, and others. The PDA Suite reports weekday hourly averages by facility\
  \ type and direction. Average weekday values are reported by facility type and direction,\
  \ within the following time periods:\r\n\r\n- Morning (AM): 6:00 AM–9:59 AM;\r\n\
  - Midday (MD): 10:00 AM–2:59 PM;\r\n- Evening (PM): 3:00 PM–6:59 PM;\r\n- Nighttime\
  \ (NT): 7:00 PM–5:59 AM; and\r\n- Daily: 12:00 AM–11:59 PM.\r\n\r\nAlthough INRIX\
  \ data collection precedes years reported in Tracking Progress, early years of reporting\
  \ are highly variable based on a lack of facility coverage. The years from 2011\
  \ onward show higher stability for highway facilities for most counties and for\
  \ the region. For local facilities, 2014 and beyond is where values seem most stable\
  \ due to more widespread facility coverage.\r\n\r\nHistoric data for the federal\
  \ Transportation Performance Management (TPM) system performance reporting requirements\
  \ is shown. These are Level of Travel Time Reliability (LOTTR), Level of Truck Travel\
  \ Time Reliability (TTTR), and Annual Hours of Peak-Hour Excessive Delay (AHPHED).\
  \ The entire states of Pennsylvania and New Jersey are included for LOTTR and TTTR,\
  \ so the region’s figures can be compared with statewide data.\r\n\r\nLOTTR is used\
  \ to calculate the percentage of roadway segments that are considered reliable.\
  \ A road segment with an LOTTR of less than 1.5 is considered reliable. Reliable\
  \ segment lengths in miles are multiplied by their Annual average daily traffic\
  \ (AADT) values times the average number of people in a vehicle. Then, this sum\
  \ is then divided by the exact same product for all road segments, to get the resulting\
  \ percentage of roadway that is reliable for the geography. \r\n\r\nTTTR measures\
  \ how consistent travel times are for trucks on interstates. This can be helpful\
  \ with analyzing goods movement along the region’s interstates. TTTR is calculated\
  \ by dividing the 95th percentile of travel times by the 50th percentile of travel\
  \ times, using the highest value over the Morning (AM), Midday (MD), Evening (PM),\
  \ Nighttime (NT), and weekend. Each interstate segment multiplies its length by\
  \ the travel time ratio, the results are summed and then divided by total Interstate\
  \ length in the geography to determine the area’s TTTR value. \r\n\r\nAHPHED is\
  \ the average number of hours per year spent by motorists driving in congestion\
  \ during peak periods. This can be useful for analyzing the impact of congestion\
  \ from an individual’s perspective, since it analyzes how many hours the average\
  \ person spends stuck in congestion. The figures used are based on the 2010 urbanized\
  \ area boundaries in the Census. In 2020, they were renamed to urban areas. There\
  \ are only Mercer County PHED values from 2021 onward, because they only apply to\
  \ the second four-year TPM performance period, when the Trenton, NJ Urban Area was\
  \ required to track metrics and set performance targets. AHPHED per capita is that\
  \ figure divided by the urban area’s population during that year.\r\n\r\nIt is also\
  \ important to measure PTIs along the roads buses travel, to measure how reliable\
  \ the roads are that commuters travel on. To calculate the agency and division type\
  \ combination PTIs, for each route, all their segments’ planning times from 7-8\
  \ AM, 8-9 AM, 4-5 PM, and 5-6 PM are first summed. Then, those are divided by the\
  \ sums of those segments' free-flow travel times for those same time periods, to\
  \ get one PTI per time period for each route. Then, the highest of those four PTIs\
  \ is taken to get one maximum peak hour PTI per route. Then, for each agency and\
  \ division type combination, all of their routes’ maximum peak hour PTIs are averaged\
  \ for each year to get the PTIs. Since all NJ Transit routes in the DVRPC region\
  \ are part of their Southern Division, NJ Transit only has one agency and division\
  \ mode combination. SEPTA has two: “City” and “Suburban”. SEPTA splits their bus\
  \ routes into their urban routes, all within their City Transit Division, and their\
  \ suburban routes, which are in their Victory and Frontier divisions. The Victory\
  \ and Frontier divisions have been grouped into their own “Suburban” division type.\r\
  \n\r\nCongestion is susceptible to external forces like the economy. A downturn\
  \ can reduce congestion, but this reflects fewer and shorter trips for households\
  \ and businesses during lean times and may not represent an improvement. Therefore,\
  \ it may be useful to correlate these results with the Miles Driven indicator."
organization: Delaware Valley Regional Planning Commission (DVRPC)
resources:
- description: ''
  format: CSV
  name: Annual Hours of Peak Hour Excessive Delay (AHPHED) by County
  url: https://catalog.dvrpc.org/dataset/c1bd9a0d-fd09-4f25-b520-cd7d9bb75c51/resource/e079abee-6d58-4c29-82e8-90917d735b0a/download/reliability.ahphed_by_county.csv
- description: ''
  format: CSV
  name: Annual Hours of Peak Hour Excessive Delay (AHPHED) by Region
  url: https://catalog.dvrpc.org/dataset/c1bd9a0d-fd09-4f25-b520-cd7d9bb75c51/resource/ce09b6d6-0651-453d-be49-27d4138d1c13/download/reliability.ahphed_by_region.csv
- description: ''
  format: CSV
  name: Annual Hours of Peak Hour Excessive Delay (AHPHED) by Urban Area
  url: https://catalog.dvrpc.org/dataset/c1bd9a0d-fd09-4f25-b520-cd7d9bb75c51/resource/7914a44e-a063-4393-930d-379860a2fdf9/download/reliability.ahphed_by_urban_area.csv
- description: ''
  format: CSV
  name: Reliability by County
  url: https://catalog.dvrpc.org/dataset/c1bd9a0d-fd09-4f25-b520-cd7d9bb75c51/resource/d07f6493-3683-4a2a-8525-b3346b93c971/download/reliability.reliability_by_county.csv
- description: ''
  format: CSV
  name: Reliability by Region
  url: https://catalog.dvrpc.org/dataset/c1bd9a0d-fd09-4f25-b520-cd7d9bb75c51/resource/f4a21539-f508-4d49-8177-4d6c9e0978d9/download/reliability.reliability_by_region.csv
- description: ''
  format: CSV
  name: Reliability by State
  url: https://catalog.dvrpc.org/dataset/c1bd9a0d-fd09-4f25-b520-cd7d9bb75c51/resource/f3a27c48-3aa3-40e8-ad2c-3b671f142a1e/download/reliability.reliability_by_state.csv
- description: ''
  format: CSV
  name: Planning Time Index (PTI) by County
  url: https://catalog.dvrpc.org/dataset/c1bd9a0d-fd09-4f25-b520-cd7d9bb75c51/resource/4ffb0953-4538-40c6-a178-13808d412b9f/download/reliability.planning_time_index_by_county.csv
- description: ''
  format: CSV
  name: Planning Time Index (PTI) by Region
  url: https://catalog.dvrpc.org/dataset/c1bd9a0d-fd09-4f25-b520-cd7d9bb75c51/resource/b6e9a9fc-b01c-4f83-b8a0-b8ccd059bd71/download/reliability.planning_time_index_by_region.csv
- description: ''
  format: CSV
  name: Truck Travel Time Reliability (TTTR) by County
  url: https://catalog.dvrpc.org/dataset/c1bd9a0d-fd09-4f25-b520-cd7d9bb75c51/resource/858c4acd-3721-4a85-b460-2731a4c3aae3/download/reliability.tttr_by_county.csv
- description: ''
  format: CSV
  name: Truck Travel Time Reliability (TTTR) by Region
  url: https://catalog.dvrpc.org/dataset/c1bd9a0d-fd09-4f25-b520-cd7d9bb75c51/resource/641154d8-991d-408e-b771-f7942ffc7658/download/reliability.tttr_by_region.csv
- description: ''
  format: CSV
  name: Truck Travel Time Reliability (TTTR) by State
  url: https://catalog.dvrpc.org/dataset/c1bd9a0d-fd09-4f25-b520-cd7d9bb75c51/resource/a187a79d-a792-418d-b947-7c92a172b802/download/reliability.tttr_by_state.csv
- description: ''
  format: CSV
  name: Average Highest PTI Across Peaks by Agency, Division Type, and Region
  url: https://catalog.dvrpc.org/dataset/c1bd9a0d-fd09-4f25-b520-cd7d9bb75c51/resource/dd8da5ee-925d-42d3-82e3-5801fbf13583/download/reliability.avg_maxptiwrst_by_agency_div_type_by_region.csv
schema: philadelphia
source: INRIX
tags: []
time_period: null
title: Congestion
usage: unrestricted_without_agreement
---
