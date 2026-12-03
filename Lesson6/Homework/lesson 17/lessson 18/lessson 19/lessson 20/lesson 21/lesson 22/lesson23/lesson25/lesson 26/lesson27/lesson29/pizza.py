def make_pizza(size, *toppings):
    print(f"\nMaking a {size}-inches pizza with the following toppings:")
    for top in toppings:
        print(f" - {top}")