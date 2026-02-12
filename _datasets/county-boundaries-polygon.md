---
area_of_interest: Delaware Valley Region
category:
- Planning / Zoning
created: '2026-01-06T20:28:01.481587'
license: null
maintainer: DVRPC GIS
maintainer_email: gis@dvrpc.org
maintainer_link: https://www.dvrpc.org
maintainer_phone: null
modified: null
notes: 'County boundaries (polygon features) for Pennsylvania, New Jersey, Delaware,
  Maryland, New York, Connecticut, and the District of Columbia. Original Sources:
  PA - PennDOT NJ - NJOIT DE - DE Geological Survey MD, NY, CT, DC - ESRI Linework
  has been adjusted using the following methodology. NJ''s boundaries overrode PA,
  since NJ''s were highly accurate. PA overrode MD since PennDOT''s were more accurate
  than ESRI''s, and DE overrode PA & MD, since the "arc" of northernmost DE was a
  bit more accurate than PennDOT''s or our original county boundaries. County boundaries
  in the DVRPC region have been adjusted to align with parcel data (where appropriate).
  NOTE: Use the following definition query if only need one county in DVRPC Region
  "Co_Name" LIKE ''%Bucks%'''
organization: Delaware Valley Regional Planning Commission (DVRPC)
resources:
- description: ''
  format: API
  name: Esri Rest API
  url: https://arcgis.dvrpc.org/portal/rest/services/boundaries/countyboundaries/FeatureServer/0
- description: ''
  format: GeoJSON
  name: GeoJSON
  url: https://arcgis.dvrpc.org/portal/rest/services/boundaries/countyboundaries/FeatureServer/0/query?where=1=1&outsr=4326&outfields=*&f=geojson
- description: ''
  format: HTML
  name: DVRPC GIS Catalog
  url: https://dvrpc-dvrpcgis.opendata.arcgis.com/datasets/78000268e34549e88f5922faf64ab2c0/explore
- description: ''
  format: XML
  name: Metadata XML
  url: https://arcgis.dvrpc.org/dvrpc/sharing/rest/content/items/78000268e34549e88f5922faf64ab2c0/info/metadata/metadata.xml?format=default
schema: philadelphia
source: Delaware Valley Regional Planning Commission (DVRPC)
tags: []
time_period: null
title: County Boundaries (polygon)
usage: unrestricted_without_agreement
---
