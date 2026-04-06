from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

products = []
transactions = []

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == 'admin' and password == 'password':
            session['logged_in'] = True
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error='Invalid credentials')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('login'))

@app.route('/')
def home():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    return render_template('index.html', products=products)

@app.route('/add_product', methods=['POST'])
def add_product():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    name = request.form['name']
    category = request.form['category']
    price = request.form['price']
    product = {'name': name, 'category': category, 'price': price}
    products.append(product)
    return redirect(url_for('home'))

@app.route('/search', methods=['GET', 'POST'])
def search():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    if request.method == 'POST':
        category = request.form['category']
        filtered = [p for p in products if p['category'].lower() == category.lower()]
        return render_template('search.html', products=filtered)
    return render_template('search.html', products=[])

@app.route('/buy/<int:index>')
def buy(index):
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    product = products[index]
    transactions.append(product)
    return redirect(url_for('transactions_view'))

@app.route('/transactions')
def transactions_view():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    return render_template('transactions.html', transactions=transactions)

if __name__ == '__main__':
    app.run(debug=True)