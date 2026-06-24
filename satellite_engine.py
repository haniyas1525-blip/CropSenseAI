import ee
import streamlit as st

from growth_stage_engine import get_growth_stage
from moisture_engine import get_stress
from irrigation_engine import get_irrigation
from water_deficit_engine import get_water_deficit
from weather_engine import get_weather

# =====================================================
# EARTH ENGINE INITIALIZATION
# =====================================================

service_account = st.secrets["gcp_service_account"]["client_email"]

credentials = ee.ServiceAccountCredentials(
    service_account,
    key_data=st.secrets["gcp_service_account"]["private_key"]
)

ee.Initialize(credentials)

# =====================================================
# MAIN FUNCTION
# =====================================================

def get_crop_data(area_name):

    areas = {
        "Hyderabad": [78.4867, 17.3850],
        "Warangal": [79.5941, 17.9689],
        "Nizamabad": [78.0941, 18.6725]
    }

    coords = areas[area_name]

    roi = ee.Geometry.Point(coords).buffer(10000)

    # =====================================================
    # SENTINEL-2 DATA
    # =====================================================

    image = (
        ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
        .filterBounds(roi)
        .filterDate("2025-01-01", "2025-12-31")
        .median()
    )

    # =====================================================
    # NDVI
    # =====================================================

    ndvi = image.normalizedDifference(
        ['B8', 'B4']
    ).rename('NDVI')

    # =====================================================
    # NDWI
    # =====================================================

    ndwi = image.normalizedDifference(
        ['B3', 'B8']
    ).rename('NDWI')

    # =====================================================
    # EXTRACT VALUES
    # =====================================================

    ndvi_value = ndvi.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=roi,
        scale=30,
        maxPixels=1e9
    ).getInfo()

    ndwi_value = ndwi.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=roi,
        scale=30,
        maxPixels=1e9
    ).getInfo()

    ndvi_score = ndvi_value.get("NDVI", 0)
    ndwi_score = ndwi_value.get("NDWI", 0)

    # =====================================================
    # GROWTH STAGE
    # =====================================================

    growth_stage = get_growth_stage(ndvi_score)

    # =====================================================
    # MOISTURE STRESS
    # =====================================================

    stress = get_stress(ndwi_score)

    # =====================================================
    # CROP CLASSIFICATION
    # =====================================================

    if ndvi_score < 0.2:
        crop_type = "Cotton 🌱"

    elif ndvi_score < 0.4:
        crop_type = "Wheat 🌾"

    elif ndvi_score < 0.6:
        crop_type = "Rice 🌾"

    else:
        crop_type = "Sugarcane 🎋"

    # =====================================================
    # WATER DEFICIT ENGINE
    # =====================================================

    water_deficit = get_water_deficit(
        stress,
        growth_stage
    )

    # =====================================================
    # WEATHER ENGINE
    # =====================================================

    weather = get_weather(area_name)

    # =====================================================
    # IRRIGATION ADVISORY
    # =====================================================

    if weather["rainfall"] > 30:

        irrigation = "🌧 Rain expected. Delay irrigation."

    else:

        irrigation = get_irrigation(
            stress,
            growth_stage
        )
        

    
    # =====================================================
    # RETURN DASHBOARD DATA
    # =====================================================

    return {

        "crop_type": crop_type,

        "ndvi": round(ndvi_score, 3),

        "ndwi": round(ndwi_score, 3),

        "stress": stress,

        "growth_stage": growth_stage,

        "water_deficit": water_deficit,

        "irrigation": irrigation,

        "temperature": weather["temperature"],

        "humidity": weather["humidity"],

        "rainfall": weather["rainfall"]

    }