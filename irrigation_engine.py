def get_irrigation(stress, growth_stage):

    if stress == "High":

        if growth_stage == "Flowering":
            return "Critical irrigation required within 24 hours"

        elif growth_stage == "Vegetative":
            return "Apply irrigation within 24 hours"

        else:
            return "Apply irrigation within 48 hours"

    elif stress == "Moderate":

        return "Monitor moisture and irrigate within 48 hours"

    else:

        return "No irrigation required"