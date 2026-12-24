#Import dependencies
from flask import Flask, render_template,url_for,session,request,redirect,flash, Response
from flask_migrate import Migrate
from flask_login import LoginManager, login_user, logout_user, login_required, UserMixin,current_user
import psycopg2
import io
import xlwt
import datetime
import os
from dotenv import load_dotenv

load_dotenv()

#Import the systems moduls
from databases.databases import db
from models.user import User
from models.customer import Customer
from models.purchase import Purchase
from models.sale import Sale
from models.supplier import Supplier
from models.product import Product

#App
app = Flask(__name__)

##--Database config

#Database variables (se leen desde el archivo .env, no se escriben aquí)
USER_DB = os.environ.get('DB_USER')
USER_PASSWORD = os.environ.get('DB_PASSWORD')
SERVER_DB = os.environ.get('DB_HOST')
NAME_DB = os.environ.get('DB_NAME')

FULL_URL_DB = f'postgresql://{USER_DB}:{USER_PASSWORD}@{SERVER_DB}/{NAME_DB}'

#App config for database
app.config['SQLALCHEMY_DATABASE_URI'] = FULL_URL_DB
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')

#Db and migrate init
db.init_app(app)
migrate = Migrate()
migrate.init_app(app,db)

#Login config
login_manager = LoginManager()
login_manager.login_view = "login" 
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

##--Define routes

#Root
#login
@app.route('/login', methods=['GET','POST','PUT'])
def login():
    if request.method == 'POST':
        email = request.form.get("email")
        password = request.form.get("password") or ""
        user = User.query.filter_by(email=email).first()
        if user is not None and user.check_password(password):
            session["email"] = email
            login_user(user)
            return redirect(url_for('products'))
        flash('Correo o contraseña incorrectos')
    return render_template('login.html')

#logout
@app.route('/logout')
@login_required
def logout():
    logout_user()
    del session['email']
    return redirect('login')

#Sales route
@app.route('/sales', methods = ['GET', 'POST', 'PUT'])
@login_required
def sales():
    all_sales = Sale.query.all()
    if request.method == "POST":
        sale = Sale(
            item = request.form.get('item'),
            price = request.form.get('price'),
            category = request.form.get('category'),
            customer_id = Customer.query.filter_by(email= request.form.get('buyer')).first().id,
            date = datetime.datetime.strptime(request.form.get('date'),'%Y-%m-%d')
        ) 
        db.session.add(sale)
        db.session.commit()
    return render_template('sales.html', sales = all_sales, user = current_user)

#Purchases route
@app.route('/purchases', methods = ['GET', 'POST', 'PUT'])
@login_required
def purchases():
    all_purchases = Purchase.query.all()
    if request.method == "POST":
        supplier = Supplier.query.filter_by(email = request.form.get('supplier')).first()
        purchase = Purchase(
            item = request.form.get('item'),
            quantity = request.form.get('quantity'),
            supplier_id = supplier.id,
            date = datetime.datetime.strptime(request.form.get('date'),'%Y-%m-%d')
        )
        db.session.add(purchase)
        db.session.commit()
    return render_template('purchases.html', purchases = all_purchases, user = current_user)

#Customers route
@app.route('/customers', methods = ['GET', 'POST', 'PUT'])
@login_required
def customers():
    all_customers = Customer.query.order_by('id')
    if request.method == 'POST':
        customer = Customer(
            name = request.form.get('name'),
            email = request.form.get('email'),
            phone = request.form.get('phone_number'),
            age = request.form.get('age'),
        )
        db.session.add(customer)
        db.session.commit()
    return render_template('customer.html', customers = all_customers, user = current_user)

#Products route
@app.route('/')
@app.route('/products', methods = ['GET', 'POST', 'DELETE'])
@login_required
def products():
    all_products = Product.query.order_by('id')
    if request.method == "POST":
        product = Product(
            name = request.form.get('name'),
            price = request.form.get('price'),
            category = request.form.get('category'),
            quantity = request.form.get('quantity'),
            url = 'Prueba'
        )
        db.session.add(product)
        db.session.commit()      
    return render_template('product.html', products = all_products, user = current_user)
@app.route('/product-delete/<int:id>')
@login_required
def product_delete(id):
    product = Product.query.get(id)
    db.session.delete(product)
    db.session.commit()
    return redirect(url_for('products'))  
@app.route('/reports')
@login_required
def reports():
    return render_template('reports.html', user = current_user)

@app.route('/user', methods = ['GET', 'POST','PUT'])
@login_required
def users():
    users = User.query.all()
    if request.method == 'POST':
        user = User(
            name = request.form.get('name'),
            email = request.form.get('email'),
            phone = request.form.get('phone_number'),
            role = request.form.get('role'),
            access = request.form.get('access')
        )
        user.set_password(request.form.get('password'))
        db.session.add(user)
        db.session.commit()
    return render_template('users.html', users = users ,user_c = current_user)
@app.route('/user-delete/<int:id>')
@login_required
def user_delete(id):
    user = User.query.get(id)
    db.session.delete(user)
    db.session.commit()
    return redirect(url_for('users'))

@app.route('/sale-delete/<int:id>')
@login_required
def sale_delete(id):
    sale = Sale.query.get(id)
    db.session.delete(sale)
    db.session.commit()
    return redirect(url_for('sales'))

@app.route('/purchase-delete/<int:id>')
@login_required
def purchase_delete(id):
    purchase = Purchase.query.get(id)
    db.session.delete(purchase)
    db.session.commit()
    return redirect(url_for('purchases'))

@app.route('/customer-delete/<int:id>')
@login_required
def customer_delete(id):
    customer = Customer.query.get(id)
    db.session.delete(customer)
    db.session.commit()
    return redirect(url_for('customer'))

# Agregar customers a diccionario

@app.route('/download_csv/report/excel')
@login_required
def download_report():
    conn = psycopg2.connect(
        dbname='mvp',
        use='postgres',
        password='2007',
        host='localhost',
        port="5000"
    )

    curr = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    curr.execute("SELECT * FROM voting")
    result = curr.fetchall()
    #for row in result:
        #print(row)

        #output in bytes
    output = io.BytesIO()
        #create WorkBook object
    workbook = xlwt.Workbook()
        #add sheet
    sh = workbook.add_sheet('Power Rankings Report')

        #add headers
    sh.write(0, 0, 'ID')
    sh.write(0, 1, 'Name')
    sh.write(0, 2, 'Age')
    sh.write(0, 3, 'Phone')
    sh.write(0, 4, 'email')

    id = 0
    for row in result:
        sh.write(id+1,0, str(row['id']))
        sh.write(id+1,1, row['ID'])
        sh.write(id+1,2, row['Name'])
        sh.write(id+1,3, row['Age'])
        sh.write(id+1,4, row['Phone'])
        sh.write(id+1,5, row['email'])
        id += 1

    workbook.save(output)
    output.seek(0)

    return Response(output, mimetype="application/ms-excel", headers={"Content-Disposition":"attachment;filename=power_rankings.xls"})

#Auth for run
if __name__ == "__main__":
    app.run(debug=True)