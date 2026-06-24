def get_water_deficit(stress, growth_stage):

    if growth_stage == "Emergence":

        if stress == "High":
            return 20

        elif stress == "Moderate":
            return 10

        else:
            return 5

    elif growth_stage == "Vegetative":

        if stress == "High":
            return 40

        elif stress == "Moderate":
            return 25

        else:
            return 10

    elif growth_stage == "Flowering":

        if stress == "High":
            return 60

        elif stress == "Moderate":
            return 35

        else:
            return 15

    else:  # Maturity

        if stress == "High":
            return 30

        elif stress == "Moderate":
            return 15

        else:
            return 5