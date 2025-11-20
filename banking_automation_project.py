from tkinter import Tk,Label,Frame,Entry,Button,messagebox,simpledialog,filedialog
from tkinter.ttk import Combobox
import time
from PIL import Image,ImageTk
import autotable_creation
import random
import sqlite3
import gmail
from tkintertable import TableCanvas,TableModel
import re



win=Tk()
win.title("my Project")
win.state("zoomed")
win.resizable(width=False,height=False)
win.configure(bg="powder blue")

header_title=Label(win,text="Banking Automation",font=('arial',40,"bold","underline"),bg="powder blue")
header_title.pack()

current_date=time.strftime("%d-%b-%Y")
header_date=Label(win,text=current_date,font=('arial',20,"bold","underline"),bg="powder blue",fg="blue")
header_date.pack(pady=10)

footer_title=Label(win,text="By R..K..Ranjan\nEmail:rkranjan6677@gmail.com\nProject Guide: Aditya Sir",font=('arial',15,"bold"),bg="powder blue")
footer_title.pack(side="bottom")

img=Image.open('banking_logo.jpg').resize((300,150))
bitmap_img=ImageTk.PhotoImage(img,master=win)

logo_label=Label(win,image=bitmap_img)
logo_label.place(relx=0,rely=0)

def main_screen():
    frm=Frame(win,highlightbackground="black",highlightthickness=2)
    frm.configure(bg="pink")
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)

    global cap
    cap=''
    def generate_captcha():
          global cap
          d=str(random.randint(0,9))
          cap=cap+d
          ch=chr(random.randint(65,90))
          cap=cap+ch
                    
          d=str(random.randint(0,9))
          cap=cap+d
          ch=chr(random.randint(65,90))
          cap=cap+ch
          return cap

# this def take value entry(acn_no,password) and make button clickable
    def login_click():
        global uacn
        uacn=int(acn_entry.get())
        upass=pass_entry.get()
        urole=role_cb.get()

        if uacn==0 and upass=='admin' and urole=='Admin' :
            frm.destroy()            # this destroy back frame so that yor memory efficiency used in better manner.
            welcome_admin_screen()

        if captcha_entry.get()!=cap:
                  messagebox.showerror("login","Invalid captcha")
                  return
        elif urole=='User':
            con_obj=sqlite3.connect(database='bank.sqlite')
            cur_obj=con_obj.cursor()
            cur_obj.execute('select * from users where users_acno=? and users_pass=?',(uacn,upass))
            tup=cur_obj.fetchone()
            if tup==None:
                  messagebox.showerror("login","Invalid ACN/Pass")
            else:
                  global uname
                  uname=tup[2]
                  frm.destroy()
                  welcome_user_screen()
        else:
            messagebox.showerror('login','Invalid Role')            


    def reset():
          acn_entry.delete(0,"end")
          pass_entry.delete(0,"end")
          acn_entry.focus()




    acn_label=Label(frm,font=('arial',20,"bold"),bg="pink",text="ACN")
    acn_label.place(relx=.3,rely=.1)

    acn_entry=Entry(frm,font=('arial',20,"bold"),bd=2)
    acn_entry.place(relx=.35,rely=.1)
    acn_entry.focus()
    
    pass_label=Label(frm,font=('arial',20,"bold"),bg="pink",text="Pass")
    pass_label.place(relx=.3,rely=.2)

    pass_entry=Entry(frm,font=('arial',20,"bold"),bd=2,show='*')
    pass_entry.place(relx=.35,rely=.2)

    role_label=Label(frm,font=('arial',20,"bold"),bg="pink",text="Role")
    role_label.place(relx=.3,rely=.3)

    role_cb=Combobox(frm,font=('arial',20,"bold"),values=['User',"Admin"])
    role_cb.current(0)
    role_cb.place(relx=.35,rely=.3,width=308)

    gen_captcha_label=Label(frm,font=('arial',20,"bold"),bg="white",fg='green',text=generate_captcha())
    gen_captcha_label.place(relx=.4,rely=.45)

    captcha_label=Label(frm,font=('arial',20,"bold"),bg="pink",text="Captcha")
    captcha_label.place(relx=.3,rely=.55)
    
    captcha_entry=Entry(frm,font=('arial',20,"bold"),bd=2,show='*')
    captcha_entry.place(relx=.38,rely=.55,width=250)

    login_btn=Button(frm,width=6,text="login",font=('arial',18,"bold"),bg='powder blue',bd=2,command=login_click)
    login_btn.place(relx=.36,rely=.7)

    reset_btn=Button(frm,command=reset,width=6,text="Reset",font=('arial',18,"bold"),bg='powder blue',bd=2)
    reset_btn.place(relx=.45,rely=.7)

    forgot_pass_btn=Button(frm,width=18,text="forgot password",font=('arial',18,"bold"),bg='powder blue',bd=2,command=forgot_password_screen)
    forgot_pass_btn.place(relx=.35,rely=.8)




