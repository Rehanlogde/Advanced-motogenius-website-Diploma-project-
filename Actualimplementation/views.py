from django.shortcuts import render, HttpResponse, redirect
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
import psycopg2 as sql
import smtplib
from chatterbot import ChatBot
import random
import pymysql as db
import json
import datetime
from email.mime.text import MIMEText
import hashlib

androidorios = 0

urlvar = "dashboard"
senderemail = 'rehan17641@gmail.com'
senderpassword = 'kmjdbcviwubmmnah'
connection = db.connect(host= "localhost", user= "root", passwd= "Rehanmysql.com", database="chatbotpraticedb", port=3306)

cursor = connection.cursor()
sqlconnection = db.connect(host= 'localhost', user= 'root', passwd= 'Rehanmysql.com', database='advancedmotogeniuswebsitedb', port= 3306)
mycursor = sqlconnection.cursor()

autocot = ChatBot("autocot", read_only = True)
def androidorioschecking(request) : 
    userdevice = request.META.get('HTTP_USER_AGENT').lower()
    
    return 'android' in userdevice or 'ios' in userdevice
class forwarding : 
    var = 'none'
    carname = 'none'
    def receving(self, variable) :
        self.var = variable
    def sending(self) : 
        return self.var
    def receivecarname(self, carname) : 
        self.carname = carname
    def sendingcarname(self) : 
        return self.carname
    
fors = forwarding()

class exchangingcolorvalueofbooking : 

    colorname = "none"
    price = "none"
    arrayofreturning = []
    def colorreceive(self, color, price) : 
        self.colorname = color
        self.price = price
        self.arrayofreturning.append(color)
        self.arrayofreturning.append(price)
        print(self.arrayofreturning)
    def colorforward(self) : 
        return self.arrayofreturning
    def removearray(self) : 
        self.arrayofreturning.clear()
objforbook = exchangingcolorvalueofbooking()

class Dynamicdetailsofwebpage :
    def __init__(self) :
        pass

    def retrievinghomepageinformation(self, sqlquery) :
        mycursor.execute(query = sqlquery)

        datafromdatabase = mycursor.fetchall()
        element00 = datafromdatabase[0][0]
        element01 = datafromdatabase[0][1]
        element10 = datafromdatabase[1][0]
        element11 = datafromdatabase[1][1]
        element20 = datafromdatabase[2][0]
        element21 = datafromdatabase[2][1]
        element30 = datafromdatabase[3][0]
        element31 = datafromdatabase[3][1]

        return  element00, element01, element10, element11, element20, element21,  element30, element31

    def bookingcontents(self, request, sqlquery):
        mycursor.execute(query=sqlquery)
        result =  mycursor.fetchall()
        vehiclearray = []

        for index,item in enumerate(result) : 
            vehiclearray.append(item[0])
        return vehiclearray

def homepage(request) : 
    
    if androidorioschecking(request): 
        
        userip = request.META.get('HTTP_X_FORWARDED_FOR')
        return HttpResponse(f"Androids are blocked ! your ip address : {userip}")
    else : 
        try : 
            dynamiccontents = Dynamicdetailsofwebpage()
            sqlquery = 'SELECT * FROM dynamiccontents'
            element00, element01,  element10, element11, element20, element21, element30, element31= dynamiccontents.retrievinghomepageinformation(sqlquery)
            extraparams = { 
                'vehicle1name' : element00,
                'vehicle1description' : element01,
                'vehicle2name' : element10,
                'vehicle2description' : element11,
                'vehicle3name' : element20,
                'vehicle3description' : element21,
                'vehicle4name' : element30,
                'vehicle4description' : element31,
            }


            return render(request, 'homepage.html', extraparams)
        except Exception as e : 

            return HttpResponse("<h1 align='center'>Server issue ! Nothing changed !</h1>")
        
def test_db_connection(request):
    try:
        connection = sql.connect(
            host="localhost",
            user="root",
            password="Rehanmysql.com",
            database="advancedmotogeniuswebsitedb",
            port= 3306
        )
        cursor = connection.cursor()
        cursor.execute("SELECT 1")
        cursor.close()
        connection.close()
        return HttpResponse("Database connection successful!")
    except Exception as e:
        return HttpResponse(f"Database connection failed !")
def showroom(request) : 

    return render(request, 'showroom.html')

def sustainabilitypage(request) : 

    return render(request, 'learnmore.html')

def loginuser(request) : 
    if androidorioschecking(request) :        
        userip = request.META.get('HTTP_X_FORWARDED_FOR')
        return HttpResponse(f"Androids are blocked ! your ip address : {userip}")
    
    else :
        try : 
            if request.user.is_authenticated :
            
                return redirect("/dashboard")
        
            else : 
                return render(request,"loginpage.html")
        except Exception as e : 
            return HttpResponse("Unable to provide login page")
    
def registration(request) : 
    if androidorioschecking(request) : 
        userip = request.META.get('HTTP_X_FORWARDED_FOR')
        return HttpResponse(f"Androids are blocked ! your ip address : {userip}")
    else :
        return render(request, 'registerpage.html') 
def registrationresult(request) : 

    try : 
        fullname = request.POST.get('userfullname', 'invalidinput')
        useremail = request.POST.get('useremail', 'invalidinput')
        userage = request.POST.get('userage', 'invalidinput')
        phonenumber = request.POST.get('userphonenumber', 'invalidinput')
        userpasswordinput = request.POST.get('userpassword', 'invalidinput')
        usernameinput = request.POST.get('username', 'invalidinput')
        password = request.POST.get('userpassword', 'invalidinput')

        userdetails = User.objects.create_user(username= usernameinput, password=userpasswordinput)
        userdetails.email = useremail

        sqlqueryinitial = "SELECT username from users"
        mycursor.execute(sqlqueryinitial)
        
        result = mycursor.fetchall()
        print(result)        
        if (len(result) !=0 ) :
            for item in result : 
                print("hyy")
                print(item)
                if usernameinput == item[0]: 
                    redirect("/registeration")
        
        sqlquery0 = "insert into users(username, age, userpassword, emailid, phonenumber, fullname) values(%s, %s, %s, %s, %s, %s);"
        mycursor.execute(sqlquery0,[usernameinput, userage, userpasswordinput, useremail, phonenumber,fullname])
        sqlconnection.commit()
        print("successfully inserted the user")
        server = smtplib.SMTP('smtp.gmail.com', 587)
        receiversemail = useremail
        msg = "You have successfully registered to the RECOB. We are hoping that you will be having a lot of new experiences and a good relation with your machine"
        msg = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
    <title>Email Notification</title>
</head>
<body style="font-family: Arial, sans-serif; background-color: #333333; margin: 0; padding: 20px;">
    <div style="text-align: center; margin-bottom: 20px;">
        <h1 style="margin: 0; color: #ffffff;">Recob</h1>
        <p style="margin: 5px 0; color: #ffffff;">Automotive Site</p>
        <hr style="border: 1px solid #555555; width: 80%;">
    </div>
    <div style="max-width: 500px; margin: auto; background-color: #666666; border-radius: 8px; padding: 20px;">
        <h2 style="margin-top: 0; color: #ffffff;">inside_heading</h2>
        <div style="color: #ffffff; margin-bottom: 20px;">
            inside_content
        </div>
    </div>
