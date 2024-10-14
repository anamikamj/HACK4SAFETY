#BANKING SYSTEM
import mysql.connector  #importing mysql python connector
import datetime
mydb = mysql.connector.connect(host="localhost",user="root",passwd="root123",database="project")
mycursor = mydb.cursor()    #cursor object

#table : account
q="create table if not exists ACCOUNT (accno int(20) primary key,name varchar(30),address varchar(200),email varchar(50),ph int(12),amount float)"
mycursor.execute(q)

#table: transaction
q1="create table if not exists TRANSACTION(tid int(10) primary key auto_increment,accno int(20),dot date,amt float,tot varchar(20),balance float,foreign key(accno) references account(accno))"
mycursor.execute(q1)


#ADMIN
def admin():
    def check(accno):   #function for checking for account no
        q="select accno from account where accno={}".format(accno)
        mycursor.execute(q)
        myrecords = mycursor.fetchall()
        if myrecords==[]:
            return 0
        else:
            return 1
        
    def adddata():      #function to add an account
        mycursor.execute("select max(accno) from account")
        myrecords = mycursor.fetchone()
        if myrecords==(None,):
            accno=1000
        else:
            accno=myrecords[0]+1
                   
        name=input("enter name :")
        address=input("enter address :")
        email=input("enter email address :")
        ph=int(input("enter phone number :"))
        amount=float(input("enter the initial amount to be deposited :"))
        q="insert into account values({},'{}','{}','{}',{},{})".format(accno,name,address,email,ph,amount)
        mycursor.execute(q)
        mydb.commit()
        print("Data added successfully")
        
    def display():      #function to display data
        mycursor.execute("Select * from account")
        myrecords = mycursor.fetchall()
        for x in myrecords:
            print(x)
            
    def search():       #function to search for an 
        accno=int(input("enter the account number to be searched: "))
        x=check(accno)
        if x==1:
            print("Search succesful")
            mycursor.execute("select * from account where accno={}".format(accno))
            myrecords = mycursor.fetchall()
            for x in myrecords:
                print(x)
        else:
            print("Account number entered not found")
            
    def updatedata():       #function to update data
        accno=int(input("enter the account number to be searched: "))
        x=check(accno)     
        if x==1:
            choice=input("enter the field to be modified(FULL CAPS)(NAME / ADDRESS / PHONE / EMAIL )")  #choices for update
            if choice=="NAME":
                n=input("enter the new name to be entered")
                mycursor.execute("update account set name='{}' where accno={}".format(n,accno))
                mydb.commit()
            elif choice=="ADDRESS":
                a=input("enter the new address to be entered")
                mycursor.execute("update account set address='{}' where accno={}".format(a,accno))
                mydb.commit()
            elif choice=="PHONE":
                ph=input("enter the new phone number to be entered")
                mycursor.execute("update account set ph='{}' where accno={}".format(ph,accno))
                mydb.commit()
            elif choice=="EMAIL":
                ph=input("enter the new email to be entered")
                mycursor.execute("update account set email='{}' where accno={}".format(ph,accno))
                mydb.commit()
                
        else:
            print("Account number entered  not found")
            
    def deldata():      #function to delete data
        accno=int(input("enter the account number to be deleted: "))
        x=check(accno)
        if x==1:
            mycursor.execute("delete from account where accno={}".format(accno))
            mydb.commit()
            print("Deletion successful")
        else:
            print("Account number entered not found")
            
    def datewisetransaction():  
        d=input("Enter date: ")
        q1="select sum(amt) from transaction where dot='{}' and tot='Withdraw'".format(d)
        mycursor.execute(q1)
        data1=mycursor.fetchone()
        if data1==[]:
            print("No withdrawal made on this day")
        else:
            print("TOTAL AMOUNT WITHDRAWN :",data1[0])
        q2="select sum(amt) from transaction where dot='{}' and tot='Deposit'".format(d)
        mycursor.execute(q2)
        data2=mycursor.fetchone()
        if data2==[]:
            print("No deposit made on this day")
        else:
            print("TOTAL AMOUNT DEPOSITED :",data2[0])

    def greateramount():
        a=int(input("Enter required amount: "))
        q="select * from account where amount>{}".format(a)
        mycursor.execute(q)
        d=mycursor.fetchall()
        if d==[]:
            print("No account with amount greater than required amount")
        else:
            print("ACCNO \t NAME\t\t ADDRESS\t\t EMAIL\t\t PHONE\t\tAMOUNT\t")
            for i in d:
                print(i[0],"\t",i[1],"\t",i[2],"\t",i[3],"\t",i[4],"\t",i[5])
                
    def menu():     #submenu-1
        while True:
            print ("1. Add record")
            print ("2. Display records")
            print("3. Search record")
            print ("4. Update record")
            print("5. Delete record")
            print("6.Datewise transaction")
            print("7.Details of account holders with amount greater than the amount entered")
            print("8. Return to main menu")
            choice=int(input("Enter your choice: "))
            if choice == 1:
                print("adding data")        #calling function to add data
                adddata()
            elif choice== 2:
                print("displaying data")    #calling function to display data
                display()
            elif choice ==3:
                print("searching data")     #calling function to search data
                search()
            elif choice== 4:
                print("updating data")      #calling function to update data
                updatedata()
                
            elif choice== 5:
                print("deleting data")
                deldata()
            elif choice==6:
                print("withdraw/deposit on a day")
                datewisetransaction()
            elif choice==7:
                print("Details of account holders with amount greater ")
                greateramount()        
            elif choice == 8:
                print("Returning to main menu")
                break
            else:
                print("wrong input")


    menu()
    
