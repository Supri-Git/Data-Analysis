import mysql.connector

mydb = mysql.connector.connect(host="localhost",user="root",password="MySQL8045",database="mydb")

mycursor = mydb.cursor()

# To Create a New Table via Code
# mycursor.execute("CREATE TABLE Users(FIRST_NAME CHAR(20) NOT NULL, LAST_NAME CHAR(20), AGE INT, GENDER CHAR(1))")

mycursor.execute("select * from departments")

res = mycursor.fetchall()

for i in res:
    print(i)