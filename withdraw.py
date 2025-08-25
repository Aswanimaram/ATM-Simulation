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

# withdraw function
def withdraw(user_name):
    lg.info("User in withdraw page")
    amount=users_table[user_name][2]
    withdraw_amount=int(input("please enter withdraw amount: "))
    if amount >= withdraw_amount:
        users_table[user_name][2]-= withdraw_amount
        lg.info(f'{withdraw_amount} withdraw successful and current balence is {users_table[user_name][2]}')
        print(f'{withdraw_amount} withdraw successful and current balence is {users_table[user_name][2]}')

    else:
        lg.warning("Insufficent amount")
        print("Insufficent amount")
    
