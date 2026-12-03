unconfirmed_users = ["zahra", "aylar", "mahta"]
confirmed_users = []

while unconfirmed_users:
    current_user = unconfirmed_users.pop()
    
    print(f"verified user: {current_user.title()}")
    confirmed_users.append(current_user)
    
    print("\nthe following users have been confirmed: ")
    
    for conf in confirmed_users:
        print(conf.title())
        
        print("----------------")
        print(confirmed_users[0])
        print(confirmed_users[0])