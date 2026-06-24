import ee

ee.Initialize(project='conductive-bot-499912-t2')

roi = ee.Geometry.Point([78.4867, 17.3850]).buffer(10000)

image = (
    ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
    .filterBounds(roi)
    .filterDate("2025-01-01", "2025-12-31")
    .median()
)

ndvi = image.normalizedDifference(['B8', 'B4']).rename('NDVI')

stats = ndvi.reduceRegion(
    reducer=ee.Reducer.mean(),
    geometry=roi,
    scale=30,
    maxPixels=1e9
)

print("Average NDVI:")
print(stats.getInfo())