from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Bem-vindo à API Vulnerável! Tente /login, /admin ou /search", 200

@app.route('/admin')
def admin():
    return "<h1>Painel Admin</h1><p>Acesso Restrito!</p>", 200

@app.route('/search')
def search():
    query = request.args.get('q')
    if query and "<script>" in query:
        return f"Resultado perigoso: {query}", 200
    return f"Vocẽ procurou por: {query}", 200

@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'GET':
        return "Use POST para fazer login.", 200
    
    username = request.form.get('username')
    if username and "'" in username:
        return "SQL Syntax Error", 500
    return "Login falhou", 200

if __name__ == '__main__':
    app.run(port=5000) 