from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('myform.html')

@app.route('/submit', methods=['POST'])
def submit():
    username = request.form.get('username')
    password = request.form.get('pwd')

    # If empty fields → show same page with error
    if not username or not password:
        return render_template('myform.html', error="Both fields are required!")

    # Otherwise → go to greeting page
    return render_template('greeting.html', username=username)

if __name__ == '__main__':
    app.run(debug=True)
