---
area_of_interest: Delaware Valley Region
category:
- Planning / Zoning
created: '2026-01-06T20:30:18.935344'
license: null
maintainer: DVRPC GIS
maintainer_email: gis@dvrpc.org
maintainer_link: https://www.dvrpc.org
maintainer_phone: null
modified: null
notes: "Current (2021) and projected numbers of Plug-In Electrical Vehicles (PEVs)\
  \ at the municipal level for the Delaware Valley region. The municipal PEV counts\
  \ were aggregated from the census block group counts, assigning the counts from\
  \ each block group to the municipality housing that block group\n’\ns centroid.\
  \ \nThe projected PEV distribution is based on a scenario in which 5 percent of\
  \ passenger vehicles in the Greater Philadelphia region (or about 200,000 vehicles)\
  \ are PEVs. \nDatasets Used in Analysis\n2021 vehicle registration data provided\
  \ by the Pennsylvania Department of Transportation.\n2021 vehicle registration data\
  \ from the New Jersey Motor Vehicle Commission provided by the New Jersey Department\
  \ of Environmental Protection.\n2015-2019 American Community Survey 5-year Estimates.\n\
  LEHD Origin-Destination Employment Statistics (LODES), version 7. \nBlock group-to-block\
  \ group commuting distances from DVRPC's Travel Improvement Model 2.1, accessed\
  \ December 2017.\nBlock group-to-block group commuting distances calculated from\
  \ Esri’s ArcGIS Network Analyst, used in 2017.\n\n\nField | Alias | Description\n\
  --- | --- | ---\nGEOID10 | GEOID10 | Municipal identifier\nMUN_NAME | Municipality\
  \ | Name of municipality\nCO_NAME | County | Name of county\nSTATE | State | Name\
  \ of state\nPOP | Population | Number of people\nHOUSUNIT | Housing Units | Number\
  \ of housing units\nJOBS | Jobs | Number of jobs\nPASS_VEH | Number of Passenger\
  \ Vehicles | Number of passenger vehicles as of 2021\nCurPEV | Current Number of\
  \ PEVs | Number of PEVs as of 2021\nFutPEV | Projected Number of PEVs | Number of\
  \ projected PEVs at 5% regional penetration\n\n\nIf you have any questions regarding\
  \ this analysis or datasets used in the analysis, please contact: Sean Greene, Manager,\
  \ Air Quality Programs | sgreene@dvrpc.org | (215) 238-2860"
organization: Delaware Valley Regional Planning Commission (DVRPC)
resources:
- description: ''
  format: API
  name: Esri Rest API
  url: https://arcgis.dvrpc.org/portal/rest/services/planning/pev_municipal/FeatureServer/0
- description: ''
  format: GeoJSON
  name: GeoJSON
  url: https://arcgis.dvrpc.org/portal/rest/services/planning/pev_municipal/FeatureServer/0/query?where=1=1&outsr=4326&outfields=*&f=geojson
- description: ''
  format: HTML
  name: DVRPC GIS Catalog
  url: https://dvrpc-dvrpcgis.opendata.arcgis.com/datasets/c29691338b2a47a5bbfc7742fc1b825b/explore
- description: ''
  format: XML
  name: Metadata XML
  url: https://arcgis.dvrpc.org/dvrpc/sharing/rest/content/items/c29691338b2a47a5bbfc7742fc1b825b/info/metadata/metadata.xml?format=default
schema: philadelphia
source: Delaware Valley Regional Planning Commission (DVRPC), Pennsylvania Department
  of Transportation (PennDOT), United States Census Bureau, New Jersey Department
  of Transportation (NJDOT)
tags: []
time_period: null
title: Plug-In Electrical Vehicle (PEV) Municipal level data
usage: unrestricted_without_agreement
---
