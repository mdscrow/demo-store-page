from app import app,db,Product



products = [
{ "name": "N64", "price": 6000, "description": "Description, N64", "image":"n64.jpg", "id":0, "impact":50 },
    { "name": "N64 Controller (Atomic Purple)", "price": 2000, "description": "Description, controller", "image":"n64_controller_purple.jpg","id":1, "impact":25},
    { "name": "Rumble Pak", "price": 800, "description": "Description, rumble pak", "image":"rumble_pak.jpg", "id":2, "impact":10},
    {"name": "N64 Controller (Black)", "price": 1995, "description":"black controller", "image":"n64_controller_black.jpg","id":3,"impact":25},
    {"name": "Super Mario 64 (Unboxed)", "price": 595, "description":"black controller", "image":"mario64.jpg","id":4,"impact":5},
    {"name": "St. Andrew's Old Course (Boxed)", "price": 1195, "description":"black controller", "image":"st_andrew.jpg","id":5,"impact":7}
]


with app.app_context():
    db.create_all() # creates the empty tables
    
    for product in products:
        newTech = Product(id=product["id"],name=product["name"],description=product["description"],price=product["price"],impact=product["impact"],image=product["image"])
        db.session.add(newTech)
    
    db.session.commit()
