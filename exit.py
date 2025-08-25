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

# exit function
def exit():
    lg.info("User in exit page")
    print("Successfully exited,thankyou for using codegnan online bank services")
    return True
    