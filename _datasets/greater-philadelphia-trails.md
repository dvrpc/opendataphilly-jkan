---
area_of_interest: Delaware Valley Region
category:
- Transportation
- Planning / Zoning
created: '2026-01-06T20:28:29.432174'
license: null
maintainer: DVRPC GIS
maintainer_email: gis@dvrpc.org
maintainer_link: https://www.dvrpc.org
maintainer_phone: null
modified: null
notes: "This shapefile is intended as a master shapefile of non-Circuit trails in\
  \ DVRPC's four New Jersey counties. It was compiled by DVRPC using several sources\
  \ including county open data portals, PDF park and trail maps available online,\
  \ and Google Maps' trails layer. Trails were corrected and verified manually using\
  \ leaf-off Nearmap and Google imagery as well as PDF maps and Strava.com where aerial\
  \ imagery was not sufficient. \ntrail_name\n: The trail name field was inherited\
  \ from individual source shapefiles and edited when necessary. Where possible, trail_name\
  \ represents the official name of the trail. In the case that official names were\
  \ not available, descriptive, colloquial names were added.\ncounty\n: This field\
  \ refers to the county the trail exists in.\nowner\n: This field refers to the agency/organization\
  \ responsible for the trail.\nsurface_type\n: The surface_type field includes the\
  \ primary surface material based on the following categories:\n- \nCrushed Stone/Gravel,\
  \ Dirt, Grass, Paved (includes asphalt, concrete, and other hard surfaces), Stone\
  \ Dust, and Varies (in the case where a trail is composed of more than one surface\
  \ material)\nmulti_use\n: This field indicates whether a trail is suitable for more\
  \ than one use, e.g. walking, hiking, biking, horseback riding, etc. Where possible,\
  \ the width of trails was measured to determine compliance with AASHTO standards.\
  \ \nverif_status\n: This field indicates whether the trail segment is fully verified.\
  \ For records that were able to be verified, this field contains the value 'Verified'.\
  \ For records that were not able to be verified, this field is left blank.\nverif_by\n\
  : This refers to the individual who edited and/or verified the trail segment.\n\
  verif_date\n: Date of verification\ncomments_dvrpc\n: This field contains notes\
  \ from the DVRPC planner/analyst about any issues or observations regarding the\
  \ trail segment and its verification."
organization: Delaware Valley Regional Planning Commission (DVRPC)
resources:
- description: ''
  format: API
  name: Esri Rest API
  url: https://arcgis.dvrpc.org/portal/rest/services/transportation/all_trails/FeatureServer/0
- description: ''
  format: GeoJSON
  name: GeoJSON
  url: https://arcgis.dvrpc.org/portal/rest/services/transportation/all_trails/FeatureServer/0/query?where=1=1&outsr=4326&outfields=*&f=geojson
- description: ''
  format: HTML
  name: DVRPC GIS Catalog
  url: https://dvrpc-dvrpcgis.opendata.arcgis.com/datasets/394616ce3be14361bec4aeb3332a0771/explore
- description: ''
  format: XML
  name: Metadata XML
  url: https://arcgis.dvrpc.org/dvrpc/sharing/rest/content/items/394616ce3be14361bec4aeb3332a0771/info/metadata/metadata.xml?format=default
schema: philadelphia
source: Delaware Valley Regional Planning Commission (DVRPC), Google, Strava, Mercer
  County
tags: []
time_period: null
title: Greater Philadelphia Trails
usage: unrestricted_without_agreement
---
