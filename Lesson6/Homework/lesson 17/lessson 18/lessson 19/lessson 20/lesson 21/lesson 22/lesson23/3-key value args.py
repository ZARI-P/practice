def describe_pet(animal_type, pet_name):
    print(f"\nI have a {animal_type.title()}")
    print(f"my{animal_type.title()}'s name is {pet_name.title()}")
    
    describe_pet(animal_type="hamster", pet_name="harry")