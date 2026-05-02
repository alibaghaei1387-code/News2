from flask import Flask , request , redirect , render_template_string
import os

app = Flask(__name__)

users = { "ali" : "1234" ,
          "ariyan" : "1234" ,
          "iman" : "1234" ,
          "benyamin" : "1234" ,
          "negar" : "1234" ,
          "sana" : "1234" , 
          "setayesh" : "1234"
}

messages = []

@app.route("/")
def home() :
    
    return redirect("/login")

@app.route("/login" , methods= ["GET" , "POST"])

def login() :
    error = ""
    if request.method == "POST" :
        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username] == password :
            return redirect(f"/chat?user={username}")
        else :
            error = " نام کاربري يا رمز عبور اشتباه است "

    return f'''
    <h2>ورود به چت روم</h2>
    
    <p style="color:red;">{error}</p>

    <form method="POST">
        <input name="username"
placeholder="نام کاربري"required>
        <input name="password"
placeholder="رمز عبور" type="password"required>
        <button type="submit">ورود<button>
    </form>
    '''

@app.route("/chat" , methods= ["GET" , "POST"])
def chat():

    username = request.args.get("user" , "unknown" )
    
    if request.method == "POST":

        message = request.form["message"]
        reply_to = request.form.get("reply_to" , "")
        if username and message:
            messages.append({
            'id' : len(messages) + 1 ,
            'username' : username ,
            'message' : message ,
            'replt_to' : reply_to
            })
            
        

    return render_template_string('''<h2> به چت روم خوش آمديد</h2>

    <div>
            <h3>پيام ها</h3>
            <ul>
                {% for message in messages %}
                    <li style="margin-bottom: 10px; border:1px solid#ccc; padding:8px; border-radius:8px;">
                        <b>#{{ message.id }}</b>

<strong>{{ message.username }}:</srong>{{ message.message }}
                        {% if message.reply_to %}                            
                            {% for m in messages %}
                                {% if m.id|string == message.reply_to|string %}
                                    <div style"color:blue; font-size: 12px;mergin-top:5px;">
                                        پاسخ به: <b>{{ m.username }}</b> -{{ m.message }}
                                    </div>
                                {% endif %}
                            {% endfor %}
                        {% endif %}
                        
                    </li>
                {% endfor %}
            </ul>
        </div>

    <hr>

    <form method="POST">
        <input name="message"
placeholder="پيام" required>
        <button type="submit">ارسال</button>
    </form>
    ''' , messages=messages)
if __name__ == "__main__":
    port = int(os.environ.get("PORT" , 10000))
    app.run(host="0.0.0.0" , port=port)
