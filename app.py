from flask import Flask, render_template, request, redirect, session, jsonify
from datetime import datetime, timedelta
import random

app = Flask(__name__)
app.secret_key = "your_secret_key_12345"

# ============ PRODUCTS DATABASE ============
products = []

# Generate 200+ products
categories = [
    ("Electronics", "📱", ["Mobile", "Laptop", "Headphones", "Smartwatch"]),
    ("Fashion", "👕", ["Shirt", "Jeans", "T-Shirt", "Saree", "Kurta"]),
    ("Footwear", "👟", ["Shoes", "Sandals", "Slippers", "Boots"]),
    ("Home & Kitchen", "🏠", ["Cookware", "Bedding", "Decor", "Storage"]),
    ("Beauty", "💄", ["Makeup", "Skincare", "Haircare", "Perfume"]),
    ("Sports", "⚽", ["Fitness", "Cricket", "Football", "Yoga"]),
    ("Books", "📚", ["Novels", "Self Help", "Comics", "Educational"]),
    ("Kids", "🧸", ["Toys", "Clothing", "School Supplies", "Baby Care"])
]

brands = ["Apple", "Samsung", "Nike", "Adidas", "Puma", "Levi's", "Sony", "Boat", "Realme", "OnePlus"]

product_id = 1
for cat_icon, (cat_name, icon, subs) in enumerate(categories):
    for i in range(1, 31):
        brand = random.choice(brands)
        price = random.randint(199, 9999)
        original = price * random.randint(2, 4)
        discount = round((1 - price/original) * 100)
        
        products.append({
            "id": product_id,
            "name": f"{brand} {random.choice(subs)} {i}",
            "category": cat_name,
            "brand": brand,
            "price": price,
            "original_price": original,
            "discount": discount,
            "rating": round(random.uniform(3.5, 4.8), 1),
            "reviews": random.randint(50, 5000),
            "description": f"Premium {brand} {random.choice(subs)} with high quality. Best price in India.",
            "delivery_days": random.randint(2, 7),
            "image_icon": icon
        })
        product_id += 1

@app.route('/')
def home():
    return render_template('index.html', products=products[:30])

@app.route('/search')
def search():
    query = request.args.get('q', '').lower()
    if not query:
        return redirect('/')
    
    results = [p for p in products if query in p['name'].lower() or query in p['category'].lower() or query in p['brand'].lower()]
    return render_template('search.html', products=results, query=query, count=len(results))

@app.route('/category/<category>')
def category_view(category):
    results = [p for p in products if p['category'].lower() == category.lower()]
    return render_template('category.html', products=results, category=category, count=len(results))

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if not product:
        return redirect('/')
    
    similar = [p for p in products if p['category'] == product['category'] and p['id'] != product_id][:8]
    return render_template('product.html', product=product, similar=similar)

@app.route('/add-to-cart/<int:product_id>')
def add_to_cart(product_id):
    if 'cart' not in session:
        session['cart'] = {}
    
    cart = session['cart']
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    session['cart'] = cart
    session.modified = True
    
    return jsonify({"success": True, "count": len(cart)})

@app.route('/cart')
def cart_view():
    cart_items = []
    total = 0
    
    if 'cart' in session:
        for pid, qty in session['cart'].items():
            product = next((p for p in products if p['id'] == int(pid)), None)
            if product:
                subtotal = product['price'] * qty
                total += subtotal
                cart_items.append({'product': product, 'quantity': qty, 'subtotal': subtotal})
    
    return render_template('cart.html', items=cart_items, total=total)

@app.route('/update-cart/<int:product_id>/<action>')
def update_cart(product_id, action):
    if 'cart' in session:
        cart = session['cart']
        pid = str(product_id)
        
        if action == 'increase':
            cart[pid] = cart.get(pid, 0) + 1
        elif action == 'decrease':
            if pid in cart:
                cart[pid] -= 1
                if cart[pid] <= 0:
                    del cart[pid]
        elif action == 'remove':
            if pid in cart:
                del cart[pid]
        
        session['cart'] = cart
        session.modified = True
    
    return jsonify({"success": True})

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        # Calculate total
        cart = session.get('cart', {})
        total = 0
        for pid, qty in cart.items():
            product = next((p for p in products if p['id'] == int(pid)), None)
            if product:
                total += product['price'] * qty
        
        order = {
            'order_id': f"ORD{datetime.now().strftime('%Y%m%d%H%M%S')}",
            'name': request.form.get('name'),
            'phone': request.form.get('phone'),
            'address': request.form.get('address'),
            'city': request.form.get('city'),
            'pincode': request.form.get('pincode'),
            'order_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'delivery_date': (datetime.now() + timedelta(days=random.randint(4, 8))).strftime('%Y-%m-%d'),
            'items': cart,
            'total': total,
            'status': 'Confirmed'
        }
        
        # Save order
        if 'orders' not in session:
            session['orders'] = []
        session['orders'].append(order)
        
        # Clear cart
        session['cart'] = {}
        session.modified = True
        
        return render_template('order_success.html', order=order)
    
    # GET - show checkout form
    cart_items = []
    total = 0
    if 'cart' in session:
        for pid, qty in session['cart'].items():
            product = next((p for p in products if p['id'] == int(pid)), None)
            if product:
                subtotal = product['price'] * qty
                total += subtotal
                cart_items.append({'product': product, 'quantity': qty, 'subtotal': subtotal})
    
    if total == 0:
        return redirect('/cart')
    
    return render_template('checkout.html', items=cart_items, total=total)

@app.route('/my-orders')
def my_orders():
    orders = session.get('orders', [])
    return render_template('my_orders.html', orders=orders)

@app.route('/order-tracking/<order_id>')
def order_tracking(order_id):
    orders = session.get('orders', [])
    order = next((o for o in orders if o['order_id'] == order_id), None)
    if not order:
        return redirect('/my-orders')
    return render_template('order_tracking.html', order=order)

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)