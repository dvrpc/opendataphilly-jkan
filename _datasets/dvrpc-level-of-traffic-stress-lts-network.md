---
area_of_interest: Delaware Valley Region
category:
- Transportation
- Planning / Zoning
created: '2026-01-06T20:31:01.285145'
license: null
maintainer: DVRPC GIS
maintainer_email: gis@dvrpc.org
maintainer_link: https://www.dvrpc.org
maintainer_phone: null
modified: null
notes: "Level of Traffic Stress (LTS) is a road classification technique based on\
  \ the comfort of bicyclists in the traffic stream. One commonly used LTS framework\
  \ ranges from LTS 1 to LTS 4, classifying road segments that would be comfortable\
  \ for any bicyclist to segments that only the fearless would brave on a bicycle,\
  \ respectively. Over the past several years, a variety of papers have been written\
  \ about different methods for assigning LTS values to road segments and how these\
  \ LTS values have been used to inform planning and infrastructure decisions through\
  \ connectivity analysis. Since demand modeling for bicycling is absent from many\
  \ regional travel demand models (including DVRPC’s), a measure of the potential\
  \ use of a bicycle facility is difficult to obtain. Instead of focusing on demand,\
  \ bicycle network connectivity is often used as an accessibility metric. Much of\
  \ the connectivity analysis in prior research compared existing conditions to a\
  \ “bike-plan buildout” scenario, or similar, to compare project merits. This project,\
  \ instead, provides an example of a different type of LTS and network connectivity\
  \ application.\nFor detailed information about the data in this layer please go\
  \ to the \nDVRPC Bicycle LTS and Connectivity Analysis Documentation\nExplore and\
  \ view analyze results using the \nBicycle Level of Traffic Stress (LTS) and Connectivity\
  \ Analysis Tool \n- This regional screening tool was developed to help identify\
  \ and rank roads where bicycle facility improvements would have the greatest local\
  \ and regional connectivity benefit to the low-stress bicycle network. LTS is a\
  \ road classification scheme based on the estimated comfort of bicyclists in the\
  \ traffic stream. DVRPC’s LTS assignment is based on the number of lanes, effective\
  \ vehicle speed, and the presence and type of bicycle facility on the road segment.\n\
  \n\nattribute | description | data type | possible values/ ranges\n--- | --- | ---\
  \ | ---\ngid | unique identifier | Long | \nlength | segment length | double | \n\
  totnumlane | Total number of lanes | long | 14-Jan\nspeed_lts | estimated vehicle\
  \ travel speed | long | 0-75\ntypeno | roadway type from DVRPC's regional travel\
  \ demand model | text | \nlinklts | level of traffic stress factor used to calculate\
  \ shortest paths | double | \nslope_perc | percent slope of segment | double | \n\
  slopefac | multiplier used to account for slope when calculating shortest paths\
  \ | double | 0, .37, 1.2, or 3.24\nlts_score | Assigned level of traffic stress\
  \ | text | 1, 2, 3, 4\nbikefacili | type of bicycle facility on segment | text |\
  \ Bike Lane/ Bike Route/ Buffered Bike Lane/ No Accomodation/ Off-road Trail/Path\
  \ / Protected Bike Lane/ Sharrows\nmain_results | indicates if a segment is part\
  \ of the top 50 percent of LTS 3 segments in terms of the number of low stress paths\
  \ it could enable if improved | text | Y = yes or <null>\nmain_results_ipd | indicates\
  \ if a segment is part of the top 50 percent of LTS 3 segments in terms of the number\
  \ of low stress paths it could enable if improved in the IPD weighted shortest path\
  \ anlaysis | text | Y = yes or <null>\nmain_priority | indicates segment ranking\
  \ based on the number of shortest paths connected by this segment in the standard\
  \ shortest path analysis; only includes LTS 3 segments; lower number (such as 10)\
  \ indicates higher priority (top 10 percent) | double | 10, 20, 30, 40 ,50\nmain_priority_ipd\
  \ | indicates segment ranking based on the number of shortest paths connected by\
  \ this segment in the IPD weighted shortest path analysis; only includes LTS 3 segments;\
  \ lower number (such as 10) indicates higher priority (top 10 percent) | double\
  \ | 10, 20, 30, 40 ,50\ntransit_priorities | segment would enable the most low stress\
  \ paths standard shortest path analysis using transit stops as destinations; only\
  \ includes LTS 3 segments | text | <null>/ bus/ rail/ rail, bus/ rail, trolley/\
  \ trolley/ trolley, bus\ntransit_priorities_ipd | segment would enable the most\
  \ low stress paths in the IPD weighted shortest path analysis using transit stops\
  \ as destinations; only includes LTS 3 segments | text | <null>/ bus/ rail/ rail,\
  \ bus/ rail, trolley/ trolley/ trolley, bus\ntrails_priorities | segment would enable\
  \ the most low stress paths in the standard shortest path analysis using trail access\
  \ points as destinations; only includes LTS 3 segments | text | Y = yes or <null>\n\
  trails_priorities_ipd | segment would enable the most low stress paths in the IPD\
  \ weighted shortest path analysis using trail access points as destinations; only\
  \ includes LTS 3 segments | text | Y = yes or <null>\nschools_priorities | segment\
  \ would enable the most low stress paths in the standard shortest path analysis\
  \ using schools as destinations; only includes LTS 3 segments | text | Y = yes or\
  \ <null>\nschools_priorities_ipd | segment would enable the most low stress paths\
  \ in the IPD weighted shortest path analysis using schools as destinations; only\
  \ includes LTS 3 segments | text | Y = yes or <null>\n\n"
organization: Delaware Valley Regional Planning Commission (DVRPC)
resources:
- description: ''
  format: API
  name: Esri Rest API
  url: https://arcgis.dvrpc.org/portal/rest/services/transportation/lts_network/FeatureServer/0
- description: ''
  format: GeoJSON
  name: GeoJSON
  url: https://arcgis.dvrpc.org/portal/rest/services/transportation/lts_network/FeatureServer/0/query?where=1=1&outsr=4326&outfields=*&f=geojson
- description: ''
  format: HTML
  name: DVRPC GIS Catalog
  url: https://dvrpc-dvrpcgis.opendata.arcgis.com/datasets/8b672f419feb489495de96f33c3a329f/explore
- description: ''
  format: XML
  name: Metadata XML
  url: https://arcgis.dvrpc.org/dvrpc/sharing/rest/content/items/8b672f419feb489495de96f33c3a329f/info/metadata/metadata.xml?format=default
schema: philadelphia
source: Delaware Valley Regional Planning Commission (DVRPC)
tags: []
time_period: null
title: DVRPC Level of Traffic Stress (LTS) Network
usage: unrestricted_without_agreement
---
