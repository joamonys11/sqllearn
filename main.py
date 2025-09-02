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
    # print("ROW DETAIL ",rows)
    for row in rows:
        print(row)

    cur.execute("SELECT name , age , email , Address From usersdata")
    rows = cur.fetchone()
    print("NAME AND AGE ",rows)

def SearchAge():
    agesearch = int(input("Enter the age to search: "))
    cur.execute("SELECT name, age, email, Address FROM usersdata WHERE age >= ?", (agesearch,))
    rows = cur.fetchall()
    if rows:
        print("Users with age >= {}:".format(agesearch))
        for row in rows:
            print(row)
    else:
        print("No users found with  age >= {}".format(agesearch))
    

def Showtable():
    cur.execute("SELECT * FROM usersdata ORDER BY age DESC  limit 2 ")
    rows = cur.fetchall()
    for row in rows:
        print(row)

def UpdateDB():
    search = input("Enter the name to search: ")
    cur.execute("SELECT * FROM usersdata WHERE name = ?", (search,))
    result = cur.fetchone()
    if result:
        print("Record found:", result)
    else:
        print("No record found with that name.")
        return
    user_id = result[0]
    new_name = input("Enter the new name: ")
    cur.execute("UPDATE usersdata SET name = ? WHERE id = ?", (new_name, user_id))
    conn.commit()
    print(f"Record with ID {user_id} updated.")

def Menu():
    print(""" Select 1 to build DB 
          Select 2 to fetch DB
          Select 3 to Insert DATA
          Select 4 to Exits
          Select 5 to Update DATA
          SELECT 6 to SEARCH AGE
          SELECT 7 to SHOW TABLE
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
    elif choice == 5:
        UpdateDB()
    elif choice == 6:
        SearchAge()
    elif choice == 7:
        Showtable()
    else:
        print("Invalid choice. Please try again.")


if __name__ == "__main__":
    while True:
        Menu()    
    conn.close()