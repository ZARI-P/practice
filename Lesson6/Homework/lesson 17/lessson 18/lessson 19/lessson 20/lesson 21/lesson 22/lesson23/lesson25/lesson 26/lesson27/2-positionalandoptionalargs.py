def make_pizza(size, *toppings):
    print(f"\nmaking a {size}-inches pizza with the following toppings:")
    for top in toppings:
        print(f" - {top}")
        
        
        make_pizza(16, "pepperoni")
    make_pizza(12,  "Mushrooms", "green peppers", "extra cheese", "black olive","pineapple")