---
area_of_interest: Delaware Valley Region
category:
- Transportation
- Planning / Zoning
created: '2026-01-06T20:32:54.171256'
license: null
maintainer: DVRPC GIS
maintainer_email: gis@dvrpc.org
maintainer_link: https://www.dvrpc.org
maintainer_phone: null
modified: null
notes: "The CMP Objective Measures GIS layer includes scoring by road segment where\
  \ congested road segment locations that meet CMP Objective Measure criteria than\
  \ others contain higher score totals and are given stronger consideration for managing\
  \ congestion. The final mapping is a composite of all the scores where a maximum\
  \ score of 15 can be attained, and road segment locations with scores greater than\
  \ nine are shown in brown.\nThe CMP Objective Measures include: 1) increase mobility\
  \ and reliability; 2) integrate modes and increase accessibility; 3) modernize infrastructure;\
  \ 4) achieve Vision Zero; 5) make global connections; 6) strengthen security and\
  \ enhance emergency preparedness; and 7) support Long-Range Plan principles.\nCMP\
  \ Objective Measure Database Fields\nSegID – INRIX Segment ID\nFRC – INRIX facility\
  \ ID as applicable\nMiles – INRIX segment miles\nRoadNumber – INRIX Road Highway\
  \ number\nRoadName – INRIX Road name\nState  - INRIX State\nCounty – INRIX County\n\
  Bearing – INRIXD Bearing\nSEGID2X – INRIX Segment ID (string)\nTTIWKD0708 – INRIX\
  \ Travel Time Index 7-8 am\nTTIWKD0809 – INRIX Travel Time Index 8-9 am\nTTIWKD1617\
  \ – INRIX Travel Time Index 4-5 pm\nTTIWKD1718 – INRIX Travel Time Index 5-6 pm\n\
  PTIWKD0708 – INRIX Planning Time Index 7-8 am\nPTIWKD0809 – INRIX Planning Time\
  \ Index 8-9 am\nPTIWKD1617 – INRIX Planning Time Index 4-5 pm\nPTIWKD1718 – INRIX\
  \ Planning Time Index 5-6 pm\nREFSPDMEAN – Reference or Freeflow speed\nFFTIME –\
  \ Freeflow Time\nMAJTMC – Primary INRIX TMC associated with INRIX XD\nNHS – Roadway\
  \ segment on NHS based on NPMRDS database\n Valid values: \n  1 – On NHS\n  2 –\
  \ Not on NHS\nLOTTRMAX – Roadway segment LOTTR value \nTTTRMAX – Roadway segment\
  \ TTTRMAX value \nPHEDVAL – Roadway segment PHEDVAL value from conflated TMC \n\
  PHEDVALPMI – Roadway segment PHEDVAL value Per Mile of Roadway from conflated TMC\
  \ \nFROMTONODE – Travel Demand Model From To Node Link\nVC7to8am15 – Travel Demand\
  \ Model V/C 7 am to 8 am 2015\nVC8to9am15 – Travel Demand Model V/C 8 am to 9 am\
  \ 2015\nVC4to5pm15 – Travel Demand Model V/C 4 am to 5 pm 2015\nVC5to6pm15 – Travel\
  \ Demand Model V/C 5 am to 6 pm 2015\nVCMaxPH15 – Highest of 2015 am and pm V/Cs\n\
  VC7to8am50 – Travel Demand Model V/C 7 am to 8 am 2050\nVC8to9am50 – Travel Demand\
  \ Model V/C 8 am to 9 am 2050\nVC4to5pm50 – Travel Demand Model V/C 4 am to 5 pm\
  \ 2050\nVC5to6pm50 – Travel Demand Model V/C 5 am to 6 pm 2050\nVCMaxPH50 – Highest\
  \ of 2050 am and pm V/Cs\nPCPH7to8AM – Percent Change in V/C from 2015 to 2050 during\
  \ 7-8am\nPCPH8to9AM – Percent Change in V/C from 2015 to 2050 during 8-9am\nPCPH4to5PM\
  \ – Percent Change in V/C from 2015 to 2050 during 4-5pm\nPCPH5to6PM – Percent Change\
  \ in V/C from 2015 to 2050 during 5-6pm\nPCMaxPH – Highest of Percent Change V/C\n\
  TRANSIT – Travel Demand Model road segments that include surface transit (bus or\
  \ trolley)\n Valid values: \n  0 – No road segments with transit \n  1 – Road segments\
  \ with any transit\n  2 – Road segments with substantial transit (2 or more in urban;\
  \ 3 or more suburban)\nrmshash – PennDOT road segments county, route and segment\
  \ identifiers from PennDOTs RMSSEG database\nnewaadtv2 – Average Annual Daily Traffic\
  \ (AADT)\nnewadttv2 – Average Annual Daily Truck Traffic (AADTT)\nDVRPCCR_RT – Average\
  \ crash rate analyzed separately for the PA and NJ portions of DVRPC region based\
  \ on similar roadway characteristics\nSEG_CR_RT – Actual crash rate by roadway segment\n\
  CR_INDEX - Crash Rate index comparing actual crash rate with average rate (analyzed\
  \ separately for the PA and NJ portions of DVRPC region)\nFATALRATE – Fatal crash\
  \ rate based on fatalities per 100,000,000 million vehicle miles traveled\nCR_INDEX_C\
  \ – Crash Rate\n Valid values: \n  0 – Crash rate less than 4 times the state rate\n\
  \  1 – Crash rate 4 or more times the state rate\nCRASH_CT – Number of crashes by\
  \ roadway segment\nFATAL_CT – Number of fatal crashes by roadway segment\nTOT_INJ_CT\
  \ – Number of injury crashes by roadway segment\nMAJ_INJ_CT – Number of major injury\
  \ crashes by roadway segment\nMOD_INJ_CT – Number of moderate injuries by roadway\
  \ segment\nMIN_INJ_CT – Number of minor injuries by roadway segment\nUNK_INJ_CT\
  \  - Unknown injuries by roadway segment\nCRASHPERMI – Crashes per Mile\nFATMAJINJC\
  \ – Fatal and major injuries by roadway segment \nFATMIPMILE – Fatalities and Major\
  \ Injuries Per Mile\nFATMAPMICR – Fatalities and Major Injuries Per Mile Crash Index\
  \ \n Valid values: \n  0 – Less Than 5 or more fatal and major injuries per roadway\
  \ segment mile\n  1 – 5 or more fatal and major injuries per roadway segment mile\n\
  TTTIMAXVAL – Highest Truck Travel Time Index value for 7-8am, 8-9am, 4-5pm and 5-6pm\n\
  FACIDNEW – Focus Roadway Corridor Facility identifier\nFACIDDIR – Focus Roadway\
  \ Corridor Facility direction, which is used to calculate AADT\nTTICR - Roadway\
  \ segment congestion threshold – TTICRP\n Valid values: \n  0 – TTI value Less Than\
  \ 1.20 \n  1 – TTI value >= 1.20 and <= 1.50 (moderately congested)\n  2 – TTI >\
  \ 1.50 (highly congested)\nTTIWKDMAX - Highest of INRIX Travel Time Index 7-8am,\
  \ 8-9am, 4-5pm, 5-6pm\nPTIWKDMAX - Highest of INRIX Planning Time Index 7-8am, 8-9am,\
  \ 4-5pm, 5-6pm\nPTICR - Roadway segment reliability threshold - PTICRP\n Valid values:\
  \ \n  0 – PTI value Less Than 2.00 \n  1 – PTI value >= 2.00 and =< 3.00 (moderately\
  \ unreliable)\n  2 – PTI > 3.00 and <= 3.50 (highly unreliable)\n  3 – PTI > 3.50\
  \ (very highly unreliable)\nLOTTRCR – Roadway segment reliable threshold \n Valid\
  \ values:   \n  0 – LOTTR < 0 1.50; reliable\n  1 – LOTTR 1.50 to 2.00; moderately\
  \ unreliable\n  2 – LOTTR > 2.00; highly unreliable \nTTTRCR – Roadway segment reliable\
  \ threshold (trucks on interstates only) \n Valid values: \n  0 – TTTR value is\
  \ 0 \n  1 – TTTRMAX > 0 and Less Than 1.50; reliable\n  2 – TTTRMAX 1.50 to 2.49;\
  \ moderately unreliable\n  3 – TTTRMAX >= 2.50; highly unreliable\nPHEDCR – Roadway\
  \ segment that experiences excessive delay above the regional average (24,355 PHED/Mile)\
  \ (based on NPMRDS database, not on conflated INRIX database). \n Valid values:\
  \ \n  0 – Not above regional average\n  1 – At or above regional average\nVC8550PCR\
  \ – Travel Demand Model Segments with >=15% change from 2015 to 2050\n Valid values:\
  \ \n  0 – Segments < 15% Change in V/C \n  1 – Segments >= 15% Change in V/C\nVC8550CR\
  \ – Travel Demand Model Road segments in 2050 with 0.85 or more V/C\n Valid values:\
  \ \n  0 – Segments < 0.85 V/C \n  1 – Segments >= 0.85 V/C\nTTTICR – Truck Travel\
  \ Time Index Roadway segment truck congestion threshold \n Valid values: \n  0 –\
  \ Less Than 2.00\n  1 – 2.00 to 3.00 (moderately congested)\n  2 - > 3.00 (highly\
  \ congested)\nSETRANSTCR – Transit Score Priority \n Valid values: \n  0 – Not Priority\n\
  \  1 – Priority\nCRSSRIID – NJ Crash Identifier SRI \npopdenmnx2 – Road segments\
  \ that intersect CBGs with population more than 2x the regional average \n Valid\
  \ values: \n  0 –No\n  1 – Yes\nempdenmnx2 – Road segments that intersect CBGs with\
  \ employment more than 2x the regional average\n Valid values: \n  0 –No\n  1 –\
  \ Yes\nrailsta1mi – Road segments that intersect 1 mile buffer of rail stations\
  \ \n Valid values: \n  0 –No\n  1 – Yes\ntrnstqtrmi – Road segments that intersect\
  \ 1/4 mile buffer of bus transit routes \n Valid values: \n  0 –No\n  1 – Yes\n\
  raillin1mi – Road segments that intersect 1 mile buffer of passenger rail \n Valid\
  \ values: \n  0 –No\n  1 – Yes\nfrtrail1mi – Road segments that intersect 1 mile\
  \ buffer of freight rail \n Valid values: \n  0 –No\n  1 – Yes\nfrtcntr1mi - Road\
  \ segments that intersect freight centers\n Valid values: \n  0 –No\n  1 – Yes\n\
  trnstscor - Road segments that intersect CBG with very and high composite (pop,\
  \ emp and 0 veh households)\n Valid values: \n  0 –No\n  1 – Yes\nTPTIMAXVAL – Highest\
  \ Truck Planning Time Index value for 7-8am, 8-9am, 4-5pm and 5-6pm.\nTPTICR – Truck\
  \ Planning Time Index Roadway segment truck reliability threshold \n \n Valid values:\
  \ \n  0 – Less Than 2.00\n  1 – 5.50 to 6.50 (moderately unreliable)\n  2 - > 6.50\
  \ (highly unreliable)\nHVTRST1mi – Heavily used transit stations: 3 in Philadelphia\
  \ and 1 in each of the other PA counties; road segments that intersect within 1-mile\
  \ buffer\n Valid values: \n  0 –No\n  1 – Yes\nNUCPLT1MI – Road segments within\
  \ 10 mile buffer of Limerick Nuclear Power Plant\n Valid values: \n  0 –No\n  1\
  \ – Yes\nRDBRGR1MI – Road segments within 1 mile buffer of major road bridges carrying\
  \ > 100,000 AADT\n Valid values: \n  0 –No\n  1 – Yes\nFRBRGR1MI – Road segments\
  \ within 1 mile buffer of major freight bridges\n Valid values: \n  0 –No\n  1 –\
  \ Yes\nRLBRGR1MI – Road segments within 1 mile buffer of major passenger rail bridges\n\
  \ Valid values: \n  0 –No\n  1 – Yes\nMIL1MI – Road segments within 1 mile buffer\
  \ of major military sites\n Valid values: \n  0 –No\n  1 – Yes\nSTDWTF1MI – Road\
  \ segments within 1 mile buffer of major military sites\n Valid values: \n  0 –No\n\
  \  1 – Yes\nlucntr – Road segments that intersect 2050 land use centers\n Valid\
  \ values: \n  0 –No\n  1 – Yes\nIREGAreas – Road segments that intersect Infill,\
  \ Redevelopment and Emergency Growth Areas\n Valid values: \n  0 –No\n  1 – Yes\n\
  ENSCAreas – Road segments where 90% or more of segment score low in the Environmental\
  \ Screening Tool (or not environmental sensitive areas)\n Valid values: \n  0 –No\n\
  \  1 – Yes\nFLD100500 – Road segments that intersect 100-year and 500-year floodplain\n\
  \ Valid values: \n  0 –No\n  1 – Yes\nIPDEJLI – Road segments that intersect IPD\
  \ CBG’s with well above average or above average low income populations\n Valid\
  \ values: \n  0 –No\n  1 – Yes\nIPDEJRM – Road segments that intersect IPD CBG’s\
  \ with well above average or above average racial minority populations\n Valid values:\
  \ \n  0 –No\n  1 – Yes\nTTICRP – Travel Time Index criteria Points\nPTICRP – Planning\
  \ Time Index criteria Points\nPHEDCRP – PHED criteria Points\nVC8550CRP – high anticipated\
  \ V/C criteria Points\nVC8550PCRP – high anticipated growth in V/C criteria Points\n\
  LOTTRCRP – LOTTR criteria Points\nIMRMAXP – increase mobility and reliability maximum\
  \ Points\ntrnstscorP – transit score criteria Points\nrailsta1mP – near passenger\
  \ rail stations (1 mile) criteria Points\ntrnstqtrmP - bus transit quarter mile\
  \ criteria Points\nIMIAMXP – Integrate modes and increase accessibility maximum\
  \ Points\nTRANSITP  - substantial bus transit from travel demand model criteria\
  \ Points\nraillin1mP – near transit passenger rail (1 mile) criteria Points\nfrtcntr1miP\
  \ – near freight centers (1 mile) criteria Points\nfrtrail1miP – near freight rail\
  \ facilities (1 mile) criteria Points\nNHSP – national highway system criteria Points\n\
  MRMAXP – Modernize Infrastructure maximum Points\nCRINDEXCRP – crash rates criteria\
  \ Points\nFATMAPMICP - fatal and major injury criteria Points\nSVRMAXP – safety\
  \ maximum Points\nTTTICRP – Truck travel time index criteria Points\nTPTICRP – Truck\
  \ planning time index criteria Points\nTTTRCRP – PM3 truck reliability criteria\
  \ Points\nGCMAXP – Global Connections maximum Points\npopdenmnxP - population density\
  \ criteria Points\nempdenmnxP  - employment density criteria Points\nHVTRST1milP\
  \ – heavily used transit stations (1 mile) criteria Points\nNUCPLT1MIP – Limerick\
  \ nuclear power plant evacuation zone (3 miles) criteria Points\nRDBRGR1MIP – Major\
  \ roadway bridges (1 mile) criteria Points\nFRBGR1MIP – Major freight rail bridges\
  \ (1 mile) criteria Points\nRLBRGR1MIP - Major passenger rail bridges (1 mile) criteria\
  \ Points\nMIL1MIP – Military locations (1 mile) criteria Points\nSTDWTF1MIP – stadium\
  \ and waterfront attraction locations (1 mile) criteria Points\nSPMAXP – Strengthen\
  \ cybersecurity maximum Points\nlucntrP – land use center points\nIREGAreasP – Infill\
  \ and redevelopment areas, and emerging growth areas criteria Points\nENSCAreasP\
  \ – Environmental Screening Tool criteria Points\nFLD100500P – 100- and 500-year\
  \ floodplains criteria Points\nIPDEJLIP – IPD low income criteria Points\nIPDEJRMP\
  \ – IPD racial minority criteria Points\nLRPMAXP – Long Range Plan maximum Points\n\
  CMPMAXP – Maximum CMP Objective Score points (add all maximums together)\nMAXCRCNT\
  \ – Count of CMP Objectives met\nCMPMAXPMI - Maximum CMP Objective Score points\
  \ (CMPMAXP above) divided by segment length\nPHEDVAPMI2 – Roadway segment PHEDVAL\
  \ (from INRIX TMC) value multiplied by roadway miles (from INRIX XD)\nNEXTSEGID\
  \ – Next directional INRIX Segment ID (SegID)\nPREVSEGID – Previous directional\
  \ INRIX Segment ID (SegID) "
organization: Delaware Valley Regional Planning Commission (DVRPC)
resources:
- description: ''
  format: API
  name: Esri Rest API
  url: https://arcgis.dvrpc.org/portal/rest/services/transportation/cmp2023_objectivenetwork/FeatureServer/0
- description: ''
  format: GeoJSON
  name: GeoJSON
  url: https://arcgis.dvrpc.org/portal/rest/services/transportation/cmp2023_objectivenetwork/FeatureServer/0/query?where=1=1&outsr=4326&outfields=*&f=geojson
- description: ''
  format: HTML
  name: DVRPC GIS Catalog
  url: https://dvrpc-dvrpcgis.opendata.arcgis.com/datasets/34ecf756c08d481ea0e68d20214825e1/explore
- description: ''
  format: XML
  name: Metadata XML
  url: https://arcgis.dvrpc.org/dvrpc/sharing/rest/content/items/34ecf756c08d481ea0e68d20214825e1/info/metadata/metadata.xml?format=default
schema: philadelphia
source: Delaware Valley Regional Planning Commission (DVRPC), Inrix
tags: []
time_period: null
title: 2023 CMP Objective Measures
usage: unrestricted_without_agreement
---
