


def scale_recipe(name, servings, *ingredients, unit="g", **options):
    if servings < 1:
        print(f"Error: cannot scale '{name}' for {servings} servings "
              f"(servings must be >= 1).")
        return 0

    print(f"Shopping list for {name} ({servings} servings):")
    scaled = {}
    for ingredient, amount_per_serving in ingredients:
        amount = amount_per_serving * servings
        scaled[ingredient] = amount
        print(f"  - {ingredient}: {amount}{unit}")

    if options:
        print("Cooking notes:")
        for key, value in options.items():
            print(f"  - {key}: {value}")

    return scaled




# Demo

if __name__ == "__main__":
    # simple recipe
    print(scale_recipe("Pancakes", 4, ("flour", 60), ("milk", 120), ("egg", 0.5)))
    print()

    # different unit
    print(scale_recipe("Cocktail", 2, ("gin", 25), ("tonic", 100), unit="ml"))
    print()

    # several options (cooking notes)
    print(scale_recipe(
        "Roast Chicken", 6, ("chicken", 200), ("potatoes", 150),
        unit="g", oven="180C", time="45min", note="baste every 15 min",
    ))
    print()

    # invalid servings
    print(scale_recipe("Soup", 0, ("water", 100), ("salt", 2)))