</body>
</html>
    """
        msgdict = {
            "inside_heading" : "Registered Successfully",
            "inside_content" : "You are finally registered to Recob ! Your data and identity is saved successfully"
        }
        for key, value in msgdict.items() : 
            if key in msg : 
                msg = msg.replace(key,value)

        finalmsgtosend = MIMEText(msg, "html")
        server.starttls()       
        server.login(senderemail, senderpassword)
        server.sendmail(senderemail, receiversemail, finalmsgtosend.as_string())
        return render(request, 'registrationresult.html')
    except Exception as e : 
        print(e)
        return HttpResponse(f"Unable to register")
    
def userdashboard(request) : 
    
    try : 
        if request.user.is_authenticated :
            
            username = request.user.username

            if request.user.is_superuser : 
                superuser = True
                query = "SELECT * from users where username= %s"
                mycursor.execute(query, (username,))
                result = mycursor.fetchall()

                query2 = "SELECT * from userssparepartsorders where username = %s"
                mycursor.execute(query2,(username,))
                result2 = mycursor.fetchall()

                orderresults = []
                for row in result2 : 
                    orderresults.append({
                            "orderid" : row[0],
                            "partname" : row[2],
                            "partprice" : row[3], 
                            "quantity" : row[4],
                            "currentdate" : row[5],
                            "deliverystatus" : row[6]
                        }) 
                query3 = "SELECT * FROM userssparepartsorders"
                mycursor.execute(query3)
                result3 = mycursor.fetchall()

                alluserorders = []
                for row in result3 : 
                    alluserorders.append({
                            "orderid" : row[0],
                            "username" : row[1],
                            "partname" : row[2],
                            "partprice" : row[3],
                            "quantity" : row[4] ,
                            "currentdate" : row[5],
                            "deliverystatus" : row[6]
                        })
                vehiclesnames = result[0][7]
                vehiclesnamestolist = json.loads(vehiclesnames)
                vehiclesfinalnames = ",  ".join(vehiclesnamestolist)
                extraparams = {
                            "username" : username,
                            "userage" : result[0][2],
                            "useremail" : result[0][4],
                            "userphonenumber" : result[0][5],
                            "userfullname" : result[0][6],
                            "vehiclenames" : vehiclesfinalnames,
                            "orderdetails" : orderresults,
                            "alluserorderdetails" : alluserorders,
                            "superuser" : superuser
                        }
                return render(request, 'userdashboard.html', extraparams)
            else :

                        query = "SELECT * from users where username= %s"
                        mycursor.execute(query, (username,))
                        result = mycursor.fetchall()
                        print("resylt")
                        print(result)
                        query2 = "SELECT * from userssparepartsorders where username = %s"
                        mycursor.execute(query2,(username,))
                        result2 = mycursor.fetchall()
                        print("order selected")
                        orderresults = []
                        for row in result2 : 
                            orderresults.append({
                                        "orderid" : row[0],
                                        "partname" : row[2],
                                        "partprice" : row[3], 
                                        "quantity" : row[4],
                                        "currentdate" : row[5],
                                        "deliverystatus" : row[6]
                                    }) 
                        vehiclesnames = result[0][7]
                        print("got result")
                        if vehiclesnames is not None : 
                            vehiclesnamestolist =[]
                            vehiclesnamestolist = json.loads(vehiclesnames)
                            print("joinining")
                            vehiclesfinalnames = ",  ".join(vehiclesnamestolist)
                            print("vehicles u own")
                            print(vehiclesfinalnames)
                        else : 
                            vehiclesfinalnames = None
                        extraparams = {
                                        "username" : username,
                                        "userage" : result[0][2],
                                        "useremail" : result[0][4],
                                        "userphonenumber" : result[0][5],
                                        "userfullname" : result[0][6],
                                        "orderdetails" : orderresults,
                                        'vehiclenames' : vehiclesfinalnames 
                                    }
                        return render(request, 'userdashboard.html', extraparams)
            
        else : 
            username = request.POST.get("username")
            userpassword = request.POST.get('password', "invalidinput")
            hasheduserpassword = hashlib.sha256(userpassword.encode()).hexdigest()
            print(hasheduserpassword)
            user = authenticate(username = username, password = userpassword)
            print(user)

            if user is not None: 
                login(request,user) 
                if request.user.is_superuser : 
                        superuser = True
                        query = "SELECT * from users where username= %s"
                        mycursor.execute(query, (username,))
                        result = mycursor.fetchall()
                        print(result)
                        query2 = "SELECT * from userssparepartsorders where username = %s"
                        mycursor.execute(query2,(username,))
                        result2 = mycursor.fetchall()

                        orderresults = []
                        for row in result2 : 
                            orderresults.append({
                                    "orderid" : row[0],
                                    "partname" : row[2],
                                    "partprice" : row[3], 
                                    "quantity" : row[4],
                                    "currentdate" : row[5],
                                    "deliverystatus" : row[6]
                                }) 
                        query3 = "SELECT * FROM userssparepartsorders"
                        mycursor.execute(query3)
                        result3 = mycursor.fetchall()

                        alluserorders = []
                        for row in result3 : 
                            alluserorders.append({
                                    "orderid" : row[0],
                                    "username" : row[1],
                                    "partname" : row[2],
                                    "partprice" : row[3],
                                    "quantity" : row[4],
                                    "currentdate" : row[5],
                                    "deliverystatus" : row[6]
                                })
                        vehiclesnames = result[0][7]
                        vehiclesnamestolist = json.loads(vehiclesnames)
                        vehiclesfinalnames = ",  ".join(vehiclesnamestolist)
                        extraparams = {
                                    "username" : username,
                                    "userage" : result[0][2],
                                    "useremail" : result[0][4],
                                    "userphonenumber" : result[0][5],
                                    "userfullname" : result[0][6],
                                    "vehiclenames" : vehiclesfinalnames,
                                    "orderdetails" : orderresults,
                                    "alluserorderdetails" : alluserorders,
                                    "superuser" : superuser
                                }
                        return render(request, 'userdashboard.html', extraparams)
                else :
                        query = "SELECT * from users where username= %s"
                        mycursor.execute(query, (username,))
                        result = mycursor.fetchall()
                        print(result)
                        query2 = "SELECT * from userssparepartsorders where username = %s"
                        mycursor.execute(query2,(username,))
                        result2 = mycursor.fetchall()

                        orderresults = []
                        for row in result2 : 
                            orderresults.append({
                                        "orderid" : row[0],
                                        "partname" : row[2],
                                        "partprice" : row[3], 
                                        "quantity" : row[4],
                                        "currentdate" : row[5],
                                        "deliverystatus" : row[6]
                                    }) 
                        vehiclesnames = result[0][7]
                        if vehiclesnames is not None : 
                            vehiclesnamestolist =[]
                            vehiclesnamestolist = json.loads(vehiclesnames)
                            vehiclesfinalnames = ",  ".join(vehiclesnamestolist)
                            print(vehiclesfinalnames)
                        else : 
                            vehiclesfinalnames = None
                        extraparams = {
                                        "username" : username,
                                        "userage" : result[0][2],
                                        "useremail" : result[0][4],
                                        "userphonenumber" : result[0][5],
                                        "userfullname" : result[0][6],
                                        "orderdetails" : orderresults,
                                        'vehiclenames' : vehiclesfinalnames
                                    }
                        return render(request, 'userdashboard.html', extraparams)
                
            else : 
                
                return redirect('/login')
    except Exception as e : 
        print("Error reason : ", e)
        return HttpResponse("Unable to login !")
def booking(request) : 
    try :
        if request.user.is_authenticated : 

            print(request.user) 
            actualuser = request.user.username
            fors.receving(actualuser)
            
            button = request.GET.get('buttons', 'invalidbutton')
            
            dynamiccontent = Dynamicdetailsofwebpage()
            sqlquery = "SELECT fullvehiclename, price FROM VehicleDetails where urlcarname = %s"
            mycursor.execute(sqlquery, (button))
            result = mycursor.fetchall()
            fors.receivecarname(result[0][0])

            colorvalue = int(request.GET.get('color', 'invalidcoloroption'))
            colorname = None
            if colorvalue == 1 : 
                imgpathtype = "basicimgpath1"
                colorname = "Red"
            elif colorvalue == 2 : 
                imgpathtype = "basicimgpath2"
                colorname = "Black"
            elif colorvalue == 3 : 
                imgpathtype = "basicimgpath3"
                colorname = "White"
            elif colorvalue == 4 : 
                imgpathtype = "basicimgpath4"
                colorname = "Yellow"

            print(imgpathtype)
            query2 = f"SELECT {imgpathtype} FROM vehicleDetails WHERE urlcarname = %s"
            mycursor.execute(query2,(button,))
            result2 = mycursor.fetchall()
            imgpath = result2[0][0]
            print(imgpath)
            extraparams = {
                "name" : result[0][0],
                "price" : result[0][1],
                "imgpath" : imgpath,
            }
            objforbook.colorreceive(colorname, extraparams["price"])
            return render(request, 'booking.html', extraparams)
        else : 
            print(request.path) 
            return redirect("/login")
    except Exception as e : 
        return HttpResponse("Server issue ! Nothing changned !")    
def bookingsuccess(request) : 

    try : 
        actualuser = fors.sending() 
        print(actualuser)
        sqlquery = "SELECT emailid from users where username = %s"
        mycursor.execute(sqlquery,(actualuser,))
        result = mycursor.fetchall()
        carname = fors.sendingcarname();
        
        datetimeofbooking = datetime.datetime.now()
        query2 = """INSERT into uservehiclesbooking values (%s,%s,%s, 0);"""
        mycursor.execute(query2, (actualuser, carname, datetimeofbooking))
        sqlconnection.commit()
        print("booked successfully and inserted in uservehiclesbooking")
        receiversemail = result[0][0]
        colorname,price = objforbook.colorforward()
        objforbook.removearray()
        msg1 = f"Booking is done and following are the details of the vehicle that you have booked\n1. Name : {carname}\n2. Price : {price}\n3. Color : {colorname}"
        msg = """ 
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
    <title>Email Notification</title>
