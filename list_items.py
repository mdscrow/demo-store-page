from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from app import app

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
