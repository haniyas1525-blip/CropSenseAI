def get_stress(ndwi):

    if ndwi > -0.25:
        return "Low"

    elif ndwi > -0.35:
        return "Moderate"

    else:
        return "High"