---
area_of_interest: Delaware Valley Region
category:
- Transportation
- Planning / Zoning
created: '2026-01-06T20:32:30.301553'
license: null
maintainer: DVRPC GIS
maintainer_email: gis@dvrpc.org
maintainer_link: https://www.dvrpc.org
maintainer_phone: null
modified: null
notes: "Sidewalk coverage percentages along road segments by combining road network\
  \ data from Overture Maps (2025) with pedestrian infrastructure (2020)\nThe sw_ratio\
  \ field provides a normalized metric for sidewalk coverage:\n    Calculation: Average\
  \ of both side coverage ratios: (side1_length/seg_length + side2_length/seg_length)\
  \ / 2\n    Range: 0.0 (no sidewalk) to 1.0 (complete coverage on both sides)\n \
  \   Capped: Values are capped at 1.0 even if measured sidewalk lengths exceed segment\
  \ length due to measurement overlaps\nSee https://github.com/dvrpc/gis-sw-coverage\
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
  name: DVRPC GIS Catalog
  url: https://dvrpc-dvrpcgis.opendata.arcgis.com/datasets/bc4cbbe4f99046629a94c9e98cca1188/explore
- description: ''
  format: XML
  name: Metadata XML
  url: https://arcgis.dvrpc.org/dvrpc/sharing/rest/content/items/bc4cbbe4f99046629a94c9e98cca1188/info/metadata/metadata.xml?format=default
schema: philadelphia
source: Overture Maps, Delaware Valley Regional Planning Commission (DVRPC)
tags: []
time_period: null
title: Pedestrian Network Coverage Ratio
usage: unrestricted_without_agreement
---