</head>
<body style="font-family: Arial, sans-serif; background-color: #333333; margin: 0; padding: 20px;">
    <div style="text-align: center; margin-bottom: 20px;">
        <h1 style="margin: 0; color: #ffffff;">Recob</h1>
        <p style="margin: 5px 0; color: #ffffff;">Automotive Site</p>
        <hr style="border: 1px solid #555555; width: 80%;">
    </div>
    <div style="max-width: 500px; margin: auto; background-color: #666666; border-radius: 8px; padding: 20px;">
        <h2 style="margin-top: 0; color: #ffffff;">inside_heading</h2>
        <div style="color: #ffffff; margin-bottom: 20px;">
            <h3>User details </h3>
            <div style = "font-size : 14px">
            <b>Carname</b> : actualcarname <br>
            <b>Price</b> : actualprice <br>
            <b>Color</b>: actualcolorname <br>
            </div>
        </div>
        <div style="text-align: center;">
            <a href="ok_link" style="background-color: #0073e6; color: #ffffff; text-decoration: none; padding: 12px 25px; border-radius: 4px; display: inline-block; margin-bottom: 10px;">
                OK
            </a>
            <br>
            <a href="complaint_link" style="background-color: #d32f2f; color: #ffffff; text-decoration: none; padding: 12px 25px; border-radius: 4px; display: inline-block;">
                Report Complaint
            </a>
        </div>
    </div>
</body>
</html>"""  

        
        dictionarytoreplacechars = {
                'inside_heading' : 'New vehicle is booked',
                'ok_link' : 'https://www.google.com',
                'complaint_link' : 'mhaslawheels.co.in/complaint',
                'actualcarname' :  carname,
                'actualprice' : str(price),
                'actualcolorname' : colorname,
            }
        for key, value in dictionarytoreplacechars.items(): 
                if key in msg : 
                   msg =  msg.replace(key, value)
                   
        finalmsg = MIMEText(msg, "html")
        finalmsg["Subject"] = "Booking Done"
        email = smtplib.SMTP('SMTP.gmail.com', 587)
        email.starttls()
        email.login(senderemail, senderpassword)
        email.sendmail(senderemail, receiversemail, finalmsg.as_string())
        email.quit()
        sqlconnection.commit()

        msg2 = """ 
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
    <title>Email Notification</title>
</head>
<body style="font-family: Arial, sans-serif; background-color: #333333; margin: 0; padding: 20px;">
    <div style="text-align: center; margin-bottom: 20px;">
        <h1 style="margin: 0; color: #ffffff;">Recob</h1>
        <p style="margin: 5px 0; color: #ffffff;">Automotive Site</p>
        <hr style="border: 1px solid #555555; width: 80%;">
    </div>
    <div style="max-width: 500px; margin: auto; background-color: #666666; border-radius: 8px; padding: 20px;">
        <h2 style="margin-top: 0; color: #ffffff;">inside_heading</h2>
        <div style="color: #ffffff; margin-bottom: 20px;">
            <h3>User details </h3>
            <div style = "font-size : 14px">
            <b>Username</b> : actualusername <br>
            <b>Email id </b> : emailid <br>
            <b>Carname</b> : actualcarname <br>
            <b>Price</b> : actualprice <br>
            <b>Color</b>: actualcolorname <br>
            </div>
        </div>
        <div style="text-align: center;">
            <a href="ok_link" style="background-color: #0073e6; color: #ffffff; text-decoration: none; padding: 12px 25px; border-radius: 4px; display: inline-block; margin-bottom: 10px;">
                OK
            </a>
            <br>
            <a href="complaint_link" style="background-color: #d32f2f; color: #ffffff; text-decoration: none; padding: 12px 25px; border-radius: 4px; display: inline-block;">
                Report Complaint
            </a>
        </div>
    </div>
