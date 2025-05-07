from app import app,db,Product



products = [
{ "name": "Nintendo 64", "price": 6000, "description": "Nintendo 64 Console, NTSC-J Version. Nintendo's first 64-bit console and Nintendo's first console capable of 3D graphics.", "image":"n64.jpg", "id":0, "impact":50 },
    { "name": "N64 Controller (Atomic Purple)", "price": 2000, "description": "The famous Nintendo 64 controller with its unique three pronged design, in atomic purple!", "image":"n64_controller_purple.jpg","id":1, "impact":25},
    { "name": "Rumble Pak", "price": 800, "description": "Controller accessory that allows the controller to vibrate. Only works with compatible games", "image":"rumble_pak.jpg", "id":2, "impact":10},
    {"name": "N64 Controller (Black)", "price": 1995, "description":"The famous Nintendo 64 controller with its unique three pronged design, in black!", "image":"n64_controller_black.jpg","id":3,"impact":25},
    {"name": "Super Mario 64", "price": 595, "description":"The best game ever made, NTSC-J Version", "image":"mario64.jpg","id":4,"impact":5},
    {"name": "St. Andrew's Old Course", "price": 1195, "description":"A lesser known N64 title. Released only in Japan in 1996", "image":"st_andrew.jpg","id":5,"impact":7}
]


with app.app_context():
    db.create_all() # creates the empty tables
    
    for product in products:
        newTech = Product(id=product["id"],name=product["name"],description=product["description"],price=product["price"],impact=product["impact"],image=product["image"])
        db.session.add(newTech)
    
    db.session.commit()
