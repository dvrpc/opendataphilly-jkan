---
area_of_interest: Delaware Valley Region
category:
- Planning / Zoning
created: '2026-01-06T20:30:16.320063'
license: null
maintainer: DVRPC GIS
maintainer_email: gis@dvrpc.org
maintainer_link: https://www.dvrpc.org
maintainer_phone: null
modified: null
notes: "This dataset contains impervious landbase features updated using digital orthoimagery\
  \ acquired in 2015 by the Delaware Valley Regional Regional Planning Commission\
  \ (DVRPC) and its partners. This is an update of existing features originally captured\
  \ in 2013 using 2010 orthoimagery. Additionally, estimated building heights were\
  \ derived from high resolution normalized digital surface elevation data models\
  \ generated from NIR LiDAR data using the highest hit method. Digital surface elevation\
  \ models were \nderived from LiDAR data collected by Quantum Spatial and other vendors\
  \ and compiled for delivery to USGS and its partners. The horizontal datum for this\
  \ dataset is North American Datum, 1983, Geoid GRS 1980, and the data is projected\
  \ in Lambert Conformal Conic StatePlane Pennsylvania South (FIPS 3702). Units are\
  \ US Foot. The minimum size for building features is 200 square feet.\nPlease note\
  \ that since this data is an update to data originally created using 2010 aerial\
  \ imagery, many of the features may not appear to be positionally accurate when\
  \ used with newer imagery.\nHeights provided for 'Building' class impervious surface\
  \ features are estimates of 90th and 50th percentile statistical distribution and\
  \ should be considered approximate.\nProcess Steps for Calculating Building Height\
  \ Statistics:\nNormalized digital surface models (nDSM) and slope rasters were generated\
  \ from 0.5-meter LiDAR data.\nGeodesic area was calculated (in square feet) for\
  \ all features classified as ‘Building’.\nA negative 1 meter buffer was applied\
  \ to all building features with an area greater than 200 square meters - applied\
  \ in an effort to ensure nDSM input values were those corresponding to the building\
  \ roof and not the adjacent ground.\nZonal statistics (Spatial Analyst extension)\
  \ were calculated on the buffered features for each nDSM raster (first multiplying\
  \ each raster by 10 to maintain precision and then converting from floating point\
  \ to integer raster) and slope raster (generated from each integerized nDSM raster).\
  \ Zonal percentile statistics were also calculated on buffered features for each\
  \ raster to obtain the 90th percentile building heights (HEIGHT_ESTIMATE field).\n\
  All output statistics fields were joined to the original input feature class (with\
  \ unit conversions applied, where necessary).\nA complete dataset, which includes\
  \ the following fields that are populated with various statistical outputs generated\
  \ during the building height estimation process, is available upon request:\nHEIGHT_PCT90\
  \ – 90th percentile value of all cells in the nDSM raster located within the building\
  \ footprint.\nHEIGHT_PCT50 – median value of all cells in the nDSM raster located\
  \ within the building footprint.\nHEIGHT_COUNT – total number of cells with tabulated\
  \ values in the nDSM raster located within the building footprint.\nSLOPE_MEAN –\
  \ average of all cells in the slope raster located within the building footprint.\n\
  SLOPE_STD – standard deviation of all cells in the slope raster located within the\
  \ building footprint.\nSLOPE_COUNT - total number of cells with tabulated values\
  \ in the slope raster located within the building footprint."
organization: Delaware Valley Regional Planning Commission (DVRPC)
resources:
- description: ''
  format: API
  name: Esri Rest API
  url: https://arcgis.dvrpc.org/portal/rest/services/structures/impervious_2015_montgomery/FeatureServer/0
- description: ''
  format: GeoJSON
  name: GeoJSON
  url: https://arcgis.dvrpc.org/portal/rest/services/structures/impervious_2015_montgomery/FeatureServer/0/query?where=1=1&outsr=4326&outfields=*&f=geojson
- description: ''
  format: HTML
  name: DVRPC GIS Catalog
  url: https://dvrpc-dvrpcgis.opendata.arcgis.com/datasets/9bb8870e5cb14805ab64a5ed2cc55d6d/explore
- description: ''
  format: XML
  name: Metadata XML
  url: https://arcgis.dvrpc.org/dvrpc/sharing/rest/content/items/9bb8870e5cb14805ab64a5ed2cc55d6d/info/metadata/metadata.xml?format=default
schema: philadelphia
source: Delaware Valley Regional Planning Commission (DVRPC)
tags: []
time_period: null
title: 2015 Impervious Surface - Montgomery County, PA
usage: unrestricted_without_agreement
---
