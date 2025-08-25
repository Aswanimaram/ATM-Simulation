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

# deposite function
def deposite(user_name:int):
    lg.debug("User in deposite page")
    deposite_amount=int(input("please enter deposite amount: "))
    if user_name in users_table:
        users_table[user_name][2]+= deposite_amount
        lg.info(f'{deposite_amount} withdraw successful and current balence is {users_table[user_name][2]}')
        print(f'{deposite_amount} withdraw successful and current balence is {users_table[user_name][2]}')

    else:
        lg.warning("user not found")
        print("user not found")