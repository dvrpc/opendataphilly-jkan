---
area_of_interest: Greater Philadelphia region
category:
- Transportation
created: '2026-03-16T12:56:21.045450'
license: null
maintainer: DVRPC GIS
maintainer_email: gis@dvrpc.org
maintainer_link: https://catalog.dvrpc.org/dataset/pedestrian-network-coverage-ratio
maintainer_phone: null
modified: null
notes: "Sidewalk coverage percentages along road segments by combining road network\
  \ data from Overture Maps (2025) with pedestrian infrastructure (2020)\n\nThe sw_ratio\
  \ field provides a normalized metric for sidewalk coverage:\n\n    Calculation:\
  \ Average of both side coverage ratios: (side1_length/seg_length + side2_length/seg_length)\
  \ / 2\n\n    Range: 0.0 (no sidewalk) to 1.0 (complete coverage on both sides)\n\
  \n    Capped: Values are capped at 1.0 even if measured sidewalk lengths exceed\
  \ segment length due to measurement overlaps\n\nSee https://github.com/dvrpc/gis-sw-coverage\
  \ for detailed methodology"
organization: Delaware Valley Regional Planning Commission (DVRPC)
resources:
- description: ''
  format: API
  name: Esri Rest API
  url: https://arcgis.dvrpc.org/portal/rest/services/transportation/pedestriannetwork_coverage/FeatureServer/0
- description: ''
  format: GeoJSON
  name: GeoJSON
  url: https://arcgis.dvrpc.org/portal/rest/services/transportation/pedestriannetwork_coverage/FeatureServer/0/query?where=1=1&outsr=4326&outfields=*&f=geojson
- description: ''
  format: HTML
  name: Full Metadata on DVRPC Data Catalog
  url: https://catalog.dvrpc.org/dataset/pedestrian-network-coverage-ratio
schema: philadelphia
source: Overture Maps, Delaware Valley Regional Planning Commission (DVRPC)
tags: []
time_period: null
title: Pedestrian Network Coverage Ratio
usage: unrestricted_without_agreement
---
