from app import app,db,Product



products = [
{ "name": "N64", "price": 6000, "description": "Description, N64", "image":"monitor.png", "id":0, "impact":0 },
    { "name": "N64 Controller (Atomic Purple)", "price": 2000, "description": "Description, controller", "image":"carts.jpg","id":1, "impact":10},
    { "name": "Rumble Pak", "price": 800, "description": "Description, rumble pak", "image":"laptop.jpg", "id":2, "impact":100},
    {"name": "N64 Controller (Black)", "price": 1995, "description":"black controller", "image":"laptop.jpg","id":3,"impact":12}
]


with app.app_context():
    db.create_all() # creates the empty tables
    
    for product in products:
        newTech = Product(id=product["id"],name=product["name"],description=product["description"],price=product["price"],impact=product["impact"],image=product["image"])
        db.session.add(newTech)
    
    db.session.commit()
