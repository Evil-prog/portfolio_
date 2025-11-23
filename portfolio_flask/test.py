# test.py

from flask import Flask, render_template, request
# Note: request is added here for the contact form later

app = Flask(__name__)

# --- ROUTE 1: The Main Page ---
@app.route('/')
def home():
    # Renders the index.html file from the 'templates' folder
    return render_template('index.html', page_title="My Portfolio")

# --- ROUTE 2: The Users Page (We can keep this for now, but you might remove it) ---
@app.route('/users')
def list_users():
    return "Welcome to the Users Page!"

# --- ROUTE 3: Contact Form Handling (Required for Task) ---
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # In a real app, you would process the data here (e.g., save to a database or send an email)
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        print(f"Received Contact: Name={name}, Email={email}")
        return render_template('thank_you.html', user_name=name)
    
    # For a GET request, just display the contact form on the index page
    return render_template('index.html', page_title="Contact Me")


if __name__ == '_main_':
    app.run(debug=True)