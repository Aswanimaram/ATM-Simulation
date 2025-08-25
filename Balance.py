import logging as lg
lg.basicConfig(
    filename="app.log",
    level=lg.DEBUG,
    format = "[%(asctime)s - %(levelname)s] - %(message)s"
)


# account table 
account_table = {
    12345:6789,
    123456:6789
    }
#users table
users_table = {
    12345:["Aswini","maramaswani123@gmail.com",1000],
    123456:["Ashu","gmail.com",2000]}

# balence function
def Balance(user_name):
    lg.info("User in balence page")
    if user_name in users_table:
        amount=users_table[user_name][2]
        lg.info(f"{user_name} user current balence is {amount}")
        print(f"{user_name} user current balence is {amount}")
    else:
        lg.warning("user not found")
        print("user not found")