</body>
</html>"""  

        
        dictionarytoreplacechars = {
                'inside_heading' : 'New vehicle is booked',
                'ok_link' : 'https://www.google.com',
                'complaint_link' : 'mhaslawheels.co.in/complaint',
                'actualusername' : request.user.username,
                'emailid' : receiversemail,
                'actualcarname' :  carname,
                'actualprice' : str(price),
                'actualcolorname' : colorname,
            }
        for key, value in dictionarytoreplacechars.items(): 
                if key in msg2 : 
                   msg2 =  msg2.replace(key, value)
                   
        finalmsg2 = MIMEText(msg2, "html")
        finalmsg2["Subject"] = "New vehicle booked"
        server =smtplib.SMTP('SMTP.gmail.com', 587)
        server.starttls()
        server.login(senderemail , senderpassword)
        server.sendmail(senderemail, 'rehan17641@gmail.com', finalmsg2.as_string())

        """ query6 = "SELECT vehicles from users where username = %s "
        mycursor.execute(query6, ('Adina@1910'))
        result1 = mycursor.fetchall() 
        print(result1[0][0])   
        vehiclesdetailes = json.loads(result[0][0])
        print(vehiclesdetailes)
        vehiclesdetailes.append(carname)
        print(vehiclesdetailes) """

        #bookingreflection
        return redirect('/showroom')

    except Exception as e : 
        print(e)
        return HttpResponse("Server issue ! Nothing changned !")

def loggingout(request) :

    try :
        logout(request)

        return redirect('/homepage')
    except Exception as e : 
        return HttpResponse("Server issue ! Nothing changned !")
    
def cardetaildynamicone(request)  :
    try : 
        global urlvar
        carnamefromurl = request.GET.get("carname")  
        query = "SELECT * FROM VehicleDetails where urlcarname = %s"
        mycursor.execute(query, (carnamefromurl,))
        result = mycursor.fetchall()
        extraparams ={
            "fullvehiclename" : result[0][3],
            "vehicledescription" : result[0][2],
            "engine" : result[0][5],
            "hp" : result[0][6],
            "speed" : result[0][7],
            "mph" : result[0][8],
            "transmission" : result[0][9],
            "fueleconomy" : result[0][10],
            "price" : result[0][11],
            "urlvehiclename" : carnamefromurl,
            "img1" : result[0][14],
            "img2" : result[0][15],
            "img3" : result[0][16],
            "img4" : result[0][17]
        } 
        print("hello")
        print(extraparams["urlvehiclename"])
        print(extraparams["img1"])
        print(extraparams["img2"])
        print(extraparams["img3"]) 
        print(extraparams["img4"])
        print("bye")
        urlvar = request.get_full_path()
        print(urlvar)
        return render(request,  "vehicledetailspage.html", extraparams)
    except Exception as e : 
        return HttpResponse("Server issue ! Nothing changned !")
def virtualassistance(request) : 

    return render(request, 'ai.html')

def sparepartsfinder(request) : 

    try : 
            
        query = "SELECT * FROM spareparts"
        mycursor.execute(query)
        result = mycursor.fetchall()

        extraparams = {
        "brand1part1name" : result[0][0],
        "brand1part1brand" : result[0][1],
        "brand1part1price" : result[0][2],
        "brand1part1numberofparts" : result[0][3],
        "brand1part1urlforimg" : result[0][4],
        "brand1part1actualpartname" : result[0][5],

        "brand1part2name" : result[1][0],
        "brand1part2brand" : result[1][1],
        "brand1part2price" : result[1][2],
        "brand1part2numberofparts" : result[1][3],
        "brand1part2urlforimg" : result[1][4],
        "brand1part2actualpartname" : result[1][5],

        "brand1part3name" : result[2][0],
        "brand1part3brand" : result[2][1],
        "brand1part3price" : result[2][2],
        "brand1part3numberofparts" : result[2][3],
        "brand1part3urlforimg" : result[2][4],
        "brand1part3actualpartname" : result[2][5],

        "brand1part4name" : result[3][0],
        "brand1part4brand" : result[3][1],
        "brand1part4price" : result[3][2],
        "brand1part4numberofparts" : result[3][3],
        "brand1part4urlforimg" : result[3][4],
        "brand1part4actualpartname" : result[3][5],

        "brand2part1name" : result[4][0],
        "brand2part1brand" : result[4][1],
        "brand2part1price" : result[4][2],
        "brand2part1numberofparts" : result[4][3],
        "brand2part1urlforimg" : result[4][4],
        "brand2part1actualpartname" : result[4][5],

        "brand2part2name" : result[5][0],
        "brand2part2brand" : result[5][1],
        "brand2part2price" : result[5][2],
        "brand2part2numberofparts" : result[5][3],
        "brand2part2urlforimg" : result[5][4],
        "brand2part2actualpartname" : result[5][5],

        "brand2part3name" : result[6][0],
        "brand2part3brand" : result[6][1],
        "brand2part3price" : result[6][2],
        "brand2part3numberofparts" : result[6][3],
        "brand2part3urlforimg" : result[6][4],
        "brand2part3actualpartname" : result[6][5],

        "brand2part4name" : result[7][0],
        "brand2part4brand" : result[7][1],
        "brand2part4price" : result[7][2],
        "brand2part4numberofparts" : result[7][3],
        "brand2part4urlforimg" : result[7][4],
        "brand2part4actualpartname" : result[7][5],

        "brand3part1name" : result[8][0],
        "brand3part1brand" : result[8][1],
        "brand3part1price" : result[8][2],
        "brand3part1numberofparts" : result[8][3],
        "brand3part1urlforimg" : result[8][4],
        "brand3part1actualpartname" : result[8][5],

        "brand3part2name" : result[9][0],
        "brand3part2brand" : result[9][1],
        "brand3part2price" : result[9][2],
        "brand3part2numberofparts" : result[9][3],
        "brand3part2urlforimg" : result[9][4],
        "brand3part2actualpartname" : result[9][5],

        "brand3part3name" : result[10][0],
        "brand3part3brand" : result[10][1],
        "brand3part3price" : result[10][2],
        "brand3part3numberofparts" : result[10][3],
        "brand3part3urlforimg" : result[10][4],
        "brand3part3actualpartname" : result[10][5],

        "brand3part4name" : result[11][0],
        "brand3part4brand" : result[11][1],
        "brand3part4price" : result[11][2],
        "brand3part4numberofparts" : result[11][3],
        "brand3part4urlforimg" : result[11][4],
        "brand3part4actualpartname" : result[11][5],

        "brand4part1name" : result[12][0],
        "brand4part1brand" : result[12][1],
        "brand4part1price" : result[12][2],
        "brand4part1numberofparts" : result[12][3],
        "brand4part1urlforimg" : result[12][4],
        "brand4part1actualpartname" : result[12][5],

        "brand4part2name" : result[13][0],
        "brand4part2brand" : result[13][1],
        "brand4part2price" : result[13][2],
        "brand4part2numberofparts" : result[13][3],
        "brand4part2urlforimg" : result[13][4],
        "brand4part2actualpartname" : result[13][5],

        "brand4part3name" : result[14][0],
        "brand4part3brand" : result[14][1],
        "brand4part3price" : result[14][2],
        "brand4part3numberofparts" : result[14][3],
        "brand4part3urlforimg" : result[14][4],
        "brand4part3actualpartname" : result[14][5],

        "brand4part4name" : result[15][0],
        "brand4part4brand" : result[15][1],
        "brand4part4price" : result[15][2],
        "brand4part4numberofparts" : result[15][3],
        "brand4part4urlforimg" : result[15][4],
        "brand4part4actualpartname" : result[15][5],
        
        "brand5part1name" : result[16][0],
        "brand5part1brand" : result[16][1],
        "brand5part1price" : result[16][2],
        "brand5part1numberofparts" : result[16][3],
        "brand5part1urlforimg" : result[16][4],
        "brand5part1actualpartname" : result[16][5],

        "brand5part2name" : result[17][0],
        "brand5part2brand" : result[17][1],
        "brand5part2price" : result[17][2],
        "brand5part2numberofparts" : result[17][3],
        "brand5part2urlforimg" : result[17][4],
        "brand5part2actualpartname" : result[17][5],
        
        "brand5part3name" : result[18][0],
        "brand5part3brand" : result[18][1],
        "brand5part3price" : result[18][2],
        "brand5part3numberofparts" : result[18][3],
        "brand5part3urlforimg" : result[18][4],
        "brand5part3actualpartname" : result[18][5],

        "brand5part4name" : result[19][0],
        "brand5part4brand" : result[19][1],
        "brand5part4price" : result[19][2],
        "brand5part4numberofparts" : result[19][3],
        "brand5part4urlforimg" : result[19][4],
        "brand5part4actualpartname" : result[19][5],


        "brand6part1name" : result[20][0],
        "brand6part1brand" : result[20][1],
        "brand6part1price" : result[20][2],
        "brand6part1numberofparts" : result[20][3],
        "brand6part1urlforimg" : result[20][4],
        "brand6part1actualpartname" : result[20][5],

        "brand6part2name" : result[21][0],
        "brand6part2brand" : result[21][1],
        "brand6part2price" : result[21][2],
        "brand6part2numberofparts" : result[21][3],
        "brand6part2urlforimg" : result[21][4],
        "brand6part2actualpartname" : result[21][5],

        "brand6part3name" : result[22][0],
        "brand6part3brand" : result[22][1],
        "brand6part3price" : result[22][2],
        "brand6part3numberofparts" : result[22][3],
        "brand6part3urlforimg" : result[22][4],
        "brand6part3actualpartname" : result[22][5],

        "brand6part4name" : result[23][0],
        "brand6part4brand" : result[23][1],
        "brand6part4price" : result[23][2],
        "brand6part4numberofparts" : result[23][3],
        "brand6part4urlforimg" : result[23][4],
        "brand6part4actualpartname" : result[23][5],

        "brand7part1name" : result[24][0],
        "brand7part1brand" : result[24][1],
        "brand7part1price" : result[24][2],
        "brand7part1numberofparts" : result[24][3],
        "brand7part1urlforimg" : result[24][4],
        "brand7part1actualpartname" : result[24][5],

        "brand7part2name" : result[25][0],
        "brand7part2brand" : result[25][1],
        "brand7part2price" : result[25][2],
        "brand7part2numberofparts" : result[25][3],
        "brand7part2urlforimg" : result[25][4],
        "brand7part2actualpartname" : result[25][5],

        "brand7part3name" : result[26][0],
        "brand7part3brand" : result[26][1],
        "brand7part3price" : result[26][2],
        "brand7part3numberofparts" : result[26][3],
        "brand7part3urlforimg" : result[26][4],
        "brand7part3actualpartname" : result[26][5],


        "brand7part4name" : result[27][0],
        "brand7part4brand" : result[27][1],
        "brand7part4price" : result[27][2],
        "brand7part4numberofparts" : result[27][3],
        "brand7part4urlforimg" : result[27][4],
        "brand7part4actualpartname" : result[27][5],

        "brand8part1name" : result[28][0],
        "brand8part1brand" : result[28][1],
        "brand8part1price" : result[28][2],
        "brand8part1numberofparts" : result[28][3],
        "brand8part1urlforimg" : result[28][4],
        "brand8part1actualpartname" : result[28][5],

        "brand8part2name" : result[29][0],
        "brand8part2brand" : result[29][1],
        "brand8part2price" : result[29][2],
        "brand8part2numberofparts" : result[29][3],
        "brand8part2urlforimg" : result[29][4],
        "brand8part2actualpartname" : result[29][5],

        "brand8part3name" : result[30][0],
        "brand8part3brand" : result[30][1],
        "brand8part3price" : result[30][2],
        "brand8part3numberofparts" : result[30][3],
        "brand8part3urlforimg" : result[30][4],
        "brand8part3actualpartname" : result[30][5],

        "brand8part4name" : result[31][0],
        "brand8part4brand" : result[31][1],
        "brand8part4price" : result[31][2],
        "brand8part4numberofparts" : result[31][3],
        "brand8part4urlforimg" : result[31][4],
        "brand8part4actualpartname" : result[31][5]

        }
        return render(request, 'spareparts.html', extraparams)
    except Exception as e : 
        return HttpResponse("Server issue ! Nothing changned !")
def spfinderordering(request) : 
    try : 
        if request.user.is_authenticated : 
            partname = request.GET.get("partname")
            query = "SELECT * FROM spareparts where partname = %s"
            mycursor.execute(query,(partname))
            result = mycursor.fetchall()
            extraparams = {
                "partname" : result[0][0],
                "partprice" : result[0][2],
                "partstocks" : result[0][3],
                "partnameimgurl" : result[0][4],
                "actualpartname" : result[0][5] 
            }
            return render(request, "sparepartsorder.html", extraparams)
        else : 
            return redirect("/login")
    except Exception as e : 
        return HttpResponse("Server issue ! Nothing changned !")    
def ordersuccess(request) : 

    try : 
        username = request.user.username
        randomnumber= random.randint(0, 100000)
        orderid = f"{username}#{randomnumber}"
        ordername = request.GET.get("partname")
        orderprice = request.GET.get("partprice")
        quantity = request.GET.get("quantity")

        print("reached till here")
        if request.user.is_authenticated : 
            currentdate = datetime.datetime.now()
            print("Current date is : ", currentdate)
            deliveryinitalstatus = "ordered"
            query = """INSERT INTO userssparepartsorders values(%s,%s,%s,%s,%s,%s,%s)"""
            print("query executing")    
            mycursor.execute(query, (orderid, username, ordername,orderprice,quantity,currentdate, deliveryinitalstatus))
            query2 = """UPDATE spareparts set stockpieces = stockpieces-1 where partname = %s"""
            mycursor.execute(query2, (ordername,))
            sqlconnection.commit()

            print("Email starting")
            query3 = "SELECT emailid from users where username = %s"
            mycursor.execute(query3, (username,))
            result= mycursor.fetchall()
            print("Got result : ", result)
            receiversemail = result[0][0]
            server = smtplib.SMTP("SMTP.gmail.com", 587)
            msg = f"You have placed an order for \n1. Partname : {ordername}\n2. Price : {orderprice}\n3. Quantity : {quantity}\n4. Orderid (for tracking) : {orderid}"
            print("almost till finalmsg") 
            finalmsg = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
    <title>Email Notification</title>
</head>
<body style="font-family: Arial, sans-serif; background-color: #333333; margin: 0; padding: 20px;">
    <div style="text-align: center; margin-bottom: 20px;">
        <h1 style="margin: 0; color: #ffffff;">Recob</h1>
        <p style="margin: 5px 0; color: #ffffff;">Automotive Site</p>
        <hr style="border: 1px solid #555555; width: 80%;">
    </div>
    <div style="max-width: 500px; margin: auto; background-color: #666666; border-radius: 8px; padding: 20px;">
        <h2 style="margin-top: 0; color: #ffffff;">inside_heading</h2>
        <div style="color: #ffffff; margin-bottom: 20px;">
            <h3>User details </h3>
            <div style = "font-size : 14px">
            <b>Partname </b> : actualordername <br>
            <b>Price </b>: actualorderprice <br>
            <b>Quantity </b>: actualquantity <br>
            <b>Orderid (for tracking)</b> : actualorderid <br>
            </div>
        </div>
        <div style="text-align: center;">
            <a href="ok_link" style="background-color: #0073e6; color: #ffffff; text-decoration: none; padding: 12px 25px; border-radius: 4px; display: inline-block; margin-bottom: 10px;">
                OK
            </a>
            <br>
            <a href="complaint_link" style="background-color: #d32f2f; color: #ffffff; text-decoration: none; padding: 12px 25px; border-radius: 4px; display: inline-block;">
                Report Complaint
            </a>
        </div>
    </div>
</body>
</html>"""  
            dictionarytoreplacecharsinitial = {
                'inside_heading' : 'You have placed an order for',
                'ok_link' : 'https://www.google.com',
                'complaint_link' : 'www.mhaslawheels.co.in/complaint',
                'actualusername' : username,
                'actualordername' : ordername,
                'actualorderprice' : orderprice,
                'actualquantity' : quantity,
                'actualorderid' : orderid
            }
            for key, value in dictionarytoreplacecharsinitial.items(): 
                if key in finalmsg : 
                   finalmsg =  finalmsg.replace(key, value)

            finalmsginhtmlformatinitial = MIMEText(finalmsg, "html")
            finalmsginhtmlformatinitial["Subject"] = "Order placed"
            server.starttls()
            print("server started")
            server.login(senderemail, senderpassword)
            server.sendmail(senderemail, receiversemail, finalmsginhtmlformatinitial.as_string())
            print("mail sent")
            server.quit()

            msg2 = f"Subject : New order placed\n\nThe details for the spare part order is as follows : \n"
            finalmsg2 = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
    <title>Email Notification</title>
