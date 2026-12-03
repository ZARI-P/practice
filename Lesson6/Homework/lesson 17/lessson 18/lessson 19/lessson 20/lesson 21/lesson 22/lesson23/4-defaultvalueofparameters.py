def describe_pet(pet_name, animal_type = "dog"):
    print(f"\nI have a {animal_type.title()}")
    print(f"my{animal_type.title()}'s name is {pet_name.title()}")
    
    describe_pet("Rosy")
    describe_pet("aslan", "cat")