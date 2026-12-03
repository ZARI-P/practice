responses = {}

polling_active = True

while polling_active:
    name = input("\nwhats your name niga? ")
    response = input("whitch mountain whould you like to climb someday? ")
    
    responses[name] = response
    
    repaet = input("whould you like to let another person to repound? (yes/no)")
    if repaet == 'no':
        polling_active = False
        
        print('------polling resulte--------')
        
        for name, res in responses.items():
            print(f"{name.title()}whould like to climb{res}.")