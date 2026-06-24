def get_growth_stage(ndvi):

    if ndvi < 0.25:
        return "Emergence"

    elif ndvi < 0.35:
        return "Vegetative"

    elif ndvi < 0.45:
        return "Flowering"

    else:
        return "Maturity"