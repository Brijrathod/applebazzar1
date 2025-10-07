from django.shortcuts import render,redirect
from django.db import connection
from django.contrib import messages
import os
from django.conf import settings

# Create your views here.

def index(request):
    with connection.cursor() as cursor:
        query = """
            ( SELECT * FROM product WHERE ptype = 'iPhone' ORDER BY id DESC LIMIT 3)
            UNION ALL
            ( SELECT * FROM product WHERE ptype = 'Watch' ORDER BY id DESC LIMIT 3);
        """
        cursor.execute(query)
        row=cursor.fetchall()
    return render(request,"index.html", {'product': row})
    
def login(request):
    if "username" in request.session:
        return redirect("index")
    if request.method=='POST':
        nm=request.POST.get('username')
        pas=request.POST.get('password')
        with connection.cursor() as cursor:
            query="select * from signup where username='"+ nm +"'and password='"+ pas +"'"
            cursor.execute(query)
            data=cursor.fetchone()
            
            if data:
                request.session["username"]= data[1]
                request.session.modified =True
                next_url=request.session.pop('next_url',None)
                messages.success(request,"Login Successfully..")
                return redirect(next_url if next_url else 'index')
            else:
                messages.success(request,"Login Failed..")
                return redirect("login")
            
    return render(request,"login.html")

def logout(request):
    if "username" in request.session:
        request.session.flush()
        messages.success(request,"Logout Successfully..")
        return redirect("login")

def contact(request):
    if request.method=='POST':
        nm=request.POST.get('username')
        em=request.POST.get('email')
        mo=request.POST.get('mnumber')
        mes=request.POST.get('message')
        with connection.cursor() as cursor:
            query="insert into contact (username,email,mobile,message) values (%s,%s,%s,%s)"
            cursor.execute(query,[nm,em,mo,mes])
            messages.success(request,"Added Data Successfully")
    return render(request,"contact.html")

def signup(request):
    if request.method=='POST':
        nm=request.POST.get('username')
        em=request.POST.get('email')
        pas=request.POST.get('password')
        with connection.cursor() as cursor:
            query="insert into signup (username,email,password) values (%s,%s,%s)"
            cursor.execute(query,[nm,em,pas])
            messages.success(request,"SignUp Successfully")
            return redirect("login")
    return render(request,"signup.html")

def about(request):
    return render(request,"about.html")

def card(request):
    useremail = request.session.get("username")
    with connection.cursor() as cursor:
        query="select * from card where username=%s"
        cursor.execute(query,[useremail])
        row=cursor.fetchall()
    return render(request,"addcard.html",{'item':row})  

def card_remove(request,id):
    with connection.cursor() as cursor:
        query="delete from card where id=%s"
        cursor.execute(query,[id])
        messages.success(request,"Product Remove Successfully..")
    return redirect("card")
 


def addcard(request,id):

    if "username" not in request.session:
        request.session['next_url']=request.get_full_path()
        return redirect("login")
    
    with connection.cursor() as cursor:
        query="select * from product where id=%s"
        cursor.execute(query,[id])
        productdata=cursor.fetchone()
        if productdata is None:
            return redirect("index")
        
        useremail = request.session.get("username")
        pid=productdata[0]
        ptype=productdata[1]
        pname=productdata[2]
        ramsize=productdata[3]
        storage=productdata[4]
        color=productdata[5]
        price=productdata[6]
        image=productdata[8]

        insert_query = "insert into card (pid,ptype,pname,ramsize,storage,color,price,image,username) values (%s,%s,%s,%s,%s,%s,%s,%s,%s)"
        cursor.execute(insert_query,[pid,ptype,pname,ramsize,storage,color,price,image,useremail])
        messages.success(request,"Product Adedd Successfully..")
        return redirect("card")
        
    return render(request,"addcard.html")

