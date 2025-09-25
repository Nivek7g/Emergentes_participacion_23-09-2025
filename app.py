from flask import Flask, render_template, request, redirect, url_for, session, flash
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)


usuarios = {
    'admin': {
        'password': '12345678',
        'color': '#87CEEB'
    }
}

@app.route('/')
def index():
    
    if 'username' in session:
        return redirect(url_for('inicio'))
    
   
    return render_template('index.html')

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        color = request.form['color']
        
        # Validar que el usuario no exista
        if username in usuarios:
            flash('El nombre de usuario ya existe', 'error')
            return render_template('registro.html')
        
        
        usuarios[username] = {
            'password': password,
            'color': color
        }
        
        flash('Usuario registrado exitosamente', 'success')
        return redirect(url_for('index'))
    
    return render_template('registro.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    
    
    if username == 'admin' and password == '12345678':
        session['username'] = 'admin'
        session['color'] = '#87CEEB'
        return redirect(url_for('inicio'))
    
    
    if username in usuarios and usuarios[username]['password'] == password:
        session['username'] = username
        session['color'] = usuarios[username]['color']
        return redirect(url_for('inicio'))
    
    
    flash('Usuario o cantraseña incorrecta', 'error')
    return redirect(url_for('index'))

@app.route('/inicio')
def inicio():
    
    if 'username' not in session:
        return redirect(url_for('index'))
    
    return render_template('inicio.html', 
                         username=session['username'], 
                         color=session['color'])

@app.route('/logout')
def logout():
    
    session.clear()
    flash('Has cerrado sesión exitosamente.', 'success')
    return redirect(url_for('index'))



if __name__== "__main__":
    app.run(host='0.0.0.0', debug=True, port=5000)