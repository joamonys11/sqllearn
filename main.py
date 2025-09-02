import sqlite3


conn = sqlite3.connect('example.db')
cur = conn.cursor()




def buildDB():
    cur.execute("""
    CREATE TABLE IF NOT EXISTS usersdata
                ( id INTEGER PRIMARY KEY ,name TEXT , age INTEGER , email TEXT ,Address TEXT , phonenumber TEXT , password TEXT )   
                """ )
    conn.commit()

def InsertDATA():
    
    print(""" INSERT DATA INTO TABLE  """)  
    print("HOW MANY RECORDS YOU WANT TO INSERT  ")
    n = int(input("Inpurt number of records :  "))
    for i in range(n):
        print(f"ENTER RECORD {i+1} DETAILS ")
        name = input("Enter your name :  ")
        age = int (input ("Enter your age :  "  ))
        email = input("Enter your email :  ")
        Address = input("Enter your Address :  ")
        phonenumber = input("Enter your phonenumber :  ")
        password = input("Enter your password :  ")
        cur.execute("INSERT INTO usersdata VALUES (NULL,?,?,?,?,?,?)", (name, age, email, Address, phonenumber, password)
                    )
        conn.commit()

def fetchDB():
    cur.execute("SELECT * FROM usersdata")
    rows = cur.fetchall()
    print("ROW DETAIL ",rows)
    for row in rows:
        print(row)

def UpdateDB():
    
    search = input("Enter to update :  ")
    cur.execute("SELECT * FROM usersdata WHERE name = ?", (search,))
    

    
    


    cur.execute("UPDATE usersdata SET name = ? WHERE id = ?", ("New Name"))
            )
    
    
    conn.commit()

def Menu():
    print(""" Select 1 to build DB 
          Select 2 to fetch DB
          Select 3 to exit
          Select 4 to Insert DATA
          """)
    choice = int(input("Enter your choice: "))
    if choice == 1:
        buildDB()
    elif choice == 2:
        fetchDB()
    elif choice == 3:
        InsertDATA()
    elif choice == 4:
        exit()
    else:
        print("Invalid choice. Please try again.")


if __name__ == "__main__":
    while True:
        Menu()    
    conn.close()