#TRANSACTION
def transaction():
    
    def check_account(ano):     #function for checking account no
        q="select name,amount from account where accno={}".format(ano)
        mycursor.execute(q)
        data=mycursor.fetchall()
        if data==[]:
            return 0
        else:
            return (data)
    def deposit():      #function to deposit
        ano=int(input("enter the account number: "))
        data=check_account(ano)
        if data==0:
            print("Sorry you have entered a wrong account  number")
        else:
            
            n=data[0][0]
            amt=data[0][1]
            now = datetime.date.today()
            dot=now
            print("Name of account holder ",n)
            print("Current balance is ",amt)
            a=float(input("enter the amount deposited: "))
            b=amt+a
            tot=("Deposit")
            mycursor.execute("insert into transaction(accno,dot,amt,tot,balance) values ({},'{}',{},'{}',{})".format(ano,dot,a,tot,b))
            q2="update account set amount=amount+{} where accno={}".format(a,ano)
            mycursor.execute(q2)
            mydb.commit()
            print("An amount of ",a," has been added to ",ano," successfully")

    def minbalance():   #to check min balance
        ano=int(input("enter account no: "))
        q="select name,amount from account where accno={}".format(ano)
        mycursor.execute(q)
        d=mycursor.fetchone()
        if d[1]<500:
            print(d[0],"You do not have the minimum amount required for withdrawal")
        else:
            print(d[0],"You have the minimum amount required for withdrawal")

        
    def withdrawal():       #function to withdraw
        ano=int(input("enter the account number: "))
        data=check_account(ano)
        if data==0:
            print("Sorry you have entered a wrong account number")
        else:
            
            n=data[0][0]
            amt=data[0][1]
            
            print("Name of account holder ",n)
            print("Current balance is ",amt)
            a=float(input("enter the amount to be withdrawn: "))
            b=amt-a
            if amt-a<500:
                print("Withdrawal exceeded minimum balance")
            else:
                now = datetime.date.today()
                dot=now
                tot=("Withdraw")
                mycursor.execute("insert into transaction(accno,dot,amt,tot,balance) values ({},'{}',{},'{}',{})".format(ano,dot,a,tot,b))
                q2="update account set amount=amount-{} where accno={}".format(a,ano)
                mycursor.execute(q2)
                mydb.commit()
                print("An amount of ",a," has been withdrawn from ",ano," successfully")

        
    def check_balance():    #function to check 
        ano=int(input("enter the account number: "))
        data=check_account(ano)
        if data==0:
            print("Sorry you have entered a wrong account number")
        else:
            
            n=data[0][0]
            amt=data[0][1]
            print("Name of account holder ",n)
            print("Current balance is ",amt)

    def passbook():   #function to display  
        ano=int(input("enter the account number: "))
        q="select account.accno,account.name,address,ph,email,dot,amt,tot,balance from account,transaction where account.accno=transaction.accno and account.accno={}".format(ano)
        mycursor.execute(q)
        data=mycursor.fetchall()
        if data==[]:
            print("Sorry you have entered a wrong account number")
        else:
            print("ACCOUNT NO: ",data[0][0])
            print("NAME:",data[0][1])
            print("ADDRESS:",data[0][2])
            print("PHONE NO",data[0][3])
            print("EMAIL",data[0][4])
            print("  DATE\t\t  AMOUNT\t\t TOT\t\t BALANCE")
            for i in data:
                print(i[5],"\t",i[6],"\t",i[7],"\t",i[8])
                
    def available_balance():    #function to display
        mycursor.execute("select sum(amount) from account")
        x=mycursor.fetchone()
        print("Available balance is :",x[0])

    while True:
        print("1.Deposit")
        print("2.To check if the user has minimum balance")
        print("3.Withdraw")
        print("4.Check balance")
        print("5. Passbook")
        print("6. Available Balance")
        print("7. Return to main menu")
        ch=int(input("Enter choice :"))
        if ch==1:
            deposit()           #function call to deposit
        elif ch==2:
            minbalance()
        elif ch==3:
            withdrawal()        #functional call to withdraw
        elif ch==4:
            check_balance()     #function call to check balance
        elif ch==5:
            passbook()          #function call to display passbook
        elif ch==6:
            available_balance()     #function call to available balance
        elif ch==7:
            print("Returning to main menu")  
            break
        else:
            print("Wrong choice")
            
while True: #main menu
    print("*"*20,"WELCOME TO AK BANK","*"*20)
    print("1.ADMIN \n2.TRANSACTION \n3.EXIT")
    print("_"*60)
    ch=int(input("Enter The Choice: "))
    if ch==1:
        pswd=input("enter the password")
        if pswd=="admin":
            admin()
        else:
            print("wrong password")
    elif ch==2:
        transaction()
    elif ch==3:
        print("EXITING")
        print("Thankyou Visit Again")
        break
    else:
        print("wrong choice")

