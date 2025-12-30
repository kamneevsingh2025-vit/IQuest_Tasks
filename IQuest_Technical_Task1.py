import mysql.connector as con

mydb=con.connect(host='localhost',user='root', password='jas4',charset='utf8')
mycursor=mydb.cursor()
#mycursor.execute("CREATE DATABASE signup")
mycursor.execute("USE signup")
#mycursor.execute("CREATE TABLE sign(userid varchar(10) primary key, name varchar(35), pwd varchar(30), em varchar(50))")

print ("""1.SIGN UP
2.SIGN IN
3.EXIT""")

while True:
    ch=input("ENTER CHOICE: ")
    if ch=='1':
        
            i=input("ENTER USER ID: ")
            mycursor.execute("select * from sign where userid={}".format(i))
            rec=mycursor.fetchall()
            for j in rec:
                if i==j[0]:
                    print ("""CONDITIONS NOT SATISFIED
                                            ENTER USER ID AGAIN""")
                else:
                    break
            n=input("ENTER NAME: ")
            while True:
                print("""*****CONDITIONS*****
                1. 1 UPPERCASE AND LOWERCASE
                2. 1 DIGIT
                3. 1 SPECIAL CHARACTER
                4. MIN LENGTH 8""")
                ps=input("ENTER PASSWORD: ")
                if  len(ps)>=8 and ps.isalnum()==False and ps.isalpha()==False and ps.isupper()==False and ps.islower()==False:
                    break
                else:
                    print ("""CONDITIONS NOT SATISFIED
                                            ENTER PASSWORD AGAIN""")
            e=input("ENTER E-MAIL: ")
            query="insert into sign values('{}','{}','{}','{}')".format(i,n,ps,e)
            mycursor.execute(query)
            mydb.commit()

    elif ch=='2':
        i2=(input("ENTER USER ID:"))
        mycursor.execute("select * from sign where userid={}".format(i2))
        rec=mycursor.fetchall()
        if len(rec)==0:
            print("USER NOT FOUND")
        elif len(rec)>0:
            for r in rec:
                if i2==r[0]:
                    ps2=input("ENTER PASSWORD:")
                    for k in rec:
                        if ps2==k[2]:
                            if r==k:
                                print("*SIGNED IN*")
                            else:
                                print("WRONG PASSWORD")
                        else:
                            print("PASSWORD NOT FOUND")
                else:
                    print("USER NOT FOUND")
        else:
            print("CAN'T SIGN IN")
    elif ch == "3":
                print("Thank you for using the program. Goodbye!")
                break