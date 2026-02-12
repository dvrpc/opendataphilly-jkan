---
area_of_interest: Delaware Valley Region
category:
- Planning / Zoning
created: '2026-01-06T20:29:14.942937'
license: null
maintainer: DVRPC GIS
maintainer_email: gis@dvrpc.org
maintainer_link: https://www.dvrpc.org
maintainer_phone: null
modified: null
notes: 'NJDOT has revised the New Jersey urban area based upon the 2020 U.S. Census
  urban area boundaries. The U.S. Census defines an Urbanized Area as any area with
  a population >= 5,000. Under the 2020 Urban Area definition, Urban Clusters are
  no longer a classification. FHWA, however, has slightly different criteria for what
  defines an urban area. Under FHWA, an Urban Area is >= 5,000, with Small Urban Areas
  5,000-49,999 and Urbanized Areas >= 50,000. NJDOT followed the FHWA urban area definitions
  for this urban area update. To perform this update, NJDOT used the 2020 US Census
  urban areas greater than 5,000 in population. Since census urban area boundaries
  are based upon census block boundaries, which can be irregular, NJDOT extended outward
  the urban area ("smoothed") to the nearest road, stream, political boundary, or
  manmade feature. When a roadway is used as the adjusted boundary, the following
  buffers will be applied to include the right of way of the roadway: 50’ from undivided
  roadway centerlines (single centerline) and 80’ from divided roadway centerlines
  (dual centerline). Where there was no obvious boundary to smooth to, the census
  boundary was retained. NJDOT also expanded the urban area to include any densely
  developed areas not included in the 2020 census urban areas. The urban area update
  underwent a thorough public review and comment period. Representatives from NJDOT
  and the 3 metropolitan planning organizations (NJTPA, SJTPO, and DVRPC) met during
  various phases of the project to review the updated urban area. All comments were
  logged into an Urban Area Comment Tracking Form, and an official NJDOT response
  was provided for each comment. Further revisions were made to the urban area based
  upon comments from FHWA. These revisions were limited in scope and consisted of
  the following: 1) Smoothed the urban boundary outward at water boundaries: 1000’
  from corporate boundary / shoreline for coastal areas and 500’ from corporate boundary
  / shoreline for bay areas. 2) Utilize Census State Boundary for the state boundary
  except for coastal boundaries.'
organization: Delaware Valley Regional Planning Commission (DVRPC)
resources:
- description: ''
  format: API
  name: Esri Rest API
  url: https://arcgis.dvrpc.org/portal/rest/services/boundaries/urbanareas_njdot_adjusted_2020/FeatureServer/0
- description: ''
  format: GeoJSON
  name: GeoJSON
  url: https://arcgis.dvrpc.org/portal/rest/services/boundaries/urbanareas_njdot_adjusted_2020/FeatureServer/0/query?where=1=1&outsr=4326&outfields=*&f=geojson
- description: ''
  format: HTML
  name: DVRPC GIS Catalog
  url: https://dvrpc-dvrpcgis.opendata.arcgis.com/datasets/0091308c97124b1d8685fa49d4350528/explore
- description: ''
  format: XML
  name: Metadata XML
  url: https://arcgis.dvrpc.org/dvrpc/sharing/rest/content/items/0091308c97124b1d8685fa49d4350528/info/metadata/metadata.xml?format=default
schema: philadelphia
source: New Jersey Department of Transportation (NJDOT)
tags: []
time_period: null
title: NJDOT Adjusted 2020 Urban Areas
usage: unrestricted_without_agreement
---
