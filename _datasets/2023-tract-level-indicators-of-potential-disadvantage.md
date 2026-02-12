---
area_of_interest: Delaware Valley Region
category:
- Planning / Zoning
created: '2026-01-06T20:27:50.474780'
license: null
maintainer: DVRPC GIS
maintainer_email: gis@dvrpc.org
maintainer_link: https://www.dvrpc.org
maintainer_phone: null
modified: null
notes: "2023 Tract-level Indicators of Potential Disadvantage for the DVRPC Region\n\
  Title VI of the Civil Rights Act states that \"no person in the United States, shall,\
  \ on the grounds of race, color, or national origin be excluded from participation\
  \ in, be denied the benefits of, or be subjected to discrimination under any program\
  \ or activity receiving federal financial assistance.”\nUnder Title VI of the Civil\
  \ Rights Act, Metropolitan Planning Organizations (MPOs) are directed to create\
  \ a method for ensuring that Title VI compliance issues are investigated and evaluated\
  \ in transportation decision-making. There is additional guidance from the FHWA’s\
  \ Title VI and Additional Nondiscrimination requirements (2017), and FTA’s Title\
  \ VI requirements and guidelines (2012). The Indicators of Potential Disadvantage\
  \ (IPD) analysis is used throughout DVRPC to demonstrate compliance with Title VI\
  \ of the Civil Rights Act.\nThis assessment, called the Indicators of Potential\
  \ Disadvantage Methodology, is utilized in a variety of DVRPC plans and programs.\
  \ DVRPC currently assesses the following population groups, defined by the U.S.\
  \ Census Bureau:\n- \nYouth\n- \nOlder Adults\n- \nFemale\n- \nRacial Minority\n\
  - \nEthnic Minority\n- \nForeign-Born\n- \nDisabled\n- \nLimited English Proficiency\n\
  - \nLow-Income\nCensus tables used to gather data from the 2019-2023 American Community\
  \ Survey 5-Year Estimates\nUsing U.S. Census American Community Survey data, the\
  \ population groups listed above are identified and located at the census tract\
  \ level. Data is gathered at the regional level, combining populations from each\
  \ of the nine counties, for either individuals or households, depending on the indicator.\
  \ From there, the total number of persons in each demographic group is divided by\
  \ the appropriate universe (either population or households) for the nine-county\
  \ region, providing a regional average for that population group. Any census tract\
  \ that meets or exceeds the regional average level, or threshold, is considered\
  \ an EJ-sensitive tract for that group.\nCensus tables used to gather data from\
  \ the 2019-2023 American Community Survey 5-Year Estimates.\nFor more information\
  \ and for methodology, visit DVRPC's website:http://www.dvrpc.org/GetInvolved/TitleVI/\n\
  For technical documentation visit DVRPC's GitHub IPD repo: https://github.com/dvrpc/ipd\n\
  Source of tract boundaries: 2020 US Census Bureau, \nTIGER/Line Shapefiles\nNote:\
  \ Tracts with null values should be symbolized as \"Insufficient or No Data\".\n\
  Data Dictionary \nfor Attributes:\n(Source = DVRPC indicates a calculated field)\n\
  \n\nField | Alias | Description | Source\n--- | --- | --- | ---\nyear | IPD analysis\
  \ year |  | DVRPC\ngeoid20 | 11-digit tract GEOID | Census tract identifier | ACS\
  \ 5-year\nstatefp | 2-digit state GEOID | FIPS Code for State | ACS 5-year\ncountyfp\
  \ | 3-digit county GEOID | FIPS Code for County | ACS 5-year\ntractce | Tract number\
  \ | Tract Number | ACS 5-year\nname | Tract number | Census tract identifier with\
  \ decimal places | ACS 5-year\nnamelsad | Tract name | Census tract name with decimal\
  \ places | ACS 5-year\nd_class | Disabled percentile class | Classification of tract's\
  \ disabled percentage as: well below average, below average, average, above average,\
  \ or well above average | calculated\nd_est | Disabled count estimate | Estimated\
  \ count of disabled population | ACS 5-year\nd_est_moe | Disabled count margin of\
  \ error | Margin of error for estimated count of disabled population | ACS 5-year\n\
  d_pct | Disabled percent estimate | Estimated percentage of disabled population\
  \ | ACS 5-year\nd_pct_moe | Disabled percent margin of error | Margin of error for\
  \ percentage of disabled population | ACS 5-year\nd_pctile | Disabled percentile\
  \ | Tract's regional percentile for percentage disabled | calculated\nd_score |\
  \ Disabled percentile score | Corresponding numeric score for tract's disabled classification:\
  \ 0, 1, 2, 3, 4 | calculated\nem_class | Ethnic minority percentile class | Classification\
  \ of tract's Hispanic/Latino percentage as: well below average, below average, average,\
  \ above average, or well above average | calculated\nem_est | Ethnic minority count\
  \ estimate | Estimated count of Hispanic/Latino population | ACS 5-year\nem_est_moe\
  \ | Ethnic minority count margin of error | Margin of error for estimated count\
  \ of Hispanic/Latino population | ACS 5-year\nem_pct | Ethnic minority percent estimate\
  \ | Estimated percentage of Hispanic/Latino population | calculated\nem_pct_moe\
  \ | Ethnic minority percent margin of error | Margin of error for percentage of\
  \ Hispanic/Latino population | calculated\nem_pctile | Ethnic minority percentile\
  \ | Tract's regional percentile for percentage Hispanic/Latino | calculated\nem_score\
  \ | Ethnic minority percentile score | Corresponding numeric score for tract's Hispanic/Latino\
  \ classification: 0, 1, 2, 3, 4 | calculated\nf_class | Female percentile class\
  \ | Classification of tract's female percentage as: well below average, below average,\
  \ average, above average, or well above average | calculated\nf_est | Female count\
  \ estimate | Estimated count of female population | ACS 5-year\nf_est_moe | Female\
  \ count margin of error | Margin of error for estimated count of female population\
  \ | ACS 5-year\nf_pct | Female percent estimate | Estimated percentage of female\
  \ population | ACS 5-year\nf_pct_moe | Female percent margin of error | Margin of\
  \ error for percentage of female population | ACS 5-year\nf_pctile | Female percentile\
  \ | Tract's regional percentile for percentage female | calculated\nf_score | Female\
  \ percentile score | Corresponding numeric score for tract's female classification:\
  \ 0, 1, 2, 3, 4 | calculated\nfb_class | Foreign-born percentile class | Classification\
  \ of tract's foreign born percentage as: well below average, below average, average,\
  \ above average, or well above average | calculated\nfb_est | Foreign-born count\
  \ estimate | Estimated count of foreign born population | ACS 5-year\nfb_est_moe\
  \ | Foreign-born count margin of error | Margin of error for estimated count of\
  \ foreign born population | ACS 5-year\nfb_pct | Foreign-born percent estimate |\
  \ Estimated percentage of foreign born population | calculated\nfb_pct_moe | Foreign-born\
  \ percent margin of error | Margin of error for percentage of foreign born population\
  \ | calculated\nfb_pctile | Foreign-born percentile | Tract's regional percentile\
  \ for percentage foreign born | calculated\nfb_score | Foreign-born percentile score\
  \ | Corresponding numeric score for tract's foreign born classification: 0, 1, 2,\
  \ 3, 4 | calculated\nle_class | Limited English proficiency percentile class | Classification\
  \ of tract's limited english proficiency percentage as: well below average, below\
  \ average, average, above average, or well above average | calculated\nle_est |\
  \ Limited English proficiency count estimate | Estimated count of limited english\
  \ proficiency population | ACS 5-year\nle_est_moe | Limited English proficiency\
  \ count margin of error | Margin of error for estimated count of limited english\
  \ proficiency population | ACS 5-year\nle_pct | Limited English proficiency percent\
  \ estimate | Estimated percentage of limited english proficiency population | ACS\
  \ 5-year\nle_pct_moe | Limited English proficiency percent margin of error | Margin\
  \ of error for percentage of limited english proficiency population | ACS 5-year\n\
  le_pctile | Limited English proficiency percentile | Tract's regional percentile\
  \ for percentage limited english proficiency | calculated\nle_score | Limited English\
  \ proficiency percentile score | Corresponding numeric score for tract's limited\
  \ english proficiency classification: 0, 1, 2, 3, 4 | calculated\nli_class | Low-income\
  \ percentile class | Classification of tract's low income percentage as: well below\
  \ average, below average, average, above average, or well above average | calculated\n\
  li_est | Low-income count estimate | Estimated count of low income (below 200% of\
  \ poverty level) population | ACS 5-year\nli_est_moe | Low-income count margin of\
  \ error | Margin of error for estimated count of low income population | ACS 5-year\n\
  li_pct | Low-income percent estimate | Estimated percentage of low income (below\
  \ 200% of poverty level) population | calculated\nli_pct_moe | Low-income percent\
  \ margin of error | Margin of error for percentage of low income population | calculated\n\
  li_pctile | Low-income percentile | Tract's regional percentile for percentage low\
  \ income | calculated\nli_score | Low-income percentile score | Corresponding numeric\
  \ score for tract's low income classification: 0, 1, 2, 3, 4 | calculated\noa_class\
  \ | Older adult percentile class | Classification of tract's older adult percentage\
  \ as: well below average, below average, average, above average, or well above average\
  \ | calculated\noa_est | Older adult count estimate | Estimated count of older adult\
  \ population (65 years or older) | ACS 5-year\noa_est_moe | Older adult count margin\
  \ of error | Margin of error for estimated count of older adult population | ACS\
  \ 5-year\noa_pct | Older adult percent estimate | Estimated percentage of older\
  \ adult population (65 years or older) | ACS 5-year\noa_pct_moe | Older adult percent\
  \ margin of error | Margin of error for percentage of older adult population | ACS\
  \ 5-year\noa_pctile | Older adult percentile | Tract's regional percentile for percentage\
  \ older adult | calculated\noa_score | Older adult percentile score | Corresponding\
  \ numeric score for tract's older adult classification: 0, 1, 2, 3, 4 | calculated\n\
  rm_class | Racial minority percentile class | Classification of tract's non-white\
  \ percentage as: well below average, below average, average, above average, or well\
  \ above average | calculated\nrm_est | Racial minority count estimate | Estimated\
  \ count of non-white population | ACS 5-year\nrm_est_moe | Racial minority count\
  \ margin of error | Margin of error for estimated count of non-white population\
  \ | ACS 5-year\nrm_pct | Racial minority percent estimate | Estimated percentage\
  \ of non-white population | calculated\nrm_pct_moe | Racial minority percent margin\
  \ of error | Margin of error for percentage of non-white population | calculated\n\
  rm_pctile | Racial minority percentile | Tract's regional percentile for percentage\
  \ non-white | calculated\nrm_score | Racial minority percentile score | Corresponding\
  \ numeric score for tract's non-white classification: 0, 1, 2, 3, 4 | calculated\n\
  tot_pp | Total population estimate | Estimated total population of tract (universe\
  \ [or denominator] for youth, older adult, female, racial minoriry, ethnic minority,\
  \ & foreign born) | ACS 5-year\ntot_pp_moe | Total population margin of error |\
  \ Margin of error for estimated total population of tract | ACS 5-year\ny_class\
  \ | Youth percentile class | Classification of tract's youth percentage as: well\
  \ below average, below average, average, above average, or well above average |\
  \ calculated\ny_est | Youth count estimate | Estimated count of youth population\
  \ (under 18 years) | ACS 5-year\ny_est_moe | Youth count margin of error | Margin\
  \ of error for estimated count of youth population | ACS 5-year\ny_pct | Youth population\
  \ percentage estimate | Estimated percentage of youth population (under 18 years)\
  \ | calculated\ny_pct_moe | Youth population percentage margin of error | Margin\
  \ of error for percentage of youth population | calculated\ny_pctile | Youth population\
  \ percentile | Tract's regional percentile for percentage youth | calculated\ny_score\
  \ | Youth percentile score | Corresponding numeric score for tract's youth classification:\
  \ 0, 1, 2, 3, 4 | calculated\nipd_score | Indicator of potential disadvantage score\
  \ | Overall score adding the classification scores across all nine variables | calculated\n\
  t6_class | Title VI population class | Classification of tract's Title IV populations\
  \ as: well below average, below average, average, above average, or well above average\
  \ | calculated\nt6_score | Title VI population score | Corresponding numeric score\
  \ for tract's Title IV population classification: 0, 1, 2, 3, 4 | calculated\n |\
  \  |  | \n |  |  | \n |  |  | \n |  |  | \nmun1 | First municipality name | Municipality\
  \ the census tract falls within | calculated from crosswalk\nmun2 | Second municipality\
  \ name | Second municipality the census tract falls within | calculated from crosswalk\n\
  mun3 | Third municipality name | Third municipality the census tract falls within\
  \ | calculated from crosswalk\nmcdgeo1 | First municipality unique identifier |\
  \ Municipality the census tract falls within | calculated from crosswalk\nmcdgeo2\
  \ | Second municipality unique identifier | Second municipality the census tract\
  \ falls within | calculated from crosswalk\nmcdgeo3 | Third municipality unique\
  \ identifier | Third municipality the census tract falls within | calculated from\
  \ crosswalk\nco_name | County Name | County name | ACS 5-year\nstate | State name\
  \ | State name | ACS 5-year\n\n"
organization: Delaware Valley Regional Planning Commission (DVRPC)
resources:
- description: ''
  format: API
  name: Esri Rest API
  url: https://arcgis.dvrpc.org/portal/rest/services/demographics/ipd_2023/FeatureServer/0
- description: ''
  format: GeoJSON
  name: GeoJSON
  url: https://arcgis.dvrpc.org/portal/rest/services/demographics/ipd_2023/FeatureServer/0/query?where=1=1&outsr=4326&outfields=*&f=geojson
- description: ''
  format: HTML
  name: DVRPC GIS Catalog
  url: https://dvrpc-dvrpcgis.opendata.arcgis.com/datasets/f876c7e5b81b4249984cadbfaef413a7/explore
- description: ''
  format: XML
  name: Metadata XML
  url: https://arcgis.dvrpc.org/dvrpc/sharing/rest/content/items/f876c7e5b81b4249984cadbfaef413a7/info/metadata/metadata.xml?format=default
schema: philadelphia
source: Delaware Valley Regional Planning Commission (DVRPC), United States Census
  Bureau
tags: []
time_period: null
title: 2023 Tract-level Indicators of Potential Disadvantage
usage: unrestricted_without_agreement
---
