import folium
import ee
import streamlit as st

service_account = st.secrets["gcp_service_account"]["client_email"]

credentials = ee.ServiceAccountCredentials(
    service_account,
    key_data=st.secrets["gcp_service_account"]["private_key"]
)

ee.Initialize(credentials)


def create_map(area_name, selected_layer):

    areas = {
        "Hyderabad": {
            "bbox": [78.2, 17.1, 78.7, 17.6],
            "center": [17.3850, 78.4867]
        },
        "Warangal": {
            "bbox": [79.2, 17.6, 80.0, 18.3],
            "center": [17.9689, 79.5941]
        },
        "Nizamabad": {
            "bbox": [77.8, 18.3, 78.5, 18.9],
            "center": [18.6725, 78.0941]
        }
    }

    bbox = areas[area_name]["bbox"]
    center = areas[area_name]["center"]

    # =====================================================
    # BASE MAP
    # =====================================================

    m = folium.Map(
        location=center,
        zoom_start=10,
        tiles=None
    )

    folium.TileLayer(
        tiles="https://mt1.google.com/vt/lyrs=s&x={x}&y={y}&z={z}",
        attr="Google Satellite",
        name="Satellite"
    ).add_to(m)

    roi = ee.Geometry.Rectangle(bbox)

    # =====================================================
    # CLOUD MASK
    # =====================================================

    def mask_s2(image):
        qa = image.select("QA60")

        cloud = 1 << 10
        cirrus = 1 << 11

        mask = qa.bitwiseAnd(cloud).eq(0).And(
            qa.bitwiseAnd(cirrus).eq(0)
        )

        return image.updateMask(mask)

    # =====================================================
    # SENTINEL-2 DATA
    # =====================================================

    image = (
        ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
        .filterBounds(roi)
        .filterDate("2024-11-01", "2025-03-01")
        .map(mask_s2)
        .median()
    )

    # =====================================================
    # NDVI
    # =====================================================

    if selected_layer == "NDVI":

        ndvi = image.normalizedDifference(
            ["B8", "B4"]
        ).clip(roi)

        ndvi_vis = ndvi.getMapId({
            "min": 0.0,
            "max": 0.8,
            "palette": [
                "#d73027",
                "#fdae61",
                "#ffffbf",
                "#a6d96a",
                "#1a9850"
            ]
        })

        folium.TileLayer(
            tiles=ndvi_vis["tile_fetcher"].url_format,
            attr="Google Earth Engine",
            name="NDVI",
            overlay=True,
            opacity=0.65
        ).add_to(m)

    # =====================================================
    # NDWI
    # =====================================================

    elif selected_layer == "NDWI":

        ndwi = image.normalizedDifference(
            ["B3", "B8"]
        ).clip(roi)

        ndwi_vis = ndwi.getMapId({
            "min": -0.3,
            "max": 0.4,
            "palette": [
                "#8c510a",
                "#d8b365",
                "#f6e8c3",
                "#5ab4ac",
                "#01665e"
            ]
        })

        folium.TileLayer(
            tiles=ndwi_vis["tile_fetcher"].url_format,
            attr="Google Earth Engine",
            name="NDWI",
            overlay=True,
            opacity=0.65
        ).add_to(m)

    # =====================================================
    # MOISTURE STRESS
    # =====================================================

    elif selected_layer == "Moisture Stress":

        ndwi = image.normalizedDifference(
            ["B3", "B8"]
        ).clip(roi)

        stress_vis = ndwi.getMapId({
            "min": -0.3,
            "max": 0.3,
            "palette": [
                "#ff0000",
                "#ffff00",
                "#00ff00"
            ]
        })

        folium.TileLayer(
            tiles=stress_vis["tile_fetcher"].url_format,
            attr="Google Earth Engine",
            name="Moisture Stress",
            overlay=True,
            opacity=0.70
        ).add_to(m)

    # =====================================================
    # CROP CLASSIFICATION
    # =====================================================

    elif selected_layer == "Crop Classification":

        ndvi = image.normalizedDifference(
            ["B8", "B4"]
        ).clip(roi)

        crop_vis = ndvi.getMapId({
            "min": 0.0,
            "max": 0.8,
            "palette": [
                "#d73027",
                "#fee08b",
                "#66bd63",
                "#1a9850"
            ]
        })

        folium.TileLayer(
            tiles=crop_vis["tile_fetcher"].url_format,
            attr="Google Earth Engine",
            name="Crop Classification",
            overlay=True,
            opacity=0.70
        ).add_to(m)

    # =====================================================
    # LEGENDS
    # =====================================================

    if selected_layer == "NDVI":

        legend_html = """
        <div style="
        position: fixed;
        bottom: 50px;
        left: 50px;
        z-index:9999;
        background:white;
        padding:12px;
        border-radius:10px;
        font-size:14px;
        box-shadow:0 0 15px rgba(0,0,0,0.2);
        ">
        <b>🌿 NDVI Legend</b><br><br>

        🟥 Low Vegetation<br>
        🟧 Low-Medium Vegetation<br>
        🟨 Moderate Vegetation<br>
        🟩 Healthy Vegetation<br>
        🟢 Very Healthy Vegetation
        </div>
        """

        m.get_root().html.add_child(folium.Element(legend_html))

    elif selected_layer == "NDWI":

        legend_html = """
        <div style="
        position: fixed;
        bottom: 50px;
        left: 50px;
        z-index:9999;
        background:white;
        padding:12px;
        border-radius:10px;
        font-size:14px;
        box-shadow:0 0 15px rgba(0,0,0,0.2);
        ">
        <b>💧 NDWI Legend</b><br><br>

        🟫 Dry Area<br>
        🟨 Moderate Moisture<br>
        🟦 Moist Area<br>
        🟦 High Moisture
        </div>
        """

        m.get_root().html.add_child(folium.Element(legend_html))

    elif selected_layer == "Moisture Stress":

        legend_html = """
        <div style="
        position: fixed;
        bottom: 50px;
        left: 50px;
        z-index:9999;
        background:white;
        padding:12px;
        border-radius:10px;
        font-size:14px;
        box-shadow:0 0 15px rgba(0,0,0,0.2);
        ">
        <b>🚨 Moisture Stress</b><br><br>

        🟥 High Stress<br>
        🟨 Moderate Stress<br>
        🟩 Healthy Moisture
        </div>
        """

        m.get_root().html.add_child(folium.Element(legend_html))

    elif selected_layer == "Crop Classification":

        legend_html = """
        <div style="
        position: fixed;
        bottom: 50px;
        left: 50px;
        z-index:9999;
        background:white;
        padding:12px;
        border-radius:10px;
        font-size:14px;
        box-shadow:0 0 15px rgba(0,0,0,0.2);
        ">
        <b>🌾 Crop Classification</b><br><br>

        🟥 Fallow Land<br>
        🟨 Maize<br>
        🟩 Paddy<br>
        🟢 Sugarcane
        </div>
        """

        m.get_root().html.add_child(folium.Element(legend_html))

    folium.LayerControl().add_to(m)

    return m