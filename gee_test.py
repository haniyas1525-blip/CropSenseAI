import ee

ee.Initialize(project='conductive-bot-499912-t2')

image = ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED").first()

print("Connected!")
print(image.getInfo()["id"])