def welcome_admin_screen():
    frm=Frame(win,highlightbackground="black",highlightthickness=2)
    frm.configure(bg="pink")
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)
    
    def logout_click():
        resp=messagebox.askyesno('logout','Do you want to logout ')
        if resp:          # if resp=True
            frm.destroy()
            main_screen()

    def create_click():
            ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
            ifrm.configure(bg="white")
            ifrm.place(relx=.24,rely=.1,relwidth=.6,relheight=.75)


            def open_acn():
                  uname=name_entry.get()
                  umob=mob_entry.get()
                  uemail=email_entry.get()
                  uadhar=adhar_entry.get()
                  ubal=0
                  upass=str(random.randint(100000,999999))

                  if len(uname)==0 or len(umob)==0 or len(uemail)==0 or len(uadhar)==0:
                        messagebox.showerror("create",'Empty fields are not allowed')
                        return
                  
                  
                  if not re.fullmatch('[a-zA-Z ]+',uname):
                        messagebox.showerror("create","kindly enter valid name")
                        return

                  
                  
                  if not re.fullmatch('[6-9][0-9]{9}',umob):
                        messagebox.showerror("create","kindly enter valid mob no")
                        return
                  
                  
                  if not re.fullmatch('[a-z0-9_.]+@[a-z]+[.][a-z]+',uemail):
                        messagebox.showerror("create","kindly enter valid email")
                        return
                  
                  
                  if not re.fullmatch('[0-9]{12}',uadhar):
                        messagebox.showerror("create","kindly enter valid uadhar")
                        return

                  con_obj=sqlite3.connect(database='bank.sqlite')
                  cur_obj=con_obj.cursor()
                  cur_obj.execute('insert into users(users_pass,users_name,users_mob,users_email,users_bal,users_adhar,users_opendate) values(?,?,?,?,?,?,?)',(upass,uname,umob,uemail,ubal,uadhar,current_date))
                  con_obj.commit()
                  con_obj.close()
                  
                  
                  con_obj=sqlite3.connect(database='bank.sqlite')
                  cur_obj=con_obj.cursor()
                  cur_obj.execute('select max(users_acno) from users')
                  tup=cur_obj.fetchone()
                  uacn=tup[0]
                  con_obj.close()

                  try:
                        gmail_con=gmail.GMail('rkranjan6677@gmail.com','cfes vdxo gznb dsln')
                        umsg=f'''Hello,{uname}
                                welcome to ABC Bank
                                your ACN is: {uacn}
                                Your Pass is: {upass}
                                kindly change your password when you login first time

                                Thanks..
                        '''
                        msg=gmail.Message(to=uemail,subject='Account Opened',text=umsg)
                        gmail_con.send(msg)
                        messagebox.showinfo('open acn','account created and kindly check your email for acn/pass')
                  except:
                        messagebox.showerror('open acn','something went wrong')      






            title_ifrm=Label(ifrm,text="Create User Screen",font=("arial",20,"bold"),bg="orange",fg="blue")
            title_ifrm.pack()    

            name_label=Label(ifrm,text="Name",font=("arial",20,"bold"),bg="white",fg="blue")
            name_label.place(relx=.1,rely=.13)    
            
            name_entry=Entry(ifrm,font=("arial",10),bd=3)
            name_entry.place(relx=.1,rely=.2,relwidth=.25,relheight=.1)  

            mob_label=Label(ifrm,text="Mob",font=("arial",20,"bold"),bg="white",fg="blue")
            mob_label.place(relx=.1,rely=.4)    
            
            mob_entry=Entry(ifrm,font=("arial",10),bd=3)
            mob_entry.place(relx=.1,rely=.47,relwidth=.25,relheight=.1) 

            email_label=Label(ifrm,text="Email",font=("arial",20,"bold"),bg="white",fg="blue")
            email_label.place(relx=.5,rely=.13)    
            
            email_entry=Entry(ifrm,font=("arial",10),bd=3)
            email_entry.place(relx=.5,rely=.2,relwidth=.25,relheight=.1) 

            adhar_label=Label(ifrm,text="Adhar",font=("arial",20,"bold"),bg="white",fg="blue")
            adhar_label.place(relx=.5,rely=.4)    
            
            adhar_entry=Entry(ifrm,font=("arial",10),bd=3)
            adhar_entry.place(relx=.5,rely=.47,relwidth=.25,relheight=.1) 

            open_btn=Button(ifrm,command=open_acn,text="Open acn",font=("arial",16,"bold"),bg="powder blue",bd=2)
            open_btn.place(relx=.2,rely=.7)

            reset_btn=Button(ifrm,text="Reset",font=("arial",16,"bold"),bg="powder blue",bd=2)
            reset_btn.place(relx=.4,rely=.7)


    def view_click():
            ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
            ifrm.configure(bg="white")
            ifrm.place(relx=.24,rely=.1,relwidth=.6,relheight=.75)

            title_ifrm=Label(ifrm,text="View User Screen",font=("arial",20,"bold"),bg="orange",fg="blue")
            title_ifrm.pack()

            frame=Frame(ifrm)
            frame.place(relx=.1,rely=.1,relwidth=.7)

            data={}
            i=1
            con_obj=sqlite3.connect(database='bank.sqlite')
            cur_obj=con_obj.cursor()
            cur_obj.execute("select * from users")

            for tup in cur_obj:
                  data[f"{i}"]={"Acno":tup[0],"Balance":tup[5],"Adhar":tup[6],"Opendate":tup[7],'Email':tup[4],"Mob":[3]}  
                  i+=1

            con_obj.close()  

            model=TableModel()
            model.importDict(data)

            table=TableCanvas(frame,model=model,editable=True)
            table.show()      

            

    def delete_click():
            ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
            ifrm.configure(bg="white")
            ifrm.place(relx=.24,rely=.1,relwidth=.6,relheight=.75)

            title_ifrm=Label(ifrm,text="Delete User Screen",font=("arial",20,"bold"),bg="orange",fg="blue")
            title_ifrm.pack() 

            def delete_db():
                  uacn=acn_entry.get()
                  con_obj=sqlite3.connect(database="bank.sqlite") 
                  cur_obj=con_obj.cursor()
                  cur_obj.execute("delete from users where users_acno=?",(uacn,))
                  cur_obj.execute("delete from txn where txn_acno=?",(uacn,))
                  con_obj.commit()
                  con_obj.close()
                  messagebox.showinfo("delete",f"User with Acn {uacn} deleted")



            acn_label=Label(ifrm,text="Account Number",font=("arial",20,"bold"),bg="white",fg="blue")
            acn_label.place(relx=.15,rely=.4)  

            acn_entry=Entry(ifrm,text="Email",font=("arial",20,"bold"),bg="white",fg="blue")
            acn_entry.place(relx=.45,rely=.4)
            acn_entry.focus()   

            delete_btn=Button(ifrm,command=delete_db,text="Delete",font=("arial",16,"bold"),bg="powder blue",bd=2)
            delete_btn.place(relx=.35,rely=.7)    
                        
            reset_btn=Button(ifrm,text="Reset",font=("arial",16,"bold"),bg="powder blue",bd=2)
            reset_btn.place(relx=.5,rely=.7)
                      
                

    wel_label=Label(frm,font=("arial",20,"bold"),bg="white",text=f"Welcome Admin",fg="blue")
    wel_label.place()
    
    logout_btn=Button(frm,command=logout_click,width=6,text="logout",font=("arial",20,'bold'),bg="yellow")
    logout_btn.place(relx=.9,rely=0)

    create_user_btn=Button(frm,text="create user",command=create_click,width=15,font=("arial",20,"bold"),bg="green",bd=2)
    create_user_btn.place(relx=0,rely=.15)

    view_user_btn=Button(frm,command=view_click,text="view user",width=15,font=("arial",20,"bold"),bg="powder blue",bd=2)
    view_user_btn.place(relx=0,rely=.3)

    delete_user_btn=Button(frm,command=delete_click,text="delete user",width=15,font=("arial",20,"bold"),bg="red",bd=2,fg="white")
    delete_user_btn.place(relx=0,rely=.45)







