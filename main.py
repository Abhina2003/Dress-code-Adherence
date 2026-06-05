# main.py
import os
import base64
import io
import math
from flask import Flask, flash, render_template, Response, redirect, request, session, abort, url_for
import mysql.connector
import hashlib
import datetime
from datetime import datetime
from datetime import date
import random
from random import randint
from urllib.request import urlopen
import webbrowser
import cv2
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import time
import imagehash
import shutil
import PIL.Image
from PIL import Image
from PIL import Image, ImageDraw, ImageFilter

from werkzeug.utils import secure_filename
import urllib.request
import urllib.parse



mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="",
  charset="utf8",
  database="dress_code"

)
app = Flask(__name__)
##session key
app.secret_key = 'abcdef'
#######
UPLOAD_FOLDER = 'static'
ALLOWED_EXTENSIONS = { 'csv'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
#####
@app.route('/', methods=['GET', 'POST'])
def index():
    msg=""
    if request.method=='POST':
        uname=request.form['uname']
        pwd=request.form['pass']
        cursor = mydb.cursor()
        cursor.execute('SELECT * FROM dc_admin WHERE username = %s AND password = %s', (uname, pwd))
        account = cursor.fetchone()
        if account:
            session['username'] = uname
            return redirect(url_for('admin'))
        else:
            msg = 'Incorrect username/password!'

    return render_template('index.html',msg=msg)

@app.route('/login', methods=['GET', 'POST'])
def login():
    msg=""

    
    if request.method=='POST':
        uname=request.form['uname']
        pwd=request.form['pass']
        cursor = mydb.cursor()
        cursor.execute('SELECT * FROM dc_staff WHERE uname = %s AND pass = %s', (uname, pwd))
        account = cursor.fetchone()
        if account:
            session['username'] = uname
            return redirect(url_for('home'))
        else:
            msg = 'Incorrect username/password!'
    return render_template('login.html',msg=msg)


@app.route('/admin',methods=['POST','GET'])
def admin():
    data=[]
    act=request.args.get("act")
    mycursor = mydb.cursor()

    mycursor.execute("SELECT * FROM dc_student")
    data = mycursor.fetchall()

    mycursor.execute("SELECT * FROM dc_department")
    value1 = mycursor.fetchall()

    mycursor.execute("SELECT distinct(year) FROM dc_student")
    value2 = mycursor.fetchall()

    if request.method=='POST':
        dept=request.form['dept']
        year=request.form['year']
        if dept!="" and year!="":
            mycursor.execute("SELECT * FROM dc_student where dept=%s && year=%s",(dept,year))
            data = mycursor.fetchall()
    else:
        mycursor.execute("SELECT * FROM dc_student")
        data = mycursor.fetchall()

    ###
    if act=="del":
        did=request.args.get("did")

        mycursor.execute("delete from dc_student where id=%s",(did,))
        mydb.commit()
        return redirect(url_for('admin')) 
    ###
        
    return render_template('admin.html',data=data,value1=value1,value2=value2)

@app.route('/add_student', methods=['GET', 'POST'])
def add_student():
    msg=""
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM dc_department")
    value1 = mycursor.fetchall()
    
    if request.method=='POST':
        name=request.form['name']
        mobile=request.form['mobile']
        email=request.form['email']
        address=request.form['address']
        aadhar=request.form['aadhar']
        regno=request.form['regno']
        dept=request.form['dept']
        year=request.form['year']
        parent_mob=request.form['parent_mob']

        mycursor.execute("SELECT count(*) FROM dc_student where regno=%s",(regno,))
        cnt = mycursor.fetchone()[0]

        if cnt==0:
            mycursor.execute("SELECT max(id)+1 FROM dc_Student")
            maxid = mycursor.fetchone()[0]
            if maxid is None:
                maxid=1

                
            sql = "INSERT INTO dc_student(id,name,mobile,email,address,aadhar,regno,dept,year,parent_mob) VALUES (%s, %s, %s, %s, %s, %s,%s, %s, %s, %s)"
            val = (maxid,name,mobile,email,address,aadhar,regno,dept,year,parent_mob)
            mycursor.execute(sql, val)
            mydb.commit()            
            msg="success"
        else:        
      
            msg='fail'

            
    return render_template('add_student.html',msg=msg,value1=value1)

@app.route('/add_dept',methods=['POST','GET'])
def add_dept():
    msg=""
    act=""
    mess=""
    email=""
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM dc_department")
    value1 = mycursor.fetchall()

    mycursor.execute("SELECT distinct(year) FROM dc_student")
    value2 = mycursor.fetchall()
    
    if request.method=='POST':
 
        dept=request.form['dept']
       


        mycursor.execute("SELECT count(*) FROM dc_department where department=%s",(dept, ))
        cnt = mycursor.fetchone()[0]
        if cnt==0:
            mycursor.execute("SELECT max(id)+1 FROM dc_department")
            maxid = mycursor.fetchone()[0]
            if maxid is None:
                maxid=1
            sql = "INSERT INTO dc_department(id,department) VALUES (%s, %s)"
            val = (maxid, dept)
            
            
            mycursor.execute(sql, val)
            mydb.commit()
            return redirect(url_for('view_dept')) 
           
        else:
            msg="fail"
            
    return render_template('add_dept.html',msg=msg,act=act)

@app.route('/add_staff',methods=['POST','GET'])
def add_staff():
    msg=""
    act=""
    mess=""
    email=""
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM dc_department")
    value1 = mycursor.fetchall()

    mycursor.execute("SELECT distinct(year) FROM dc_student")
    value2 = mycursor.fetchall()
    
    if request.method=='POST':
        
        uname=request.form['uname']
        name=request.form['name']       
        mobile=request.form['mobile']
        email=request.form['email']
        location=request.form['location']        
        pass1=request.form['pass']
        stype=request.form['stype']
        dept=request.form['dept']
       
        now = date.today() #datetime.datetime.now()
        rdate=now.strftime("%d-%m-%Y")
        

        mycursor.execute("SELECT count(*) FROM dc_staff where uname=%s",(uname, ))
        cnt = mycursor.fetchone()[0]
        if cnt==0:
            mycursor.execute("SELECT max(id)+1 FROM dc_staff")
            maxid = mycursor.fetchone()[0]
            if maxid is None:
                maxid=1
            sql = "INSERT INTO dc_staff(id, name, mobile, email, location,  uname, pass,stype,rdate,dept) VALUES (%s, %s, %s, %s, %s, %s, %s,%s,%s,%s)"
            val = (maxid, name, mobile, email, location, uname, pass1,stype,rdate,dept)
            
            
            mycursor.execute(sql, val)
            mydb.commit()

            msg="success"
            mess="Dear "+name+", Staff ID: "+uname+" ("+stype+"), Password: "+pass1
            print(mycursor.rowcount, "record inserted.")
           
        else:
            msg="fail"
            
    return render_template('add_staff.html',msg=msg,act=act,value1=value1,value2=value2,mess=mess,email=email)


@app.route('/home', methods=['GET', 'POST'])
def home():
    uname=""
    msg=""
    act=request.args.get("act")
    if 'username' in session:
        uname = session['username']
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM dc_staff where uname=%s",(uname,))
    dd = mycursor.fetchone()
    dept=dd[9]

    now = date.today() #datetime.datetime.now()
    rdd=now.strftime("%d-%m-%Y")

    if request.method=='POST':
        
        rdate=request.form['rdate']
        rd=rdate.split("-")
        rdd=rd[2]+"-"+rd[1]+"-"+rd[0]
        
        mycursor.execute("SELECT * FROM dc_report where dept=%s && rdate=%s order by id desc",(dept,rdd))
        data = mycursor.fetchall()

    else:
        mycursor.execute("SELECT * FROM dc_report where dept=%s && rdate=%s order by id desc",(dept,rdd))
        data = mycursor.fetchall()

    

    return render_template('home.html',msg=msg,data=data,dd=dd)

@app.route('/view_dept', methods=['GET', 'POST'])
def view_dept():
    #import student
    msg=""
    act=request.args.get("act")
    mycursor = mydb.cursor()

    mycursor.execute("SELECT * FROM dc_department")
    data = mycursor.fetchall()

    if act=="del":
        did=request.args.get("did")
        mycursor.execute("delete from dc_department where id=%s",(did,))
        mydb.commit()
        msg="ok"

    return render_template('view_dept.html',msg=msg,data=data)

@app.route('/view_staff', methods=['GET', 'POST'])
def view_staff():
    #import student
    msg=""
    act=request.args.get("act")
    mycursor = mydb.cursor()

    mycursor.execute("SELECT * FROM dc_staff")
    data = mycursor.fetchall()

    if act=="del":
        did=request.args.get("did")
        mycursor.execute("delete from dc_staff whre id=%s",(did,))
        mydb.commit()
        msg="ok"

    return render_template('view_staff.html',msg=msg,data=data)

@app.route('/add_user', methods=['GET', 'POST'])
def add_user():
    msg=""
    cnt=0
    fn=""
    sid=request.args.get("sid")
    mycursor = mydb.cursor()
    
    if request.method=='POST':
        
        file = request.files['file']
            

        mycursor.execute("SELECT max(id)+1 FROM dc_face")
        maxid = mycursor.fetchone()[0]
        if maxid is None:
            maxid=1

        filename=""            
        if file:
            #fname = "EF"+str(maxid)+file.filename
            #filename = secure_filename(fname)
            fname=file.filename
            filename="F"+str(maxid)+fname
            fn=filename
            file.save(os.path.join("static/upload", filename))

            img = cv2.imread("static/upload/"+filename)
            width=img.shape[1]
            height=img.shape[0]
            print(width)
            print(height)

            if width>3200 or height>3200:
                wwd=width/5
                wwd=math.ceil(wwd)
                hht=height/5
                hht=math.ceil(hht)
                img = cv2.imread('static/upload/'+filename)
                rez = cv2.resize(img, (wwd, hht))
                cv2.imwrite("static/upload/"+filename, rez)
            elif width>1200 or height>1200:
                wwd=width/2
                wwd=math.ceil(wwd)
                hht=height/2
                hht=math.ceil(hht)
                img = cv2.imread('static/upload/'+filename)
                rez = cv2.resize(img, (wwd, hht))
                cv2.imwrite("static/upload/"+filename, rez)
            
        try:
            ##
            # Detect the faces
            image = cv2.imread("static/upload/"+filename)
            face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            
            # Draw the rectangle around each face
            j = 1
            for (x, y, w, h) in faces:
                if j<2:
                    mm=cv2.rectangle(image, (x, y), (x+w, y+h), (255, 0, 0), 2)
                    rectface="R"+filename
                    cv2.imwrite("static/upload/"+rectface, mm)
                    image = cv2.imread("static/upload/"+rectface)
                    cropped = image[y:y+h, x:x+w]
                    gg="C"+filename
                    cv2.imwrite("static/upload/"+gg, cropped)

                    img = cv2.imread('static/upload/'+gg)
                    rez = cv2.resize(img, (100, 100))
                    cv2.imwrite("static/upload/"+gg, rez)
            
                    print("yes")
                    fst="yes"
                j += 1

        except:
            fst="no"
        
                    
                        
        sql = "INSERT INTO dc_face(id,sid,face_img) VALUES (%s, %s, %s)"
        val = (maxid,sid,filename)
        mycursor.execute(sql,val)
        mydb.commit()

        mycursor.execute("update dc_Student set fimg=%s where id=%s",(filename,sid))
        mydb.commit()
        
        msg="success"
                    
    return render_template('/add_user.html',msg=msg)

@app.route('/pro1', methods=['GET', 'POST'])
def pro1():
    msg=""
    dimg=[]
    path_main = 'static/upload'
    for fname in os.listdir(path_main):
        dimg.append(fname)
        #list_of_elements = os.listdir(os.path.join(path_main, folder))

        #resize
        #img = cv2.imread('static/data/'+fname)
        #rez = cv2.resize(img, (400, 300))
        #cv2.imwrite("static/dataset/"+fname, rez)'''

        '''img = cv2.imread('static/upload/'+fname) 	
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        cv2.imwrite("static/upload/g_"+fname, gray)
        ##noice
        img = cv2.imread('static/upload/g_'+fname) 
        dst = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 15)
        fname2='ns_'+fname
        cv2.imwrite("static/upload/"+fname2, dst)'''

    return render_template('pro1.html',dimg=dimg)


def kmeans_color_quantization(image, clusters=8, rounds=1):
    h, w = image.shape[:2]
    samples = np.zeros([h*w,3], dtype=np.float32)
    count = 0

    for x in range(h):
        for y in range(w):
            samples[count] = image[x][y]
            count += 1

    compactness, labels, centers = cv2.kmeans(samples,
            clusters, 
            None,
            (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10000, 0.0001), 
            rounds, 
            cv2.KMEANS_RANDOM_CENTERS)

    centers = np.uint8(centers)
    res = centers[labels.flatten()]
    return res.reshape((image.shape))

@app.route('/pro11', methods=['GET', 'POST'])
def pro11():
    msg=""
    dimg=[]
    path_main = 'static/dataset'
    for fname in os.listdir(path_main):
        dimg.append(fname)

    return render_template('pro11.html',dimg=dimg)

@app.route('/pro2', methods=['GET', 'POST'])
def pro2():
    msg=""
    dimg=[]
    path_main = 'static/upload'
    for fname in os.listdir(path_main):
        dimg.append(fname)

        #f1=open("adata.txt",'w')
        #f1.write(fname)
        #f1.close()
        '''##bin
        image = cv2.imread('static/upload/'+fname)
        original = image.copy()
        kmeans = kmeans_color_quantization(image, clusters=4)

        # Convert to grayscale, Gaussian blur, adaptive threshold
        gray = cv2.cvtColor(kmeans, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (3,3), 0)
        thresh = cv2.adaptiveThreshold(blur,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV,21,2)

        # Draw largest enclosing circle onto a mask
        mask = np.zeros(original.shape[:2], dtype=np.uint8)
        cnts = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cnts = cnts[0] if len(cnts) == 2 else cnts[1]
        cnts = sorted(cnts, key=cv2.contourArea, reverse=True)
        for c in cnts:
            ((x, y), r) = cv2.minEnclosingCircle(c)
            cv2.circle(image, (int(x), int(y)), int(r), (36, 255, 12), 2)
            cv2.circle(mask, (int(x), int(y)), int(r), 255, -1)
            break
        
        # Bitwise-and for result
        result = cv2.bitwise_and(original, original, mask=mask)
        result[mask==0] = (0,0,0)

        
        ###cv2.imshow('thresh', thresh)
        ###cv2.imshow('result', result)
        ###cv2.imshow('mask', mask)
        ###cv2.imshow('kmeans', kmeans)
        ###cv2.imshow('image', image)
        ###cv2.waitKey()

        cv2.imwrite("static/upload/bb/bin_"+fname, thresh)'''

    
   

    path_main = 'static/upload'
    for fname in os.listdir(path_main):
        ##RPN
        
        img = cv2.imread('static/upload/g_'+fname)
        #img = cv2.imread('static/trained/seg/'+fn2)
        
        gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
        ret, thresh = cv2.threshold(gray,0,255,cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)

        
        kernel = np.ones((3,3),np.uint8)
        opening = cv2.morphologyEx(thresh,cv2.MORPH_OPEN,kernel, iterations = 2)

        # sure background area
        sure_bg = cv2.dilate(opening,kernel,iterations=3)

        # Finding sure foreground area
        dist_transform = cv2.distanceTransform(opening,cv2.DIST_L2,5)
        ret, sure_fg = cv2.threshold(dist_transform,1.5*dist_transform.max(),255,0)

        # Finding unknown region
        sure_fg = np.uint8(sure_fg)
        segment = cv2.subtract(sure_bg,sure_fg)
        img = Image.fromarray(img)
        segment = Image.fromarray(segment)
        path3="static/upload/sg/"+fname
        #segment.save(path3)
        

    return render_template('pro2.html',dimg=dimg)

@app.route('/pro3', methods=['GET', 'POST'])
def pro3():
    msg=""
    dimg=[]
    path_main = 'static/upload'
    for fname in os.listdir(path_main):
        dimg.append(fname)
        
   
    return render_template('pro3.html',dimg=dimg)

@app.route('/pro4', methods=['GET', 'POST'])
def pro4():
    msg=""
    dimg=[]

    
        
    path_main = 'static/upload'
    for fname in os.listdir(path_main):
        dimg.append(fname)

        #####
        
        image = cv2.imread("static/upload/"+fname)
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        edged = cv2.Canny(gray, 50, 100)
        image = Image.fromarray(image)
        edged = Image.fromarray(edged)
        
        path4="static/training/fg/"+fname
        #edged.save(path4)
        ##
    
        
    return render_template('pro4.html',dimg=dimg)

#CNN Classification
def CNN():
    #Lets start by loading the Cifar10 data
    (X, y), (X_test, y_test) = cifar10.load_data()

    #Keep in mind the images are in RGB
    #So we can normalise the data by diving by 255
    #The data is in integers therefore we need to convert them to float first
    X, X_test = X.astype('float32')/255.0, X_test.astype('float32')/255.0

    #Then we convert the y values into one-hot vectors
    #The cifar10 has only 10 classes, thats is why we specify a one-hot
    #vector of width/class 10
    y, y_test = u.to_categorical(y, 10), u.to_categorical(y_test, 10)

    #Now we can go ahead and create our Convolution model
    model = Sequential()
    #We want to output 32 features maps. The kernel size is going to be
    #3x3 and we specify our input shape to be 32x32 with 3 channels
    #Padding=same means we want the same dimensional output as input
    #activation specifies the activation function
    model.add(Conv2D(32, (3, 3), input_shape=(32, 32, 3), padding='same',
                     activation='relu'))
    #20% of the nodes are set to 0
    model.add(Dropout(0.2))
    #now we add another convolution layer, again with a 3x3 kernel
    #This time our padding=valid this means that the output dimension can
    #take any form
    model.add(Conv2D(32, (3, 3), activation='relu', padding='valid'))
    #maxpool with a kernet of 2x2
    model.add(MaxPooling2D(pool_size=(2, 2)))
    #In a convolution NN, we neet to flatten our data before we can
    #input it into the ouput/dense layer
    model.add(Flatten())
    #Dense layer with 512 hidden units
    model.add(Dense(512, activation='relu'))
    #this time we set 30% of the nodes to 0 to minimize overfitting
    model.add(Dropout(0.3))
    #Finally the output dense layer with 10 hidden units corresponding to
    #our 10 classe
    model.add(Dense(10, activation='softmax'))
    #Few simple configurations
    model.compile(loss='categorical_crossentropy',
                  optimizer=SGD(momentum=0.5, decay=0.0004), metrics=['accuracy'])
    #Run the algorithm!
    model.fit(X, y, validation_data=(X_test, y_test), epochs=25,
              batch_size=512)
    
    #Finally print the accuracy of our model!
    print("Accuracy: &2.f%%" %(model.evaluate(X_test, y_test)[1]*100))



def unique(list1):
 
    # initialize a null list
    unique_list = []
 
    # traverse for all elements
    for x in list1:
        # check if exists in unique_list or not
        if x not in unique_list:
            unique_list.append(x)
    # print list
    #for x in unique_list:
    #    print x,
    return unique_list

@app.route('/check', methods=['GET', 'POST'])
def check():
    msg=""
    cnt=0
    fn=""
    st=""
    mdata=[]
    vdata=[]
    vdat=[]
    mdat=[]
    mss=[]
    
    dept=""
    mycursor = mydb.cursor()

    now = date.today() #datetime.datetime.now()
    rdate=now.strftime("%d-%m-%Y")

    mycursor.execute("SELECT * FROM dc_face")
    data = mycursor.fetchall()
    
    if request.method=='POST':
        
        file = request.files['file']

        filename=""            
        if file:
            #fname = "EF"+str(maxid)+file.filename
            #filename = secure_filename(fname)
            fname=file.filename
            filename=fname
            
            file.save(os.path.join("static/test", filename))
        #try:
        ##
        st="1"
        # Detect the faces
        image = cv2.imread("static/test/"+filename)

        width=image.shape[1]
        height=image.shape[0]
        print(width)
        print(height)

        if width>3200 or height>3200:
            wwd=width/5
            wwd=math.ceil(wwd)
            hht=height/5
            hht=math.ceil(hht)
            img = cv2.imread('static/test/'+filename)
            rez = cv2.resize(img, (wwd, hht))
            cv2.imwrite("static/test/"+filename, rez)
        elif width>1200 or height>1200:
            wwd=width/2
            wwd=math.ceil(wwd)
            hht=height/2
            hht=math.ceil(hht)
            img = cv2.imread('static/test/'+filename)
            rez = cv2.resize(img, (wwd, hht))
            cv2.imwrite("static/test/"+filename, rez)

        image = cv2.imread("static/test/"+filename)
            
        face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
        # Load pre-trained upper body detector
        upper_body_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_upperbody.xml')

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        #faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))


        font = cv2.FONT_HERSHEY_SIMPLEX
        uu=0
        dt=[]
        # Draw the rectangle around each face
        j = 1
        for (x, y, w, h) in faces:
            mm=cv2.rectangle(image, (x, y), (x+w, y+h), (255, 0, 0), 2)
            rectface="T"+filename
            cv2.imwrite("static/test/"+rectface, mm)
            image = cv2.imread("static/test/"+rectface)
            cropped = image[y:y+h, x:x+w]
            gg="Y"+str(j)+".jpg"
            cv2.imwrite("static/test/"+gg, cropped)

            img = cv2.imread('static/test/'+gg)
            rez = cv2.resize(img, (100, 100))
            cv2.imwrite("static/test/"+gg, rez)

            ###
            mm=cv2.rectangle(image, (x-30, y+30), (x+w+50, y+h+250), (0, 255, 0), 2)
            cv2.imwrite("static/test/m1.jpg", mm)
            image = cv2.imread("static/test/m1.jpg")                        
            hh="d"+str(j)+".jpg"
            y1=y+50            
            cropped1 = image[y+30:y+h+300, x-30:x+w+50]
            cv2.imwrite("static/test/"+hh, cropped1)
            ###
            
            fn="U"+filename
            cv2.imwrite("static/test/"+fn, image)
            
            cutoff=3
            for rs in data:
                
                hash0 = imagehash.average_hash(Image.open("static/upload/C"+rs[2])) 
                hash1 = imagehash.average_hash(Image.open("static/test/"+gg))
                cc1=hash0 - hash1
                print("cc="+str(cc1))
                if cc1<=cutoff:
                    mycursor.execute("SELECT * FROM dc_student where id=%s",(rs[1],))
                    sdata = mycursor.fetchone()


                    image1 = cv2.imread('static/test/'+hh)
                    hsv = cv2.cvtColor(image1, cv2.COLOR_BGR2HSV)
                    #lower_color = np.array([90, 50, 50])
                    #upper_color = np.array([130, 255, 255])

                    lower_color = np.array([70, 30, 30])
                    upper_color = np.array([110, 225, 225])
                    
                    mask = cv2.inRange(hsv, lower_color, upper_color)
                    pixel_count = cv2.countNonZero(mask)
                    threshold_percentage = 0.13
                    total_pixels = image1.shape[0] * image1.shape[1]
                    uniform_percentage = pixel_count / total_pixels
                    print(uniform_percentage)
                    print(threshold_percentage)
                    if uniform_percentage > threshold_percentage:
                        ss=str(rs[1])+",1"
                        dt.append(ss)
                        print("wearing a uniform.")

                        
                
                    else:
                        uu+=1
                        ss=str(rs[1])+",2"
                        dt.append(ss)
                        print("not wearing a uniform.")
                        cv2.putText(image, "Ununiform", (x+5,y-15), font, 0.5, (0,0,255), 1)

                        mm1=cv2.rectangle(image, (x-30, y+30), (x+w+50, y+h+300), (0, 0, 255), 2)
                        cv2.imwrite("static/test/"+fn, mm1)

                    
                    cv2.putText(image, sdata[1], (x+5,y-5), font, 0.5, (0,255,0), 1)
                    cv2.imwrite("static/test/"+fn, image)
            
            fst="yes"
            j += 1

        print(uu)
        print(dt)
        mobile=""
        for dtt in dt:
            ms=[]
            ms2=[]
            stu=dtt.split(",")
            mycursor.execute("SELECT * FROM dc_student where id=%s",(stu[0],))
            sdata = mycursor.fetchone()
            regno=sdata[13]
            name=sdata[1]
            if stu[1]=="2":
                dept=sdata[6]
                mycursor.execute("SELECT * FROM dc_staff where stype='HOD' && dept=%s",(dept,))
                hdata = mycursor.fetchall()
                for hd in hdata:
                    mobile=str(hd[2])
                mess="RegNo: "+regno+", "+name+" has ununiform"
                mt="2"
                mess1="RegNo: "+regno+", "+name+" has uniform not weared!!"
                ms2.append(mess1)
                ms2.append(mt)
                ms2.append(dept)
                vdat.append(ms2)

                
                ms.append(mess)
                ms.append(mobile)
                mdat.append(ms)

            else:
                mt="1"
                mess1="RegNo: "+regno+", "+name+" has weared uniform"
                ms2.append(mess1)
                ms2.append(mt)
                ms2.append(dept)
                vdat.append(ms2)
    
        #except:
        #    fst="no"

        vdata=unique(vdat)
        mdata=unique(mdat)

        vn=len(vdata)
        if vn>0:
            for vvd in vdata:
                if vvd[1]=="2":
                    mycursor.execute("SELECT max(id)+1 FROM dc_report")
                    maxid = mycursor.fetchone()[0]
                    if maxid is None:
                        maxid=1
                    sql = "INSERT INTO dc_report(id,dept,message,rdate) VALUES (%s, %s, %s, %s)"
                    val = (maxid,vvd[2],vvd[0],rdate)
                    mycursor.execute(sql,val)
                    mydb.commit()
            
            
        
    
                    
    return render_template('/check.html',msg=msg,fn=fn,st=st,mdata=mdata,mss=mss,vdata=vdata)




@app.route('/logout')
def logout():
    # remove the username from the session if it is there
    session.pop('username', None)
    return redirect(url_for('index'))



if __name__ == '__main__':
    app.secret_key = os.urandom(12)
    app.run(debug=True,host='0.0.0.0', port=5000)