def checkout(request):
    useremail = request.session.get("username")

    datas = None
     
    with connection.cursor() as cur:
        cur.execute("SELECT * FROM address WHERE name = %s LIMIT 1", [useremail])
        datas = cur.fetchone()

    if request.method=='POST':
        nm=request.POST.get('username')
        mo=request.POST.get('mobile')
        ct=request.POST.get('city')
        st=request.POST.get('state')
        dst=request.POST.get('district')
        pin=request.POST.get('pincode')

        with connection.cursor() as cur:
            cur.execute("select * from  card where username=%s",[useremail])
            cart_items=cur.fetchall()
            if cart_items:
                for item in cart_items:
                    
                    pid=item[1]
                    ptype=item[2]
                    pname=item[3]
                    ramsize=item[4]
                    storage=item[5]
                    color=item[6]
                    price=item[7]
                    image=item[8]
                    # username=item[9]

                    query = "INSERT INTO `orders` (pid,ptype,pname,ramsize,storage,color,price,image,username) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"
                    cur.execute(query,[pid,ptype,pname,ramsize,storage,color,price,image,useremail])
                    cur.execute("delete from card where username=%s",[useremail])
                    messages.success(request,"your order succesfully placed...")
            if not datas:
                with connection.cursor() as cursor:
                    query="insert into address (name,mobile,city,state,district,pin) values (%s,%s,%s,%s,%s,%s)"
                    cursor.execute(query,[nm,mo,ct,st,dst,pin])
                    messages.success(request,"Order Successfully....!")
                    return redirect("card")
        
            else:
                return redirect("index")
    return render(request,"checkout.html", {'name':useremail, 'data':datas})

def product(request,id):
    with connection.cursor() as cursor:
        query="select * from product where id=%s"
        cursor.execute(query,[id])
        row=cursor.fetchone()
   
    return render(request,"product.html", {'pro':row})

def iphone(request):
    with connection.cursor() as cursor:
        cat="iphone"
        query="select * from product where ptype=%s ORDER BY id DESC"
        cursor.execute(query,[cat])
        row=cursor.fetchall()
    return render(request,"iphone.html", {'iphone':row})
def watch(request):
    with connection.cursor() as cursor:
        cat="watch"
        query="select * from product where ptype=%s ORDER BY id DESC"
        cursor.execute(query,[cat])
        row=cursor.fetchall()
    return render(request,"watch.html", {'watch':row})


# admin
def addproduct(request):
    if request.method =='POST':
        ptype=request.POST.get('ptype')
        pnm=request.POST.get('pname')
        rsize=request.POST.get('ram-size')
        storage=request.POST.get('storage')
        color=request.POST.get('color')
        price=request.POST.get('price')
        qut=request.POST.get('quantity')
        img=request.FILES.get('image')

        if img:
            img_path=os.path.join(settings.MEDIA_ROOT,"profile",img.name)
            os.makedirs(os.path.dirname(img_path),exist_ok=True)
            with open(img_path,"wb")as f:
                for chunk in img.chunks():
                    f.write(chunk)
            img_r_p="/myapp/static/image/profile/"+img.name
            with connection.cursor() as cursor:
                query="insert into product (ptype,pname,ramsize,storage,color,price,Quantity,image) values (%s,%s,%s,%s,%s,%s,%s,%s)"
                cursor.execute(query,[ptype,pnm,rsize,storage,color,price,qut,img_r_p])
                messages.success(request,"Product Adedd Successfully.")
    return render(request,"admin/addproduct.html")

def adminn(request):
    if "username" not in request.session:
        return redirect("adminlogin")
    return render(request,"admin/admin.html")

def adminlogin(request):
    if "username" in request.session:
        return redirect("adminn")
    
    if request.method == 'POST':
        nm=request.POST.get('username')
        pas=request.POST.get('password')
        
        with connection.cursor() as cursor:
             query="select * from admin where username=%s AND password=%s"
             cursor.execute(query,[nm,pas])
             data=cursor.fetchone()

             if data:
                 request.session["username"]= data[1]
                 messages.success(request,"Login Successfully..")
                 return redirect("adminn")
             else:
                 return redirect("adminlogin")
    return render(request,"admin/adminlogin.html")

def adminlogout(request):
    if "username" in request.session:
        request.session.flush()
        messages.success(request,"Logout Successfully..")
    return redirect("adminlogin")

def adminchange(request):
    with connection.cursor() as cursor:
        query="select * from admin"
        cursor.execute(query)
        row=cursor.fetchall()
    return render(request,"admin/adminchange.html",{'admin':row})

