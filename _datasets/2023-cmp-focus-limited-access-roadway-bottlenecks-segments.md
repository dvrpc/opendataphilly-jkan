---
area_of_interest: Delaware Valley Region
category:
- Transportation
- Planning / Zoning
created: '2026-01-06T20:31:43.380396'
license: null
maintainer: DVRPC GIS
maintainer_email: gis@dvrpc.org
maintainer_link: https://www.dvrpc.org
maintainer_phone: null
modified: null
notes: "Focus Limited Access Roadway Bottlenecks contain a road segment on a limited\
  \ access roadway or approach to a limited access roadway with a high peak hour TTI\
  \ greater than 1.50 or PTI segment greater than 3.00, and high peak hour vehicle\
  \ and volume delays. Any trailing adjacent segment with a TTI of 1.40 or more is\
  \ also included as part of the bottleneck. For each bottleneck, peak travel time\
  \ vehicle and volume delays are summarized for the immediate bottleneck segment\
  \ and remaining upstream segments with a TTI of 1.40 or more, or until another bottleneck\
  \ is encountered.\nThere are 145 Focus Limited Access Roadway Bottlenecks identified:\
  \ 102 in the Pennsylvania subregion and 43 in the New Jersey subregion. These bottlenecks\
  \ are symbolized by rank in delay from high to low in quartiles separately for the\
  \ Pennsylvania and New Jersey subregions, with brown locations being the most delayed\
  \ and yellow the least. Rank is based on travel time vehicle and volume delays.\n\
  CMP Focus Limited Access Roadway Bottleneck Database Fields\nMAPID – Unique map\
  \ bottleneck identifier by state\nMAPID2 – Unique map  bottleneck identifier by\
  \ DVRPC region; NJ bottlenecks start at identifier 200\nNAME – Names of the intersecting\
  \ expressways and ramps \nMUNICIPAL – Municipal where intersection exists; for Philadelphia\
  \ it is the planning district\nCOUNTY – County where the intersection exists\nAMPKVEDEL\
  \ – AM Peak Vehicle Delay\nPMPKVEDEL – PM Peak Vehicle Delay\nHIPKVEDEL  –  Highest\
  \ AM or PM Peak Vehicle Delay\nTDPKVEDEL  – AM or PM Time of Day of Highest Vehicle\
  \ Delay\nPKVEDELRK  – Peak Vehicle Delay Rank with lowest rank number the most delay\n\
  PKVODELRK  – Peak Volume Delay Rank with lowest rank number the most delay\nAMPKVODEL\
  \  – AM Peak Volume Delay in HH:MM:SS\nPMPKVODEL  – PM Peak Volume Delay in HH:MM:SS\n\
  HIPKVODEL  – Highest of AM or PM Peak Volume Delay in HH:MM:SS\nHIPKVOLDEV – Highest\
  \ of AM or PM Peak Volume Delay in number format\nTDPKVODEL  – AM or PM Time of\
  \ Day of Highest Volume Delay\nKEYIDX  – Unique identifier link to non-spatial data\n\
  KEYID  – Unique identifier link to non-spatial data (number format)\nSTATE – AM\
  \ or PM Time of Day of Highest Volume Delay\nCOMMENT – Description of the potential\
  \ cause of the bottleneck as applicable\nLOTTRMAXMI – Miles of travel time unreliable\
  \ for the measure (1.50 or more)\nTTTRMAXMI  – Miles of truck travel time unreliability\
  \ for the measure (2.00 or more)  \nPHEDVAPMI  – Total Peak Hours of Excessive Delay\
  \ weighted by road miles  \nMAXVCMI  – Miles of Travel Demand Model forecasted congestion\
  \ V/C greater than or equal to 0.85 in 2050  \nCRINDEXMI  – Miles of high crash\
  \ rate for the measure\nCRINDEXMI  – Miles of high crash severity for the measure\n\
  IMRMAXPMI – CMP Objective Measure score to increase mobility and reliability and\
  \ meet PM3 targets weighted by road miles, where the maximum score is 4.0\nIMRMAXPR\
  \ – CMP Objective Measure rank of IMRMAXPMI where lower values represent higher\
  \ scores \nIMIAMAXPMI – CMP Objective Measure score to integrate modes and provide\
  \ transit where it is most needed weighted by road miles, where the maximum score\
  \ is 2.0\nIMIAMAXPR – CMP Objective Measure rank of IMIAMAXPMI where lower values\
  \ represent higher scores\nMRMAXPMI – CMP Objective Measure score to modernize and\
  \ maintain the existing transportation network, where the maximum score is 1.5\n\
  MRMAXPR – CMP Objective Measure rank of MRMAXPMI where lower values represent higher\
  \ scores\nSVRMAXPMI – CMP Objective Measure score to achieve Vision Zero, where\
  \ the maximum score is 2.0\nSVRMAXPR – CMP Objective Measure rank of SVRMAXPMI where\
  \ lower values represent higher scores\nGCMAXPMI – CMP Objective Measure score to\
  \ maintain the movement of goods by truck and meet PM3 targets, where the maximum\
  \ score is 1.5\nGCMAXPR – CMP Objective Measure rank of GCMAXPMI where lower values\
  \ represent higher scores\nSPMAXPMI – CMP Objective Measure score to maintain and\
  \ enhance transportation security and prepare for major events, where the maximum\
  \ score is 1.0\nSPMAXPR – CMP Objective Measure rank of SPMAXPMI where lower values\
  \ represent higher scores\nLRPMAXPMI – CMP Objective Measure score to support LRP\
  \ centers, infill, redevelopment and emerging growth areas, environmental sensitive\
  \ areas, and Environmental Justice and Equity populations, where the maximum score\
  \ is 3.0\nLRPMAXPR – CMP Objective Measure rank of LRPMAXPMI where lower values\
  \ represent higher scores\nCMPMAXPMI – Total of of the CMP Objective Measure scores,\
  \ where the maximum score is 15.0\nCMPMAXPR – Total CMP Objective Measure rank of\
  \ CMPMAXPMI where lower values represent higher scores"
organization: Delaware Valley Regional Planning Commission (DVRPC)
resources:
- description: ''
  format: API
  name: Esri Rest API
  url: https://arcgis.dvrpc.org/portal/rest/services/transportation/cmp2023_limitedaccess_bottleneck_segs/FeatureServer/0
- description: ''
  format: GeoJSON
  name: GeoJSON
  url: https://arcgis.dvrpc.org/portal/rest/services/transportation/cmp2023_limitedaccess_bottleneck_segs/FeatureServer/0/query?where=1=1&outsr=4326&outfields=*&f=geojson
- description: ''
  format: HTML
  name: DVRPC GIS Catalog
  url: https://dvrpc-dvrpcgis.opendata.arcgis.com/datasets/9389b09959404a789f30b6de5c2aa76e/explore
- description: ''
  format: XML
  name: Metadata XML
  url: https://arcgis.dvrpc.org/dvrpc/sharing/rest/content/items/9389b09959404a789f30b6de5c2aa76e/info/metadata/metadata.xml?format=default
schema: philadelphia
source: Delaware Valley Regional Planning Commission (DVRPC)
tags: []
time_period: null
title: 2023 CMP Focus Limited Access Roadway Bottlenecks (segments)
usage: unrestricted_without_agreement
---
