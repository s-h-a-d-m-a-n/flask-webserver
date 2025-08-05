#web-server using flask containing multiple pages(calculator,weather,about,contact & log-in section)
from flask import Flask , request
app= Flask(__name__)
@app.route("/", methods=["GET","POST"])
def home():
    return f"""
    <body style="background-color:#f6f6ed; text-align:center">
        <h1 style="color:#778899">شاذمان شيخ</h1>
        <h3 style="color:#a4a4a4">welcome to my website!</h3>
        <tt><p style="color:#6a6a6a">
            Hello,</br>
            Creating my first website using Flask.<br><br><br>
            Here's a simple calculator for two numbers.
            </P>   
        <a href="/calculator">
        <button style="background-color:#909090; border-radius:50px; border:none">calculator</button></a><br>
            <p style="color:#6a6a6a">Here's a simple get weather by city name</p>
        <a href="/weather">
        <button style="background-color:#909090; border-radius:50px; border:none"> weather </button></a><br><br>
            <p style="color:#6a6a6a">
            [29.07.2025]-its the date i started with this.<br>
            [30.07.2025]-i added multiple pgs(about & contact).<br>
            [31.07.2025]-i added a two number simple calculator.<br>
            [01.08.2025]-i added a weather by city page & login.<br>
            [02.08.2025]-i added bg color,images & other details.<br>
            </p>
        <a href="/about"><button style="background-color:#909090; border-radius:50px; border:none">about</button></a>
        <a href="/contact"><button style="background-color:#909090; border-radius:50px; border:none">contact</button></a><br><br>
            <p style="color:#6a6a6a">*Note*:use username=admin & password=1234</p></tt>       
        {login()}
    </body>
    """

@app.route("/about")
def about():
    return """
    <body style="background-color:#f6f6ed; text-align:center">
        <h2 style="color:#778899; font-family:'segoe script', cursive">About Page</h2>
        <tt><p style="color:#363636">built with flask.</p></tt>
    </body>
    """
@app.route("/contact")
def contact():
    return """
    <body style="background-image:url('https://images.alphacoders.com/104/1041327.jpg');
     background-size:cover; text-align:center;">
        <h2 style="color:#414141; font-family:'segoe script', cursive">Contact Us</h2>
        <tt><p style="color:#6a6a6a">mohammadshadman66@gmail.com</p></tt>
    </body>
    """

@app.route("/calculator", methods=["GET","POST"])
def calculator():
    result=""
    if request.method=="POST":
        try:
            num1=float(request.form["num1"])
            num2=float(request.form["num2"])
            op=request.form["operation"]
            if op=="+":
                result=num1+num2
            elif op=="-":
                result=num1-num2
            elif op=="*":
                result=num1*num2
            elif op=="/":
                result=num1/num2
            else:
                result="invalid"
        except:      
            result ="INPUT ERROR"
    return f"""
    <body style="background-color:f6f6ed; text-align:center;">
        <h1 style="color:#778899; font-family:'segoe script', cursive">Calculator</h1><br>
        <form method="post"><br>
            <input name="num1" style="width:55px" placeholder="  value" required><br><br>
            <input name="num2" style="width:55px" placeholder="  value" required><br><br>
            <select name="operation">
                <option> + </option>
                <option> - </option>
                <option> * </option>
                <option> / </option>
            </select>
            <button type="submit" style="background-color:#ff3131"> = </button>
        </form>
        <h3 style="color:#222222"> = {result}</h3>
    </body>
"""

@app.route("/weather", methods=["GET","POST"])
def weather():
    import requests
    temp=""
    if request.method=="POST":
        city=request.form["city"]
        url=f"https://wttr.in/{city}?format=3"
        try:
            response=requests.get(url)
            temp=response.text
        except Exception as e:
            print("Error:",e)
    return f"""
    <body style="background-image:url('https://images.unsplash.com/photo-1618005479492-bc36dc8aeaf2?w=3000');
     background-position:center center; text-align:center">
        <h1 style="color:#ffffff; font-family:'segoe script', cursive"> Weather </h1><br><br>
        <form method="POST">
            <input name="city" style="width:70px" placeholder=" Enter city" required><br><br>
            <button type="submit" style="background-color:rgba(255,255,255,0.6); color:#6a6a6a; border:none">
            Get </button>
        </form>
        <p style="color:#ffffff">{temp}</p>
    </body>
"""

def login():
    message="login"
    if request.method=="POST":
        user=request.form["username"]
        passw=request.form["password"]
        if user=="admin" and passw=="1234":
            message="login success"
        else:
            message="login invalid"
    return f"""
        <div style="background-color:rgb(0,0,0,0.1); width:200px; border-radius:10px; text-align:center; margin:auto">
            <p style="color:#6a6a6a">LOGIN</p>
            <form method="POST">
                <input name="username" style="width:85px"  placeholder="  username"><br><br>
                <input name="password" style="width:85px"  placeholder="  password"><br><br>
                <button type="submit"; style="background-color:#ff3131; border-radius:50px; border:none">{message}</button>
            </form>
        </div>
        """

if __name__=='__main__':
    app.run(debug=True)
