import mysql.connector as db
import random

def dbconnection():
    con=db.connect(user='root',password='root',host='localhost',database='ATM')
    return con


def register(con):
    reg_name=input('Enter your full name: ')
    reg_aadhr=input('Enter your aadhar num: ')
    reg_phn=input('Enter your phone num: ')
    reg_addr=input('Enter your address: ')
    reg_typ=input('Which type of account you want like (savings/current): ')
    reg_dop=int(input('Deposite your first amount(must): '))
    reg_pass=input('Create your pin (4 digits): ')
    reg_accno = "AC" + str(random.randint(10000000, 99999999))
    cur=con.cursor()
    cur.execute('insert into ATM_users values(%s,%s,%s,%s,%s,%s,%s,%s)',[reg_accno,reg_name,reg_phn,reg_aadhr,reg_addr,reg_typ,reg_dop,reg_pass])
    con.commit()
    cur.close()
    return reg_accno

def All_users(con):
    cur=con.cursor()
    cur.execute('select * from ATM_users')
    val=cur.fetchall()
    cur.close()
    return val


def Acc_details(acc_no,con):
    cur=con.cursor()
    cur.execute('select * from ATM_users where acc_no = %s',[acc_no])
    val=cur.fetchall()
    cur.close()
    return val
    

def Trns_details(acc_no,con):
    cur=con.cursor()
    cur.execute('select * from transcation where acc_id = %s',[acc_no])
    val=cur.fetchall()
    cur.close()
    return val



def Trns_date(date,con):
    cur=con.cursor()
    cur.execute('select * from transcation where tns_date = %s',[date])
    val=cur.fetchall()
    cur.close()
    return val



def Debit(acc_no,amt,bln,con):
    cur=con.cursor()
    query = '''
        INSERT INTO transcation (acc_id, debit, credit, tns_date, tns_time, balance)
        VALUES (%s, %s, %s, CURDATE(), CURTIME(), %s)
    '''
    cur.execute(query,(acc_no,amt,0,bln))
    con.commit()
    cur.close()
    return True
    
def Credit(acc_no,amt,bln,con):
    cur=con.cursor()
    query = '''
        INSERT INTO transcation (acc_id, debit, credit, tns_date, tns_time, balance)
        VALUES (%s, %s, %s, CURDATE(), CURTIME(), %s)
    '''
    cur.execute(query,(acc_no,0,amt,bln))
    con.commit()
    cur.close()
    return True
                
def Pin(acc_no,new,con):
    cur=con.cursor()
    cur.execute('update ATM_users set user_pin = %s where acc_no=%s',[new,acc_no])
    con.commit()
    cur.close()
    return True
    
def Statement(acc_no,con):
    cur=con.cursor()
    cur.execute('select * from transcation where acc_id=%s',[acc_no])
    val=cur.fetchall()
    cur.close()
    return val
    


def chkbln(acc_no,con):
    cur=con.cursor()
    cur.execute('select balance from ATM_users where acc_no = %s',[acc_no])
    val=cur.fetchone()
    bln=val[0]
    cur.close()
    return bln

def chkacc(acc_no,pwd,con):
    cur=con.cursor()
    cur.execute('select count(*) from ATM_users where acc_no = %s and user_pin = %s',[acc_no,pwd])
    val=cur.fetchall()
    cur.close()
    return val
    
    
def is_valid_input(text):
    if text.strip() == "":
        return False
    if len(text) > 8:
        return False
    return True





