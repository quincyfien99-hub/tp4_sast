cat > vuln_app.py << 'EOF'
import sqlite3, os, subprocess
from flask import Flask, request
app = Flask(__name__)

# VULNERABILITY 1: SQL Injection
@app.route('/user')
def get_user():
    uid = request.args.get('id')
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id=" + uid)  # SQLi!
    return str(cursor.fetchall())

# VULNERABILITY 2: Command Injection
@app.route('/ping')
def ping():
    host = request.args.get('host')
    result = subprocess.check_output('ping -c 1 ' + host, shell=True)  # CMDi!
    return result

# VULNERABILITY 3: Hardcoded secret
SECRET_KEY = 'mysupersecretpassword123'
API_KEY = 'sk-1234567890abcdef'

# VULNERABILITY 4: Insecure deserialization
import pickle
@app.route('/load')
def load_data():
    data = request.args.get('data')
    obj = pickle.loads(data.encode())  # Remote code execution!
    return str(obj)

if __name__ == '__main__':
    app.run(debug=True)  # Debug mode exposes Werkzeug console!
EOF
