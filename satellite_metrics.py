import ee

# Connect to Earth Engine
ee.Initialize(project='conductive-bot-499912-t2')

# Pilot Area (Hyderabad)
roi = ee.Geometry.Point([78.4867, 17.3850]).buffer(10000)

# Sentinel-2 Image Collection
image = (
    ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
    .filterBounds(roi)
    .filterDate("2025-01-01", "2025-12-31")
    .median()
)

# NDVI (Vegetation Health)
ndvi = image.normalizedDifference(['B8', 'B4']).rename('NDVI')

# NDWI (Water Content)
ndwi = image.normalizedDifference(['B3', 'B8']).rename('NDWI')

# Calculate Average NDVI
ndvi_value = ndvi.reduceRegion(
    reducer=ee.Reducer.mean(),
    geometry=roi,
    scale=30,
    maxPixels=1e9
).getInfo()

# Calculate Average NDWI
ndwi_value = ndwi.reduceRegion(
    reducer=ee.Reducer.mean(),
    geometry=roi,
    scale=30,
    maxPixels=1e9
).getInfo()

# Extract Numerical Values
ndvi_score = ndvi_value['NDVI']
ndwi_score = ndwi_value['NDWI']

# Moisture Stress Classification
if ndwi_score > 0.2:
    stress = "Low"

elif ndwi_score > 0:
    stress = "Moderate"

else:
    stress = "High"

# Growth Stage Estimation (Simple Prototype)
if ndvi_score < 0.2:
    growth_stage = "Emergence"

elif ndvi_score < 0.4:
    growth_stage = "Vegetative"

elif ndvi_score < 0.6:
    growth_stage = "Flowering"

else:
    growth_stage = "Maturity"

# Irrigation Advisory
if stress == "High":
    irrigation = "Apply irrigation within 24 hours"

elif stress == "Moderate":
    irrigation = "Monitor field and irrigate within 48 hours"

else:
    irrigation = "No irrigation required"

# Results
print("\n===== CropSense AI Results =====\n")

print(f"NDVI: {round(ndvi_score, 3)}")
print(f"NDWI: {round(ndwi_score, 3)}")

print(f"\nGrowth Stage: {growth_stage}")
print(f"Moisture Stress: {stress}")

print(f"\nIrrigation Advisory:")
print(irrigation)

print("\n===============================\n")