def user_login():
    con=dbconnection()
    ch_op=input('Do have account(yes/no): ')
    if ch_op == 'yes':
        acc_no=input('Enter your account number: ')
        pwd = input('Enter your password: ')
        chk=chkacc(acc_no,pwd,con)
        if chk[0][0] == 1:
            while True:
                print()
                print()
                print('1.Account Details')
                print('2.Debit Amount')
                print('3.Credit Amount')
                print('4.Pin Change')
                print('5.Statement')
                print('6.exit')


                print()
                print()

                ch_user=input('Enter your option: ')
                print()
                if ch_user == '1':
                    user=Acc_details(acc_no,con)
                    for i in user:
                        print(f" Your account no:{i[0]}\n Name:{i[1]}\n Address: {i[4]}\n Aadhar no: {i[3]}\n Phone no: {i[2]}\n Account_type: {i[5]}\n Account Balance: {i[6]}")
                        

                elif ch_user  == '2':
                    user_amt=int(input('enter your amount: '))
                    ck=chkbln(acc_no,con)
                    
                    if ck>user_amt:
                        cur=con.cursor()
                        cur.execute('update ATM_users set balance=balance-%s where acc_no=%s',[user_amt,acc_no])
                        con.commit()
                        cur.close()
                        cbk=chkbln(acc_no,con)
                        user=Debit(acc_no,user_amt,cbk,con)
                        if user == True:
                            print(f"your Amount is successfully Debited Now your Bank Balance: {cbk}")

                    else:
                        print("Insuffficient balance in your account")
                    
                    
                elif ch_user  == '3':
                    user_amt=int(input('enter your amount: '))
                    cur=con.cursor()
                    cur.execute('update ATM_users set balance=balance+%s where acc_no=%s',[user_amt,acc_no])
                    con.commit()
                    cur.close()
                    cbk=chkbln(acc_no,con)
                    user=Credit(acc_no,user_amt,cbk,con)
                    if user == True:
                        print(f"your Amount is successfully Credited Now your Bank Balance: {cbk}")
                    
                    
                elif ch_user  == '4':
                    new_pin=input('enter your new pin: ')
                    valid=is_valid_input(new_pin)
                    if valid == True:
                        user=Pin(acc_no,new_pin,con)
                        if user == True:
                            print()
                            print()
                            print('New Pin is successfully Generated')
                    else:
                        print()
                        print('New pin is not generating please enter valid pin')
                            

                    
                elif ch_user  == '5':
                    user=Statement(acc_no,con)
                    for i in user:
                        print(f"Account num: {i[0]}\t Debit Amount: {i[1]}\t Credit Amount: {i[2]}\t Date: {i[3]} \t Time: {i[4]} \t Balance: {i[5]}")
                        print()
                        print("_"*40)
                        print()
                    
                    
                elif ch_user  == '6':
                    print('_'*40,'THANK YOU FOR YOUR VALID TIME','_'*40)
                    exit()
                else:
                    print('_'*40,'INVALID OPTION YOU CHOOSE','_'*40)

        elif chk[0][0] == 0:
            print('Invalid ACCOUNT NUM OR PASSWORD')
            

    elif ch_op == 'no':
        reg=register(con)
        print()
        print('Your Registration is Successfully Completed')
        print(f'your account number is {reg}')
        print()
        print()
        print(f"NOTE:don't forgot your account number and pin")

    else:
        print('_'*40,'INVALID OPTION YOU CHOOSE','_'*40)
        



def admin():
    con=dbconnection()
    admin='augustin'
    pwd='stin999'
    admin_id=input('Enter Admin id: ')
    admin_password=input('Enter Admin password: ')
    
    if admin_id == admin and admin_password == pwd:
        while True:
            print()
            print()
            print('1. View all Users')
            print('2. View complete Account Details of Particular User')
            print('3. View complete Transactions of Particular User')
            print('4. View complete Transcation of Particular Day')
            print('5. Exiting')
            print()

            ch = input('choose one of the above option : ')
            if ch == '1':
                print()
                print()
                All=All_users(con)
                for user in All:
                    print()
                    print(f" Account no: {user[0]}\n Password: {user[7]}\n Name: {user[1]}\n Phone no: {user[2]}\n Aadhar no: {user[3]}\n Address: {user[4]}\n Account type: {user[5]}\n Balance: {user[6]}")
                    print()
                
            elif ch == '2':
                print()
                print()
                acc_no=input('Enter user Account number : ')
                p_user=Acc_details(acc_no,con)
                for user in p_user:
                    print()
                    print(f" Account no: {user[0]}\n Password: {user[7]}\n Name: {user[1]}\n Phone no: {user[2]}\n Aadhar no: {user[3]}\n Address: {user[4]}\n Account type: {user[5]}\n Balance: {user[6]}")
                    print()
                
            elif ch == '3':
                print()
                print()
                acc_no=input('Enter user Account number : ')
                user=Trns_details(acc_no,con)
                for i in user:
                    print()
                    print(f"Account num: {i[0]}\t Debit Amount: {i[1]}\t Credit Amount: {i[2]}\t Date: {i[3]} \t Time: {i[4]} \t Balance: {i[5]}")
                    print()
                    print("_"*40)
                    print()
                
                pass
            elif ch == '4':
                print()
                print()
                date=input('Enter which date you want to see transcations("yyyy-mm-dd"): ')
                dt=Trns_date(date,con)
                for i in dt:
                    print(f"Account no: {i[0]}\t Debit Amount: {i[1]}\t Credit amount: {i[2]}\t Date: {i[3]}\t Time: {i[4]}\t Balance: {i[5]}")
                    print()
                
            
            elif ch == '5':
                print()
                print('_'*40,'THANK YOU FOR YOUR VALID TIME','_'*40)
                exit()
                
        
    else:
        print('Invalid ACCOUNT NUM OR PASSWORD')


admin()








































