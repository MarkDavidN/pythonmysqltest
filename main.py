import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user="macd",
    passwd="7695",
    database="test2db"
)
mycursor = mydb.cursor()
students=[("john",21),("mercy",21),("peter", 21),("john",21)
          ]
formula="INSERT INTO students(name,age) VALUES (%s,%s)"
mycursor.executemany(formula,students)
mydb.commit()