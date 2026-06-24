import ee

ee.Initialize(project='conductive-bot-499912-t2')


def get_ndvi_history(area_name):

    areas = {
        "Hyderabad": [78.4867, 17.3850],
        "Warangal": [79.5941, 17.9689],
        "Nizamabad": [78.0941, 18.6725]
    }

    coords = areas[area_name]

    roi = ee.Geometry.Point(coords).buffer(10000)

    months = [
        ("2025-01-01", "2025-01-31"),
        ("2025-02-01", "2025-02-28"),
        ("2025-03-01", "2025-03-31"),
        ("2025-04-01", "2025-04-30"),
        ("2025-05-01", "2025-05-31"),
        ("2025-06-01", "2025-06-30")
    ]

    ndvi_values = []

    for start, end in months:

        image = (
            ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
            .filterBounds(roi)
            .filterDate(start, end)
            .median()
        )

        ndvi = image.normalizedDifference(
            ["B8", "B4"]
        ).rename("NDVI")

        value = ndvi.reduceRegion(
            reducer=ee.Reducer.mean(),
            geometry=roi,
            scale=30,
            maxPixels=1e9
        ).getInfo()

        ndvi_values.append(
            round(value.get("NDVI", 0), 3)
        )

    return ndvi_values


def get_ndwi_history(area_name):

    areas = {
        "Hyderabad": [78.4867, 17.3850],
        "Warangal": [79.5941, 17.9689],
        "Nizamabad": [78.0941, 18.6725]
    }

    coords = areas[area_name]

    roi = ee.Geometry.Point(coords).buffer(10000)

    months = [
        ("2025-01-01", "2025-01-31"),
        ("2025-02-01", "2025-02-28"),
        ("2025-03-01", "2025-03-31"),
        ("2025-04-01", "2025-04-30"),
        ("2025-05-01", "2025-05-31"),
        ("2025-06-01", "2025-06-30")
    ]

    ndwi_values = []

    for start, end in months:

        image = (
            ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
            .filterBounds(roi)
            .filterDate(start, end)
            .median()
        )

        ndwi = image.normalizedDifference(
            ["B3", "B8"]
        ).rename("NDWI")

        value = ndwi.reduceRegion(
            reducer=ee.Reducer.mean(),
            geometry=roi,
            scale=30,
            maxPixels=1e9
        ).getInfo()

        ndwi_values.append(
            round(value.get("NDWI", 0), 3)
        )

    return ndwi_values