</head>
<body style="font-family: Arial, sans-serif; background-color: #333333; margin: 0; padding: 20px;">
    <div style="text-align: center; margin-bottom: 20px;">
        <h1 style="margin: 0; color: #ffffff;">Recob</h1>
        <p style="margin: 5px 0; color: #ffffff;">Automotive Site</p>
        <hr style="border: 1px solid #555555; width: 80%;">
    </div>
    <div style="max-width: 500px; margin: auto; background-color: #666666; border-radius: 8px; padding: 20px;">
        <h2 style="margin-top: 0; color: #ffffff;">inside_heading</h2>
        <div style="color: #ffffff; margin-bottom: 20px;">
            <h3>User details </h3>
            <div style = "font-size : 14px">
            <b>Username</b> : actualusername <br>
            <b>Partname </b> : actualordername <br>
            <b>Price </b>: actualorderprice <br>
            <b>Quantity </b>: actualquantity <br>
            <b>Orderid (for tracking)</b> : actualorderid <br>
            </div>
        </div>
        <div style="text-align: center;">
            <a href="ok_link" style="background-color: #0073e6; color: #ffffff; text-decoration: none; padding: 12px 25px; border-radius: 4px; display: inline-block; margin-bottom: 10px;">
                OK
            </a>
            <br>
            <a href="complaint_link" style="background-color: #d32f2f; color: #ffffff; text-decoration: none; padding: 12px 25px; border-radius: 4px; display: inline-block;">
                Report Complaint
            </a>
        </div>
    </div>
