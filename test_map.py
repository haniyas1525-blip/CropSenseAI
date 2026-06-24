import ee
import geemap

ee.Initialize(project='conductive-bot-499912-t2')

Map = geemap.Map()

Map.add_basemap("SATELLITE")

Map