def forgot_password_screen():
    frm=Frame(win,highlightbackground="black",highlightthickness=5)
    frm.configure(bg="pink")
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)

    def back_click():
        frm.destroy()
        main_screen()


    def get_password():
          uacn=acn_entry.get()
          umob=mob_entry.get()
          uemail=email_entry.get()


          con_obj=sqlite3.connect(database='bank.sqlite')
          cur_obj=con_obj.cursor()
          cur_obj.execute('select users_name,users_pass from users where users_acno=? and users_mob=? and users_email=?',(uacn,umob,uemail))
          tup=cur_obj.fetchone()
          con_obj.close()
          if tup==None:
                messagebox.showerror("forgot password",'invalid details')
          else:                
               try:
                  gmail_con=gmail.GMail('rkranjan6677@gmail.com','cfes vdxo gznb dsln')
                  umsg=f'''Hello,{tup[0]}
                           welcome to ABC Bank
                           Your Pass is: {tup[1]}
                        
                           Thanks..
                        '''
                  msg=gmail.Message(to=uemail,subject='password recovery',text=umsg)
                  gmail_con.send(msg)
                  messagebox.showinfo('forgot password','kindly check your mail for pass')
               except:
                   messagebox.showerror('forgot password','something went wrong')      


      


    
    back_btn=Button(frm,command=back_click,width=6,text="back",font=("arial",20,'bold'),bg="yellow")
    back_btn.place(relx=0,rely=0)

    acn_label=Label(frm,font=('arial',20,"bold"),bg="pink",text="ACN")
    acn_label.place(relx=.3,rely=.1)

    acn_entry=Entry(frm,font=('arial',20,"bold"),bd=2)
    acn_entry.place(relx=.36,rely=.1)
    acn_entry.focus()
    
    email_label=Label(frm,font=('arial',20,"bold"),bg="pink",text="Email")
    email_label.place(relx=.3,rely=.2)

    email_entry=Entry(frm,font=('arial',20,"bold"),bd=2,show='*')
    email_entry.place(relx=.36,rely=.2)

    mob_label=Label(frm,font=('arial',20,"bold"),bg="pink",text="Mob")
    mob_label.place(relx=.3,rely=.3)

    mob_entry=Entry(frm,font=('arial',20,"bold"),bd=2,show='*')
    mob_entry.place(relx=.36,rely=.3)

    submit_btn=Button(frm,command=get_password,text="submit",font=("arial",15,"bold"),bg="powder blue",bd=2)
    submit_btn.place(relx=.36,rely=.4)



