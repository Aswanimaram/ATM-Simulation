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

# transer function
def Transfer(user_name):
    lg.debug("User in transfer page")
    recevier_amount=int(input("Enter Recevier account number: "))
    amount=int(input("Enter amount: "))
    lg.info(f"recevier account is {recevier_amount} and amount is {amount}")
    current_amount=users_table[user_name][2]
    if recevier_amount in users_table:
        if current_amount >= amount:
            #amount updatetion in users table
            users_table[user_name][2] += amount
            lg.info(f'{amount} transfer successful and current balence is{users_table[user_name][2]}')
            print(f'{amount} transfer successful and current balence is{users_table[user_name][2]}')
        else:
            lg.warning("Insufficent amount")
            print("Insufficent amount")
    else:
        lg.warning(f'{recevier_amount} not fount')
        print(f'{recevier_amount} not fount')