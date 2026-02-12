---
area_of_interest: Delaware Valley Region
category:
- Planning / Zoning
created: '2026-01-06T20:32:14.773019'
license: null
maintainer: DVRPC GIS
maintainer_email: gis@dvrpc.org
maintainer_link: https://www.dvrpc.org
maintainer_phone: null
modified: null
notes: "This two-phase project defines a method to assess the appropriateness of various\
  \ modes and intensities of transit service throughout the DVRPC region. Phase I\
  \ consisted of a statistical evaluation and refinement of New Jersey Transit’s existing\
  \ transit score method. This included a regression analysis to test the relationships\
  \ between existing variables, additional variables, and transit mode share for the\
  \ region, the State of New Jersey, and the combined area of the two. Based on the\
  \ results of this evaluation, a refined transit score equation was derived for congruent\
  \ use in both New Jersey and Pennsylvania. This DVRPC Transit Score Tool is as follows\
  \ (all densities gross):\nTransit score = [0.41*(Population per acre)] +\n[0.09*(Jobs\
  \ per acre)] +\n[0.74*(Zero car households per acre)]\nThe DVRPC Transit Score Tool\
  \ was then classified into five score category ranges (from\n‘low’ to ‘high’):\n\
  Low: \n< 0.6\nMarginal: \n0.6 – 1.0\nMedium: \n1.01 – 2.5\nMedium-High: \n2.51 –\
  \ 7.5\nHigh: \n> 7.5\nDataset for DVRPC 9-county region updated in 2015 with CTPP\
  \ zonal data\n2010 Population source*: CTPP data product based on 2006 – 2010 5-year\
  \ American Community Survey (ACS) Data\n2010 Employment source**: NETS, 2010, adjusted\
  \ by DVRPC\n2010 Zero Car Household source*: CTPP data product based on 2006 – 2010\
  \ 5-year American Community Survey (ACS) Data\nAcreage for TAZ's is total LAND area.\n\
  **Note: 2010 Population and Zero Car HH data from US Census Bureau's 2010 Census\
  \ for Berks County TAZ's\n**Note: Employment data for the Berks County TAZ's is\
  \ an estimate based on DVRPC projections. Employment data for the remaining TAZ's\
  \ comes from NETS data for 2010, which were then adjusted at the Board's approval.\n\
  Source of TAZ boundaries: DVRPC"
organization: Delaware Valley Regional Planning Commission (DVRPC)
resources:
- description: ''
  format: API
  name: Esri Rest API
  url: https://arcgis.dvrpc.org/portal/rest/services/demographics/transitscore_2010_2040/FeatureServer/0
- description: ''
  format: GeoJSON
  name: GeoJSON
  url: https://arcgis.dvrpc.org/portal/rest/services/demographics/transitscore_2010_2040/FeatureServer/0/query?where=1=1&outsr=4326&outfields=*&f=geojson
- description: ''
  format: HTML
  name: DVRPC GIS Catalog
  url: https://dvrpc-dvrpcgis.opendata.arcgis.com/datasets/a4c99b739a6247a38bfab459a4e58abf/explore
- description: ''
  format: XML
  name: Metadata XML
  url: https://arcgis.dvrpc.org/dvrpc/sharing/rest/content/items/a4c99b739a6247a38bfab459a4e58abf/info/metadata/metadata.xml?format=default
schema: philadelphia
source: Delaware Valley Regional Planning Commission (DVRPC), United States Census
  Bureau
tags: []
time_period: null
title: Transit Score (2010-2040)
usage: unrestricted_without_agreement
---
