def build_profile(firstname, lastname, **userinfo):
    userinfo['firstname'] = firstname
    userinfo['lastname']  = lastname
    return userinfo

user_profile = build_profile("sina", "sasani",
                             location="tehran",
                             field="back-end",
                             fromwork= "nestjs",
                             microservice="rabbitmo")
print(user_profile)