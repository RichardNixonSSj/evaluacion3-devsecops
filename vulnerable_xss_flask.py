from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

@app.route('/')
def index():
    # MITIGACION: Se aplica escape() para sanitizar la entrada del usuario y evitar XSS
    user_input = escape(request.args.get('input', ''))
    return f'<h1>{user_input}</h1>'

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=False)