def adminupdate(request,id):
    if request.method=='POST':
        id=request.POST.get('id')
        nm=request.POST.get('username')
        em=request.POST.get('email')
        pas=request.POST.get('password') 
        with connection.cursor() as cursor:
            query="update admin set username=%s, emaill=%s, password=%s where id=%s"
            cursor.execute(query,[nm,em,pas,id])
            messages.success(request,"Update Successfully.")
            return redirect("adminchange")

    with connection.cursor() as cursor:
        query="select * from admin where id=%s"
        cursor.execute(query,[id])
        row=cursor.fetchone()
    return render(request,"admin/adminupdate.html",{'updadmin':row})

def dltadmin(request,id):
    with connection.cursor() as cursor:
        query="delete from admin where id=%s"
        cursor.execute(query,[id])
        messages.success(request,"Deleted Successfully.")
    return redirect("adminchange")

def addadmin(request):
    if request.method=='POST':
        nm=request.POST.get('username')
        em=request.POST.get('email')
        pas=request.POST.get('password')
        with connection.cursor() as cursor:
            query="insert into admin (username,emaill,password) values (%s,%s,%s)"
            cursor.execute(query,[nm,em,pas])
            messages.success(request,"Admin Adedd Successfully.")
    return render(request,"admin/addadmin.html")

def contactinfo(request):
    with connection.cursor() as cursor:
        query="select * from contact"
        cursor.execute(query)
        row=cursor.fetchall()
    return render(request,"admin/contactinfo.html",{'coninfo':row})

def dltconinfo(request,id):
    with connection.cursor() as cursor:
        query="delete from contact where id=%s"
        cursor.execute(query,[id])
        messages.success(request,"Deleted Successfully.")
    return redirect("contactinfo")

def updateproduct(request,id):
    if request.method=='POST':
        id=request.POST.get('id')
        protype=request.POST.get('ptype')
        pnm=request.POST.get('pname')
        rsize=request.POST.get('ram-size')
        storage=request.POST.get('storage')
        color=request.POST.get('color')
        price=request.POST.get('price')
        quantity=request.POST.get('quantity')
        img=request.FILES.get('image')

        if img:
            img_path=os.path.join(settings.MEDIA_ROOT,"profile",img.name)
            os.makedirs(os.path.dirname(img_path),exist_ok=True)
            with open(img_path,"wb")as f:
                for chunk in img.chunks():
                    f.write(chunk)
            img_r_p="/myapp/static/image/profile/"+img.name
            with connection.cursor() as cursor:
                query="update product set ptype=%s, pname=%s, ramsize=%s, storage=%s, color=%s, price=%s, Quantity=%s, image=%s where id=%s"
                cursor.execute(query,[protype,pnm,rsize,storage,color,price,quantity,img_r_p,id])
                messages.success(request,"Product Updated Successfully.")
                return redirect("productinfo")
            
        else:
            with connection.cursor() as cursor:
                query="update product set ptype=%s, pname=%s, ramsize=%s, storage=%s, color=%s, price=%s, Quantity=%s where id=%s"
                cursor.execute(query,[protype,pnm,rsize,storage,color,price,quantity,id])
                messages.success(request,"Product Updated Successfully.")
                return redirect("productinfo")

        
        
    with connection.cursor() as cursor:
        query="select * from product where id=%s"
        cursor.execute(query,[id])
        row=cursor.fetchone()
    return render(request,"admin/updateproduct.html",{'uppro':row})

def productinfo(request):
    with connection.cursor() as cursor:
        query="select * from product"
        cursor.execute(query)
        row=cursor.fetchall()
    return render(request,"admin/productinfo.html",{'proinfo':row})

def dltproduct(request,id):
    with connection.cursor() as cursor:
        query="delete from product where id=%s"
        cursor.execute(query,[id])
        messages.success(request,"Product Deleted Successfully.")
    return redirect("productinfo")

def watchupdate(request):
    return render(request,"admin/watchupdate.html")

def order(request):
    with connection.cursor() as cursor:
        query ="select * from orders"
        cursor.execute(query)
        row=cursor.fetchall()
    return render(request,"admin/order.html" ,{'data':row})

def ordaddres(request,name):
    with connection.cursor() as cursor:
        query="select * from address where name=%s"
        cursor.execute(query,[name])
        row=cursor.fetchone()
    return render(request,"admin/ordaddres.html", {'data':row})