</body>
</html>"""  

            dictionarytoreplacechars = {
                'inside_heading' : 'New spare parts order placed',
                'ok_link' : 'https://www.google.com',
                'complaint_link' : 'mhaslawheels.co.in/complaint',
                'actualusername' : username,
                'actualordername' : ordername,
                'actualorderprice' : orderprice,
                'actualquantity' : quantity,
                'actualorderid' : orderid
            }
            count = 0 
            print(dictionarytoreplacechars.items())
            for key, value in dictionarytoreplacechars.items(): 
                if key in finalmsg2 : 
                   finalmsg2 =  finalmsg2.replace(key, value)

            finalmsginhtmlformat = MIMEText(finalmsg2, "html")
            finalmsginhtmlformat["Subject"] = "New order placed"
            server2 = smtplib.SMTP("SMTP.gmail.com", 587)
            server2.starttls()
            server2.login(senderemail, senderpassword)
            server2.sendmail(senderemail, "rehan17641@gmail.com", finalmsginhtmlformat.as_string())
            server2.quit()
            print("email sent successfully")
            return redirect("/")
        else: 
            return redirect("")
    except Exception as e : 
        print(e)
        return HttpResponse("Server issue ! Nothing changned !")
def chatbot(request) : 

    return render(request, "ai.html")

def chatbotresponse(request) : 
    try : 
        usermsg = request.GET.get("message")
        print("Starting the chat")
        while True :
            
            if request.session.get("budgetwaitingsession") : 
                carnames = []
                budget = usermsg
                query = """SELECT Name from vehiclesinfo where Price >= 0 AND Price <= %s"""
                mycursor.execute(query, (budget,))
                result = mycursor.fetchall()
                            
                for item in range(0, len(result)) : 
                    for item2 in range(0, len(result[item])) : 
                        carnames.append(result[item][item2])
                
                request.session["budgetwaitingsession"] = False
                
                if len(carnames) > 0 : 
                    replytext = f"Here are the car names under your budget : {carnames}"
                else : 
                    replytext = "No cars found under your budget. You need to increase your budget"
                
                return JsonResponse({"reply" : replytext})

            if request.session.get("specificationbasedsession") : 
                carname = usermsg
                query =  "SELECT Engine, HP,Speed,Acceleration,Transmission,FuelEconomy from VehicleDetails where fullvehiclename = %s"
                mycursor.execute(query, (carname,))
                result = mycursor.fetchall()
                specs = []
                for item in range(0, len(result[0])) : 
                    specs.append(result[0][item])

                if len(specs) > 0 : 
                    replytext = f"Here are the specifications for {carname} : \n {specs}"
                else : 
                    replytext =  "No such vehicle name found !!"
                
                request.session["specificationbasedsession"] = False
                return JsonResponse({"reply" : replytext})
            if request.session.get("appointmentbasedsession") : 
                date = usermsg
                username = request.user.username
                print(username)
                query = """insert into appointments(username, age, phonenumber,emailid) select username,age, phonenumber,emailid from users where username = %s"""
                mycursor.execute(query, (username,))
                print("inserted")
                query = """update appointments set bookedfordate = %s where username = %s"""
                mycursor.execute(query, (date,username))
                connection.commit()

                request.session["appointmentbasedsession"] = False
                replytext = f"Your appointment is successfully booked for the date : {date}"
                return JsonResponse({"reply" : replytext})
            
            if usermsg == "exit"  :
                break
            
            else : 
                botmsg = autocot.get_response(usermsg) 
                if botmsg.text == "turn to suggest" :
                    usermsg = "suggest"
                    botmsg.text = "need the programmer"

                if botmsg.text == "need the programmer" : 
                    if "specification" in usermsg or "specifications" in usermsg: 
                        request.session["specificationbasedsession"] = True
                        return JsonResponse({"reply" : "Enter the vehicle name you want the specifications about : "})

                    elif "suggest" in usermsg : 
                        if "car" in usermsg :
                        
                            request.session["budgetwaitingsession"] = True

                            return JsonResponse({"reply" : "Enter the budget under which you want the suggestion : "})
                        
                        elif "bike" in usermsg  : 
                            userbudget = input("Enter your budget : ")
                            #query = """SELECT Name from vehiclesinfo where Price >= 50000 AND Price <= %s and category = %s"""
                            query = """SELECT Name from vehiclesinfo where Price >= 50000 AND Price <= %s"""
                            mycursor.execute(query, (userbudget,))
                            result = mycursor.fetchall()
                            print(result)
                            for item in range(0, len(result)) : 
                                for item2 in range(0, len(result[item])) : 
                                    print(result[item][item2])
                        else :
                            vehiclecategory = input("Enter the vehicle category you want (ex : car, bike) : ")   
                            if "car" in vehiclecategory : 
                                userbudget = input("Enter your budget : ")
                            elif "bike" in vehiclecategory  : 
                                userbudget = input("Enter your budget : ")
                            else :
                                print("wrong page")
                    else :
                        print("something went wrong")
                elif botmsg.text == "need the database" : 
                        if "appointment" in usermsg : 
                            request.session["appointmentbasedsession"] = True
                            print("hey")
                            return JsonResponse({"reply" : "Enter the date when you want to book the appointment"})
                else: 

                    return JsonResponse({"reply" : botmsg.text})


            print("Chat exited !")
    except Exception as e : 
        return HttpResponse("Server issue ! Nothing changned !")
    
import csv
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
import google.generativeai as genai

def chatbotresponsefunc(request) : 
    
    genai.configure(api_key="AIzaSyCCv7rCcURUxVIp9LGccp98RDQ6FMRQ2YU")
    geminimodel = genai.GenerativeModel('gemini-1.5-flash')
    
    userinput = request.GET.get("message")
    csvdata = pd.read_csv("chatbot_training_data.csv")
    print(csvdata)
    model  = DecisionTreeClassifier()
    labelencoder = LabelEncoder()
    
    x = labelencoder.fit_transform(csvdata["UserInput"]).reshape(-1,1)
    y = csvdata["BotResponse"]

    model.fit(x,y)
    count = 0
    print("Trained model")

    special_chars = [
    '!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/',
    ':', ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', '_', '`', '{', '|', '}', '~'
]
    
    for index,rows in csvdata.iterrows() : 

        dataval = rows["UserInput"].split()
        for items in special_chars : 

            if items in userinput : 
                userinput = userinput.replace(items, ' ')

        userinput = userinput.lower()
        userval = userinput.split()
        print(userval)
        i = 0
        for words in userval :
            print(words)
            if i < len(dataval) and words == dataval[i] :
                print("YOOOOO")
                i+=1

            if i== len(dataval) : 

                encodevalue = labelencoder.transform([rows["UserInput"]])[0]
                prediction = model.predict([[encodevalue]])
                botmsg = prediction[0]
                botmsg = botmsg.replace("@", "<br>")
                return JsonResponse({"reply" :botmsg})
            
            else :
                count +=1
    if count == 55 :
        return JsonResponse({"reply" : "Sorry Iam cooked"})
def customization(request) : 

    try : 
        carname = request.GET.get("urlcarname")
        
        query = """SELECT viewsarray FROM VehicleDetails WHERE urlcarname = %s"""
        mycursor.execute(query, (carname,))
        result = mycursor.fetchall()
        print("hey")
        
        imgpath = result[0][0]
        imgpathsfreely = json.loads(imgpath)
        
        views_mapping = {
            "red_front_view": imgpathsfreely[0],
            "red_left_alloy1_view": imgpathsfreely[1],
            "red_left_alloy2_view": imgpathsfreely[2],
            "red_left_alloy3_view": imgpathsfreely[3],
            "red_left_alloy4_view": imgpathsfreely[4],
            "red_right_alloy1_view": imgpathsfreely[5],
            "red_right_alloy2_view": imgpathsfreely[6],
            "red_right_alloy3_view": imgpathsfreely[7],
            "red_right_alloy4_view": imgpathsfreely[8],
            "red_rear_view": imgpathsfreely[9],

            "black_front_view": imgpathsfreely[10],
            "black_left_alloy1_view": imgpathsfreely[11],
            "black_left_alloy2_view": imgpathsfreely[12],
            "black_left_alloy3_view": imgpathsfreely[13],
            "black_left_alloy4_view": imgpathsfreely[14],
            "black_right_alloy1_view": imgpathsfreely[15],
            "black_right_alloy2_view": imgpathsfreely[16],
            "black_right_alloy3_view": imgpathsfreely[17],
            "black_right_alloy4_view": imgpathsfreely[18],
            "black_rear_view": imgpathsfreely[19],

            "white_front_view": imgpathsfreely[20],
            "white_left_alloy1_view": imgpathsfreely[21],
            "white_left_alloy2_view": imgpathsfreely[22],
            "white_left_alloy3_view": imgpathsfreely[23],
            "white_left_alloy4_view": imgpathsfreely[24],
            "white_right_alloy1_view": imgpathsfreely[25],
            "white_right_alloy2_view": imgpathsfreely[26],
            "white_right_alloy3_view": imgpathsfreely[27],
            "white_right_alloy4_view": imgpathsfreely[28],
            "white_rear_view": imgpathsfreely[29],

            "yellow_front_view": imgpathsfreely[30],
            "yellow_left_alloy1_view": imgpathsfreely[31],
            "yellow_left_alloy2_view": imgpathsfreely[32],
            "yellow_left_alloy3_view": imgpathsfreely[33],
            "yellow_left_alloy4_view": imgpathsfreely[34],
            "yellow_right_alloy1_view": imgpathsfreely[35],
            "yellow_right_alloy2_view": imgpathsfreely[36],
            "yellow_right_alloy3_view": imgpathsfreely[37],
            "yellow_right_alloy4_view": imgpathsfreely[38],
            "yellow_rear_view": imgpathsfreely[39]
        }
        print(views_mapping["black_front_view"])
        print(views_mapping["red_right_alloy2_view"])
        return render(request,"customization2.html", views_mapping)
    except Exception as e : 
        return HttpResponse("Server issue ! Nothing changned !")
def userdeliveryhandling(request) : 

    try : 
            
        if request.user.is_superuser : 

            query = "SELECT * FROM uservehiclesbooking"
            mycursor.execute(query)
            result = mycursor.fetchall()
            alldeliveredusers  =[]
            allpendingusers  = []   
            value = None
            
            for row in result :

                if row[3] == 0 : 
                    value = "no"
                elif row[3] == 1 : 
                    value = "delivered"
                
                query = "SELECT * FROM users where username = %s"
                mycursor.execute(query, (row[0]))
                result2 = mycursor.fetchall()

                if len(result2) == 0 :
                    print("wtf12")
                
                if  value == "no": 
                    allpendingusers.append(
                        {                
                        "username" : row[0],
                        "carname" : row[1],
                        "bookingdate" : row[2],
                        "useremail" : result2[0][4],
                        "userphonenumber" : result2[0][5],
                        "delivered" : value
                        }
                    )
                elif value == "delivered" : 

                    alldeliveredusers.append(
                        {                
                        "username" : row[0],
                        "carname" : row[1],
                        "bookingdate" : row[2],
                        "useremail" : result2[0][4],
                        "userphonenumber" : result2[0][5],
                        "delivered" : value
                        }
                    )      
                else : 
                    return redirect('/pagenotfound')
                
            extraparams = {
                    'allpendingusers' : allpendingusers,
                    'alldeliveredusers' : alldeliveredusers
                }
            return render(request, 'userdeliveryhandling.html', extraparams)
        else : 
            return redirect("/")
    except Exception as e : 
        print(e)
        return HttpResponse("Server issue ! Nothing changned !")
def userordershandling(request) : 
    try : 
        if request.user.is_authenticated : 

            sqlquery = "SELECT * FROM userssparepartsorders"
            mycursor.execute(sqlquery)
            result = mycursor.fetchall()

            pendinguserdetails = []
            userwithstatus = []
            for row in result : 
                if row[6] == "ordered" : 
                
                    pendinguserdetails.append({
                        "orderid" : row[0],
                        "username" : row[1],
                        "ordername" : row[2],
                        "orderprice" : row[3],
                        "quantity" : row[4],
                        "dateofbooking" : row[5],
                        "delivery_status" : row[6],
                    })
                else : 
                    userwithstatus.append(row)

            print(pendinguserdetails)
            print(userwithstatus)
            extraparams =  {
                "pendinguserdetails" : pendinguserdetails,
                "userwithstatusdetails" : userwithstatus,
            }
            return render(request, "usersordershandling.html",extraparams)
        else :
            return redirect("/")
    except Exception as e:
        print(e) 
        return HttpResponse("server issues, nothing changed !")
def userdeliveryconfirmationhandling(request) : 
    try : 
        username = request.POST.get('username', 'None')
        queryforselectingcars = "SELECT vehiclename from uservehiclesbooking where username = %s AND delivered = %s"
        mycursor.execute(queryforselectingcars, (username, 0))
        result1 = mycursor.fetchall()
        if len(result1) == 0 : 
            return redirect("/userdeliveryofcars")
        else : 

            carname = result1[0][0]
            queryforchecking = "SELECT vehicles FROM users where username = %s"
            mycursor.execute(queryforchecking, (username,))
            resultofchecking = mycursor.fetchall()
            if len(resultofchecking) != 0  : 
                if resultofchecking[0][0] is not None : 
                    queryforupdatingcarsinusers = "UPDATE users SET vehicles = JSON_ARRAY_APPEND(vehicles, '$', %s) where username = %s"
                    mycursor.execute(queryforupdatingcarsinusers, (carname, username))
                else :
                    queryforupdatingcarsinusers = "UPDATE users SET vehicles = JSON_ARRAY(%s) where username = %s"
                    mycursor.execute(queryforupdatingcarsinusers, (carname, username))
                
                queryforchecking2 = "SELECT delivered FROM uservehiclesbooking where username = %s AND vehiclename = %s"
                mycursor.execute(queryforchecking2,(username, carname))
                resultofchecking2 = mycursor.fetchall()
                if len(resultofchecking2) != 0 : 
                    if resultofchecking2[0][0] is not None : 
                        queryformarkingdelivered ="UPDATE uservehiclesbooking set delivered = %s where username = %s AND vehiclename = %s"
                        mycursor.execute(queryformarkingdelivered, (1, username, carname))
                        queryx = "UPDATE VehicleDetails set stock = stock-1 where fullvehiclename = %s"
                        mycursor.execute(queryx, (carname,))
                        sqlconnection.commit()
                        return redirect('/dashboard')
                    else : 
                        return redirect("/userdeliveryofcars")
            else : 
                return redirect('/pagenotfound')
    except Exception as e  :
        return HttpResponse("Server issue ! Nothing changned !")
def usersorderhandlingconfirmation(request) : 
    try : 
        userid = request.POST.get("userid")
        latestupdate = request.POST.get("update")

        sqlquery = "UPDATE userssparepartsorders set delivery_status = %s where orderid = %s"
        mycursor.execute(sqlquery, (latestupdate, userid))
        sqlconnection.commit()
        print("updated successfully")
        return redirect("/dashboard")
    except Exception as e : 
        print(e)
        return HttpResponse("Server issues ! Nothing changed !")

def userfeedbackhandling(request) : 

    try : 
        useremail = request.POST.get("email")
        msg = request.POST.get("message")
        query = "SELECT username FROM users where emailid = %s"
        mycursor.execute(query, useremail)
        result = mycursor.fetchall()
        username = "Fraud"
        if len(result) != 0 : 
            username = result[0][0]    
            
            emailserver = smtplib.SMTP("SMTP.gmail.com", 587)
            emailserver.starttls()
            emailserver.login(senderemail, senderpassword)
            sendingmsg = f"Subject : Feedback received\n\nYou have received the feedback from {useremail} (user {username} in your database) :\n USER MSG : {msg}"
            print(sendingmsg)
            emailserver.sendmail(senderemail, senderemail, sendingmsg)
            
            emailserver2 = smtplib.SMTP("SMTP.gmail.com", 587)
            emailserver2.starttls()
            emailserver2.login(senderemail, senderpassword)
            
            sendingmsg2 = "Thank you for giving your feedback"
            emailserver2.sendmail(senderemail, useremail,sendingmsg2)
            emailserver.quit()
            emailserver2.quit()
            
            queryforinsertion = "INSERT INTO feedbacks(username, useremail, feedbackmsg) VALUES(%s,%s,%s)"
            mycursor.execute(queryforinsertion, (username, useremail, msg))
            sqlconnection.commit()
            return redirect("/dashboard")

        else : 
            return redirect("/pagenotfound")
    except Exception as e : 
        return HttpResponse("Server issue ! Nothing changned !")
def logoutuser(request) :   
    logout(request)
    return redirect("/login")

def _fetch_user_vehicles(username: str):
    with connection.cursor() as cur:
        cur.execute("SELECT vehicles FROM users WHERE username=%s", [username])
        row = cur.fetchone()
    if not row or row[0] in (None, "", "null"):
        return []
    try:
        items = json.loads(row[0])
        # normalize: strip spaces
        return [str(v).strip() for v in items if v]
    except Exception:
        return []
        
def _make_label_to_url_map():
    """
    Build a loose mapping from human names to urlcarname.
    We fetch all (fullvehiclename, urlcarname) from VehicleDetails and
    match by a relaxed contains check (spaces/hyphens ignored).
    """
    with connection.cursor() as cur:
        cur.execute("SELECT fullvehiclename, urlcarname FROM VehicleDetails")
        rows = cur.fetchall()

    # canonicalize helper
    def canon(s: str) -> str:
        return s.lower().replace("-", "").replace(" ", "")

    mapping = {}
    for fullname, urlcarname in rows:
        if not fullname or not urlcarname:
            continue
        mapping[canon(fullname)] = urlcarname
    return mapping

def selectcarpage(request):
    if not request.user.is_authenticated:
        return redirect("/login")

    username = request.user.username

    # 1) Get the user's vehicles list (strings)
    vehiclenames = []
    try:
        with sqlconnection.cursor() as cur:
            cur.execute("SELECT vehicles FROM users WHERE username=%s", (username,))
            row = cur.fetchone()
        if row and row[0]:
            val = row[0]
            if isinstance(val, (bytes, bytearray)):
                val = val.decode("utf-8", errors="ignore")
            vehiclenames = json.loads(val) if isinstance(val, str) else (val or [])
    except Exception as e:
        print("selectcarpage read error:", repr(e))
        vehiclenames = []

    # 2) Build a quick mapping to urlcarname from VehicleDetails
    def canon(s: str) -> str:
        return (s or "").lower().replace("-", "").replace(" ", "")

    all_models = []
    try:
        with sqlconnection.cursor() as cur:
            cur.execute("SELECT fullvehiclename, urlcarname FROM VehicleDetails")
            all_models = cur.fetchall()  # list of tuples (full, url)
    except Exception as e:
        print("selectcarpage model fetch error:", repr(e))

    model_index = {canon(full): url for (full, url) in all_models}

    # Helper to guess urlcarname for a user label like "bmw 7-series"
    def guess_url(label: str) -> str:
        c = canon(label)
        # direct match on full name canonical
        for full_c, url in model_index.items():
            if c == full_c or c in full_c or full_c in c:
                return url
        # fallback: last token match (e.g., "a4", "m5", "sf90")
        parts = [p for p in label.lower().replace("-", " ").split() if p]
        if parts:
            last = parts[-1]
            for full_c, url in model_index.items():
                if last in full_c:
                    return url
        # final fallback: send the cleaned tail as-is (won’t break the form)
        return parts[-1] if parts else ""

    # 3) Prepare items for the template: display label + actual urlcarname
    cars = []
    for lbl in vehiclenames:
        lbl_clean = (lbl or "").strip()
        cars.append({
            "label": lbl_clean,
            "urlcarname": guess_url(lbl_clean)
        })

    return render(request, "selectcarpage.html", {"cars": cars})