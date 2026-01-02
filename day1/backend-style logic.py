def login(username,password):
    if username =="admin"and password == "1234":
        return "login successful"
    return "invalid credential"
print(login("admin","1234"))