def welcome_user_screen():
    frm=Frame(win,highlightbackground="black",highlightthickness=2)
    frm.configure(bg="pink")
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)
    
    def logout_click():
        resp=messagebox.askyesno('logout','Do you want to logout ')
        if resp:          # if resp=True
            frm.destroy()
            main_screen()

    def check_click():
            ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
            ifrm.configure(bg="white")
            ifrm.place(relx=.24,rely=.1,relwidth=.6,relheight=.85)

            title_ifrm=Label(ifrm,text="check balance screen",font=("arial",20,"bold"),bg="orange",fg="blue")
            title_ifrm.pack() 

            con_obj=sqlite3.connect(database='bank.sqlite')
            cur_obj=con_obj.cursor()
            cur_obj.execute("select users_name,users_acno,users_bal,users_opendate,users_adhar from users where users_acno=?",(uacn,))
            tup=cur_obj.fetchone()
            con_obj.close()

            lbl_bal=Label(ifrm,text=f'Available Balance: {tup[2]}',font=('arial',17,"bold"),bg="white",fg='blue')
            lbl_bal.place(relx=.2,rely=.4)

            lbl_name=Label(ifrm,text=f'Bank Holder Name: {tup[0]}',font=('arial',17,"bold"),bg="white",fg='blue')
            lbl_name.place(relx=.2,rely=.2)

            lbl_acno=Label(ifrm,text=f'Account Number: \t{tup[1]}',font=('arial',17,"bold"),bg="white",fg='blue')
            lbl_acno.place(relx=.2,rely=.3)

            lbl_adhar=Label(ifrm,text=f'Adhar Number:\t{tup[4]}',font=('arial',17,"bold"),bg="white",fg='blue')
            lbl_adhar.place(relx=.2,rely=.5)

            lbl_opendate=Label(ifrm,text=f'Account Opening Date:\t{tup[3]}',font=('arial',17,"bold"),bg="white",fg='blue')
            lbl_opendate.place(relx=.2,rely=.6)

    def update_click():
            ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
            ifrm.configure(bg="white")
            ifrm.place(relx=.24,rely=.1,relwidth=.6,relheight=.85)

            title_ifrm=Label(ifrm,text="update details screen",font=("arial",20,"bold"),bg="orange",fg="blue")
            title_ifrm.pack() 


            def update_details():
                  uname=name_entry.get()
                  upass=pass_entry.get()
                  umob=mob_entry.get()
                  uemail=email_entry.get()

                  con_obj=sqlite3.connect(database='bank.sqlite')
                  cur_obj=con_obj.cursor()
                  cur_obj.execute('update users set users_name=?,users_pass=?,users_mob=?,users_email=? where users_acno=?',(uname,upass,umob,uemail,uacn))
                  con_obj.commit()
                  con_obj.close()
                  messagebox.showinfo('update','details updated')


            con_obj=sqlite3.connect (database='bank.sqlite')
            cur_obj=con_obj.cursor()
            cur_obj.execute('select * from users where users_acno=?',(uacn,))
            tup=cur_obj.fetchone()
            con_obj.close()
            
            name_label=Label(ifrm,text="Name",font=("arial",20,"bold"),bg="white",fg="blue")
            name_label.place(relx=.1,rely=.13)    
            
            name_entry=Entry(ifrm,font=("arial",10),bd=3)
            name_entry.place(relx=.1,rely=.2,relwidth=.3,relheight=.1)  
            name_entry.insert(0,tup[2])

            mob_label=Label(ifrm,text="Mob",font=("arial",20,"bold"),bg="white",fg="blue")
            mob_label.place(relx=.1,rely=.4)    
            
            mob_entry=Entry(ifrm,font=("arial",10),bd=3)
            mob_entry.place(relx=.1,rely=.47,relwidth=.3,relheight=.1) 
            mob_entry.insert(0,tup[3])

            email_label=Label(ifrm,text="Email",font=("arial",20,"bold"),bg="white",fg="blue")
            email_label.place(relx=.5,rely=.13)    
            
            email_entry=Entry(ifrm,font=("arial",10),bd=3)
            email_entry.place(relx=.5,rely=.2,relwidth=.3,relheight=.1) 
            email_entry.insert(0,tup[4])

            pass_label=Label(ifrm,text="Password",font=("arial",20,"bold"),bg="white",fg="blue")
            pass_label.place(relx=.5,rely=.4)    
            
            pass_entry=Entry(ifrm,font=("arial",10),bd=3)
            pass_entry.place(relx=.5,rely=.47,relwidth=.3,relheight=.1)
            pass_entry.insert(0,tup[1]) 

            update_btn=Button(ifrm,command=update_details,text="update",font=("arial",18,"bold"),bg="powder blue",bd=2)
            update_btn.place(relx=.66,rely=.7)

    def deposite_click():
            ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
            ifrm.configure(bg="white")
            ifrm.place(relx=.24,rely=.1,relwidth=.6,relheight=.85)

            title_ifrm=Label(ifrm,text="deposite balance screen",font=("arial",20,"bold"),bg="orange",fg="blue")
            title_ifrm.pack()  


            def deposite_db():
                  uamt=float(amt_entry.get())

                  con_obj=sqlite3.connect(database='bank.sqlite')
                  cur_obj=con_obj.cursor()
                  cur_obj.execute('select users_bal from users where users_acno=?',(uacn,))
                  ubal=cur_obj.fetchone()[0]
                  con_obj.close()
                  
                  con_obj=sqlite3.connect(database='bank.sqlite')
                  cur_obj=con_obj.cursor()
                  cur_obj.execute('update users set users_bal=users_bal+? where users_acno=?',(uamt,uacn))
                  con_obj.commit()
                  con_obj.close()
                 

                  con_obj=sqlite3.connect(database='bank.sqlite')
                  cur_obj=con_obj.cursor()
                  cur_obj.execute("insert into txn(txn_acno,txn_type,txn_date,txn_amt,txn_updatebal) values(?,?,?,?,?)",(uacn,"cr(+)",time.strftime('%d-%b-%Y %r'),uamt,ubal+uamt))
                  con_obj.commit()
                  con_obj.close()
                  

                  messagebox.showinfo("deposite",f"amount{uamt} deposited and updated bal {ubal+uamt}")                  

            amt_label=Label(ifrm,text="Amount",font=("arial",20,"bold"),bg="white",fg="blue")
            amt_label.place(relx=.25,rely=.4)    
            
            amt_entry=Entry(ifrm,font=("arial",10),bd=3)
            amt_entry.place(relx=.4,rely=.4,relwidth=.4,relheight=.1) 

            deposite_btn=Button(ifrm,command=deposite_db,text="deposite",font=("arial",18,"bold"),bg="powder blue",bd=2)
            deposite_btn.place(relx=.66,rely=.7)
 

    def withdraw_click():
            ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
            ifrm.configure(bg="white")
            ifrm.place(relx=.24,rely=.1,relwidth=.6,relheight=.85)

            title_ifrm=Label(ifrm,text="withdraw balance screen",font=("arial",20,"bold"),bg="orange",fg="blue")
            title_ifrm.pack() 

            def withdraw_db():
                  uamt=float(amt_entry.get())

                  con_obj=sqlite3.connect(database='bank.sqlite')
                  cur_obj=con_obj.cursor()
                  cur_obj.execute('select users_bal from users where users_acno=?',(uacn,))
                  ubal=cur_obj.fetchone()[0]
                  con_obj.close()

                  if ubal>=uamt:
                        con_obj=sqlite3.connect(database='bank.sqlite')
                        cur_obj=con_obj.cursor()
                        cur_obj.execute('update users set users_bal=users_bal-? where users_acno=?',(uamt,uacn))
                        con_obj.commit()
                        con_obj.close()
                        

                        con_obj=sqlite3.connect(database='bank.sqlite')
                        cur_obj=con_obj.cursor()
                        cur_obj.execute("insert into txn(txn_acno,txn_type,txn_date,txn_amt,txn_updatebal) values(?,?,?,?,?)",(uacn,"dep(-)",time.strftime('%d-%b-%y %r'),uamt,ubal+uamt))
                        con_obj.commit()
                        con_obj.close()
               
                                
                        messagebox.showinfo("Withdraw",f"amount{uamt} debiteted and updated bal {ubal-uamt}")                  
                  else:
                        messagebox.showerror("Withdraw",f"Insufficient Bal {ubal}")
                        

            amt_label=Label(ifrm,text="Amount",font=("arial",20,"bold"),bg="white",fg="blue")
            amt_label.place(relx=.25,rely=.4)    
            
            amt_entry=Entry(ifrm,font=("arial",10),bd=3)
            amt_entry.place(relx=.4,rely=.4,relwidth=.4,relheight=.1) 

            withdraw_btn=Button(ifrm,command=withdraw_db,text="withdraw",font=("arial",18,"bold"),bg="powder blue",bd=2)
            withdraw_btn.place(relx=.66,rely=.7)  

    def transfer_click():
            ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
            ifrm.configure(bg="white")
            ifrm.place(relx=.24,rely=.1,relwidth=.6,relheight=.85)

            title_ifrm=Label(ifrm,text="transfer balance screen",font=("arial",20,"bold"),bg="orange",fg="blue")
            title_ifrm.pack() 

            
            def transfer_db():
                  uamt=float(amt_entry.get())
                  toacn=to_entry.get()

                  con_obj=sqlite3.connect(database='bank.sqlite')
                  cur_obj=con_obj.cursor()
                  cur_obj.execute('select users_bal, users_email from users where users_acno=?',(uacn,))
                  tup=cur_obj.fetchone()
                  ubal=tup[0]
                  uemail=tup[1]
                  con_obj.close()

                  if ubal>=uamt:
                        otp=random.randint(1000,9999)
                        try:
                            gmail_con=gmail.GMail('rkranjan6677@gmail.com','cfes vdxo gznb dsln')
                            umsg=f'''Hello,{uname}
                                    welcome to ABC Bank
                                    your OTP is: {otp}
                                    
                                    Thanks..
                            '''
                            msg=gmail.Message(to=uemail,subject='this OTP {} is generated for transfering bal',text=umsg)
                            gmail_con.send(msg)
                            messagebox.showinfo('txn','we have send otp to your registered email')

                            otp_label=Label(ifrm,text="OTP",font=("arial",20,"bold"),bg="white",fg="blue")
                            otp_label.place(relx=.25,rely=.25)    
                            
                            otp_entry=Entry(ifrm,font=("arial",10),bd=3)
                            otp_entry.place(relx=.4,rely=.25,relwidth=.4,relheight=.1) 

                            uotp=simpledialog.askinteger("OTP","Enter OTP")
                            if otp==uotp:
                                con_obj=sqlite3.connect(database='bank.sqlite')
                                cur_obj=con_obj.cursor()
                                cur_obj.execute('select * from users where users_acno=?',(toacn,))
                                tup=cur_obj.fetchone()
                                con_obj.close()
                                
                                if tup[0]==None:
                                    messagebox.showerror("Transfer","To ACN does not exists")
                                
                                else:
                                    
                                    con_obj=sqlite3.connect(database='bank.sqlite')
                                    cur_obj=con_obj.cursor()
                                    cur_obj.execute('update users set users_bal=users_bal-? where users_acno=?',(uamt,uacn))
                                    cur_obj.execute('update users set users_bal=users_bal+? where users_acno=?',(uamt,toacn))
                                    con_obj.commit()
                                    con_obj.close()

                                    tobal=tup[5]
                                    
                                    con_obj=sqlite3.connect(database='bank.sqlite')
                                    cur_obj=con_obj.cursor()
                                    cur_obj.execute("insert into txn(txn_acno,txn_type,txn_date,txn_amt,txn_updatebal) values(?,?,?,?,?)",(uacn,"dep(-)",time.strftime('%d -  %b-%Y %r'),uamt,ubal-uamt))
                                    cur_obj.execute("insert into txn(txn_acno,txn_type,txn_date,txn_amt,txn_updatebal) values(?,?,?,?,?)",(toacn,"cr(+)",time.strftime('%d-%b-%Y %r'),uamt,tobal+uamt))
                                    con_obj.commit()
                                    con_obj.close()
                                            
                                    messagebox.showinfo("transfer",f"amount{uamt} transfered and updated bal {ubal-uamt}")  
                            else:
                                  messagebox.showerror("OTP",'Invalid OTP')          
                                        
                        except:
                            messagebox.showerror('open acn','something went wrong')      


                                        
                  else:
                        messagebox.showerror("transfer",f"Insufficient Bal {ubal}")
                        


            to_label=Label(ifrm,text="To ACN",font=("arial",20,"bold"),bg="white",fg="blue")
            to_label.place(relx=.25,rely=.25)    
            
            to_entry=Entry(ifrm,font=("arial",10),bd=3)
            to_entry.place(relx=.4,rely=.25,relwidth=.4,relheight=.1) 
 

            amt_label=Label(ifrm,text="Amount",font=("arial",20,"bold"),bg="white",fg="blue")
            amt_label.place(relx=.25,rely=.45)    
            
            amt_entry=Entry(ifrm,font=("arial",10),bd=3)
            amt_entry.place(relx=.4,rely=.45,relwidth=.4,relheight=.1) 

            transfer_btn=Button(ifrm,command=transfer_db,text="withdraw",font=("arial",18,"bold"),bg="powder blue",bd=2)
            transfer_btn.place(relx=.66,rely=.7)  
  
          
    def txn_click():
            ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
            ifrm.configure(bg="white")
            ifrm.place(relx=.24,rely=.1,relwidth=.6,relheight=.85)

            title_ifrm=Label(ifrm,text="transaction history screen",font=("arial",20,"bold"),bg="orange",fg="blue")
            title_ifrm.pack()  

            frame=Frame(ifrm)
            frame.place(relx=.1,rely=.1,relwidth=.7)

            data={}
            i=1
            con_obj=sqlite3.connect(database='bank.sqlite')
            cur_obj=con_obj.cursor()
            cur_obj.execute("select * from txn where txn_acno=?",(uacn,))

            for tup in cur_obj:
                  data[f"{i}"]={"Txn Id":tup[0], "Txn_Amt":tup[4],"Txn Date":tup[3],"Txn Type":tup[2],"Updated Bal":tup[5]}  
                  i+=1

            con_obj.close()  

            model=TableModel()
            model.importDict(data)

            table=TableCanvas(frame,model=model,editable=True)
            table.show()     
          
         
 

    
    wel_label=Label(frm,font=("arial",20,"bold"),text=f"Welcome {uname}",fg="blue")
    wel_label.place(relx=0,rely=0)
    
    logout_btn=Button(frm,command=logout_click,width=6,text="logout",font=("arial",20,'bold'),bg="yellow")
    logout_btn.place(relx=.9,rely=0)
    
    check_btn=Button(frm,text="check bal",command=check_click,width=15,font=("arial",20,"bold"),bg="green",bd=2)
    check_btn.place(relx=.001,rely=.15)

    update_btn=Button(frm,command=update_click,text="update details",width=15,font=("arial",20,"bold"),bg="yellow",bd=2)
    update_btn.place(relx=.001,rely=.3)

    deposite_btn=Button(frm,command=deposite_click,text="deposite",width=15,font=("arial",20,"bold"),bg="red",bd=2,fg="white")
    deposite_btn.place(relx=.001,rely=.45)
    
    withdraw_btn=Button(frm,command=withdraw_click,text="withdraw",width=15,font=("arial",20,"bold"),bg="orange",bd=2)
    withdraw_btn.place(relx=.001,rely=.6)

    transfer_btn=Button(frm,command=transfer_click,text="transfer",width=15,font=("arial",20,"bold"),bg="violet",bd=2)
    transfer_btn.place(relx=0.001,rely=.75)

    transaction_btn=Button(frm,command=txn_click,text="transaction his",width=15,font=("arial",20,"bold"),bg="teal",bd=2)
    transaction_btn.place(relx=0.001,rely=.9)
    




main_screen()
win.mainloop()
