from flask import Flask, render_template, session, request, jsonify
from flask_wtf import FlaskForm
from wtforms import IntegerField, SubmitField, SelectField, StringField
from wtforms.validators import DataRequired
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import asc, desc #these need to be imported from normal sqlalchemy

app = Flask(__name__)
app.config['SECRET_KEY'] = 'livelaughluffy'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.sqlite3'
db = SQLAlchemy(app)

class Product(db.Model):
    __tablename__ = "products"
    id = db.Column(db.Integer,primary_key=True, unique=True)
    name = db.Column(db.String(32), unique=True, index=True)
    description = db.Column(db.Text)
    price = db.Column(db.Integer)
    impact = db.Column(db.Integer)
    image = db.Column(db.String(16))

class AddToCart(FlaskForm):
    toAdd = IntegerField('Add how many to cart?: ',validators = [DataRequired()])
    submit = SubmitField('Add to Cart')
        
class ChangeOrder(FlaskForm):
    attribute = SelectField('Sort by', choices=[('name','Alphabetical'),('price','Price'),('impact','Environmental Impact')])
    order = SelectField('Order', choices=[('asc', 'Ascending'),('desc', 'Descending')])
    submit = SubmitField('Sort')

class SubmitCardDetails(FlaskForm):
    cardNumber = StringField('Card Number')
    cvc = IntegerField('CVC')
    month = IntegerField('MM')
    year = IntegerField('YY')
    submit = SubmitField('Confirm')

def getTotalPrice(products):
    total_price = 0
    for i in range(len(products)):
        total_price += products[i].price * session.get("cart",[0]*Product.query.count())[i]
    return total_price

@app.route('/', methods=['GET','POST'])
def galleryPage():

    form = ChangeOrder()
    if form.validate_on_submit():
        """
        ok so the end goal here is: products = Product.query.order_by(<asc or desc>(Product.<attribute>)).all()
        Product.<attribute> is obtained by getattr(Product,attribute)
        then to make it asc or desc define it with if else in the definition based on order (if form.order.data == asc)
        then I just pass that into order_by()

        """
        order = asc(getattr(Product, form.attribute.data)) if form.order.data == "asc" else desc(getattr(Product, form.attribute.data)) #see docstring
        products = Product.query.order_by(order).all()
    else:
        products = Product.query.all()
    return render_template('index.html',products = products, changeOrder = form)


@app.route('/tech/<int:prodId>', methods=['GET','POST']) #POST because ths can receieve a form submission :)
def singleProductPage(prodId):
    products = Product.query.all()
    form = AddToCart()
    if form.validate_on_submit():
        cart = session.get("cart", [0] * Product.query.count()) #gets cart from session or sets it to a list of 0s length of database if no cart previously exists
        cart[prodId] += form.toAdd.data
        session["cart"] = cart
        return render_template('cart_confirmation.html', product = products[prodId],amount_added = form.toAdd.data)
    else:
        return render_template('SingleTech.html', product = products[prodId], addCart = form)

@app.route("/add_to_cart/<int:prodId>") #repetition from singleProducttPage but I don't know how else to do this otherwise
def addSingleToCart(prodId):
    cart = session.get("cart", [0] * Product.query.count())
    cart[prodId] += 1
    session["cart"] = cart
    return render_template('cart_confirmation.html', product = Product.query.all()[prodId], amount_added = 1)

@app.route("/remove_from_cart/<int:prodId>")
def removeFromCart(prodId):
    cart = session.get("cart")
    removed = cart[prodId] * -1
    cart[prodId] = 0
    session["cart"] = cart
    return render_template('cart_confirmation.html', product = Product.query.all()[prodId], amount_added = removed)


@app.route("/cart")
def viewCart():
    products = Product.query.all()
    total_price = getTotalPrice(products)
    return render_template('view_cart.html', prods = products, total_price = total_price )

@app.route("/checkout", methods=['GET','POST']) 
def checkout():
    products = Product.query.all()
    form = SubmitCardDetails()
    total_price = getTotalPrice(products)
    if form.validate_on_submit():
        #validation of card
        valid_count = 0
        for char in form.cardNumber.data: #goes character by character through the string returned, saves casting, removing dashes and spaces
            if char in ['1','2','3','4','5','6','7','8','9','0']: #if character is a number
                valid_count += 1
            elif char not in ['-',' ']: #ignores dashes and spaces
                return render_template('checkout.html', products = products, total_price = total_price, submitCardDetails = form, isInvalid=True)
        if valid_count == 16:
            #confirmed
            
            #clear cart
            session['cart'] = [0]*len(products)

            #confirmation page
            return render_template('checkout_confirmation.html')
        else: 
            return render_template('checkout.html', products = products, total_price = total_price, submitCardDetails = form, isInvalid=True)
    else:
        return render_template('checkout.html', products = products, total_price = total_price, submitCardDetails = form, isInvalid=False)
        

if __name__ == '__main__':
    app.run(debug=True)

