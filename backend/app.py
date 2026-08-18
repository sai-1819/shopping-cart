from flask import Flask, jsonify, request
from flask_cors import CORS

from database import get_db_connection, init_db

app = Flask(__name__)
CORS(app)

init_db()


# Home
@app.route("/")
def home():
    return jsonify({
        "message": "Shopping Cart Backend is running"
    })


# =========================
# PRODUCTS
# =========================

# Get all products
@app.route("/api/products", methods=["GET"])
def get_products():
    conn = get_db_connection()

    products = conn.execute(
        "SELECT * FROM products"
    ).fetchall()

    conn.close()

    return jsonify([dict(product) for product in products])


# Add product
@app.route("/api/products", methods=["POST"])
def add_product():
    data = request.get_json()

    name = data.get("name")
    price = data.get("price")
    description = data.get("description", "")
    image = data.get("image", "")

    if not name or price is None:
        return jsonify({
            "error": "Name and price are required"
        }), 400

    conn = get_db_connection()

    cursor = conn.execute("""
        INSERT INTO products
        (name, price, description, image)
        VALUES (?, ?, ?, ?)
    """, (name, price, description, image))

    conn.commit()

    product_id = cursor.lastrowid

    conn.close()

    return jsonify({
        "message": "Product added successfully",
        "product_id": product_id
    }), 201

# Get single product
@app.route("/api/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    conn = get_db_connection()

    product = conn.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    ).fetchone()

    conn.close()

    if not product:
        return jsonify({
            "error": "Product not found"
        }), 404

    return jsonify(dict(product))


# Update product
@app.route("/api/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    data = request.get_json()

    name = data.get("name")
    price = data.get("price")
    description = data.get("description", "")
    image = data.get("image", "")

    if not name or price is None:
        return jsonify({
            "error": "Name and price are required"
        }), 400

    conn = get_db_connection()

    product = conn.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    ).fetchone()

    if not product:
        conn.close()

        return jsonify({
            "error": "Product not found"
        }), 404

    conn.execute("""
        UPDATE products
        SET name = ?,
            price = ?,
            description = ?,
            image = ?
        WHERE id = ?
    """, (
        name,
        price,
        description,
        image,
        product_id
    ))

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Product updated successfully"
    })


# Delete product
@app.route("/api/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    conn = get_db_connection()

    product = conn.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    ).fetchone()

    if not product:
        conn.close()

        return jsonify({
            "error": "Product not found"
        }), 404

    # Remove product from cart first
    conn.execute(
        "DELETE FROM cart WHERE product_id = ?",
        (product_id,)
    )

    # Remove product
    conn.execute(
        "DELETE FROM products WHERE id = ?",
        (product_id,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Product deleted successfully"
    })
# =========================
# CART
# =========================

# Get cart
@app.route("/api/cart", methods=["GET"])
def get_cart():
    conn = get_db_connection()

    cart_items = conn.execute("""
        SELECT
            cart.id,
            cart.product_id,
            products.name,
            products.price,
            products.image,
            cart.quantity,
            (products.price * cart.quantity) AS total
        FROM cart
        JOIN products
        ON cart.product_id = products.id
    """).fetchall()

    conn.close()

    items = [dict(item) for item in cart_items]

    grand_total = sum(item["total"] for item in items)

    return jsonify({
        "items": items,
        "grand_total": grand_total
    })


# Add to cart
@app.route("/api/cart", methods=["POST"])
def add_to_cart():
    data = request.get_json()

    product_id = data.get("product_id")
    quantity = data.get("quantity", 1)

    if not product_id:
        return jsonify({
            "error": "product_id is required"
        }), 400

    conn = get_db_connection()

    # Check product exists
    product = conn.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    ).fetchone()

    if not product:
        conn.close()

        return jsonify({
            "error": "Product not found"
        }), 404

    # Check if product already exists in cart
    existing_item = conn.execute(
        "SELECT * FROM cart WHERE product_id = ?",
        (product_id,)
    ).fetchone()

    if existing_item:
        new_quantity = existing_item["quantity"] + quantity

        conn.execute("""
            UPDATE cart
            SET quantity = ?
            WHERE product_id = ?
        """, (new_quantity, product_id))

    else:
        conn.execute("""
            INSERT INTO cart
            (product_id, quantity)
            VALUES (?, ?)
        """, (product_id, quantity))

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Product added to cart successfully"
    }), 201


# Update cart quantity
@app.route("/api/cart/<int:cart_id>", methods=["PUT"])
def update_cart(cart_id):
    data = request.get_json()

    quantity = data.get("quantity")

    if quantity is None:
        return jsonify({
            "error": "quantity is required"
        }), 400

    if quantity <= 0:
        return jsonify({
            "error": "Quantity must be greater than 0"
        }), 400

    conn = get_db_connection()

    item = conn.execute(
        "SELECT * FROM cart WHERE id = ?",
        (cart_id,)
    ).fetchone()

    if not item:
        conn.close()

        return jsonify({
            "error": "Cart item not found"
        }), 404

    conn.execute("""
        UPDATE cart
        SET quantity = ?
        WHERE id = ?
    """, (quantity, cart_id))

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Cart quantity updated successfully"
    })


# Remove from cart
@app.route("/api/cart/<int:cart_id>", methods=["DELETE"])
def remove_from_cart(cart_id):
    conn = get_db_connection()

    item = conn.execute(
        "SELECT * FROM cart WHERE id = ?",
        (cart_id,)
    ).fetchone()

    if not item:
        conn.close()

        return jsonify({
            "error": "Cart item not found"
        }), 404

    conn.execute(
        "DELETE FROM cart WHERE id = ?",
        (cart_id,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Product removed from cart"
    })
# =========================
# ORDERS / CHECKOUT
# =========================

# Place Order
@app.route("/api/orders", methods=["POST"])
def create_order():
    data = request.get_json()

    customer_name = data.get("customer_name")
    phone = data.get("phone")
    address = data.get("address")

    if not customer_name or not phone or not address:
        return jsonify({
            "error": "Customer name, phone and address are required"
        }), 400

    conn = get_db_connection()

    # Get cart items
    cart_items = conn.execute("""
        SELECT
            cart.product_id,
            cart.quantity,
            products.price
        FROM cart
        JOIN products
        ON cart.product_id = products.id
    """).fetchall()

    if not cart_items:
        conn.close()

        return jsonify({
            "error": "Cart is empty"
        }), 400

    # Calculate total
    total_amount = sum(
        item["price"] * item["quantity"]
        for item in cart_items
    )

    # Create order
    cursor = conn.execute("""
        INSERT INTO orders
        (customer_name, phone, address, total_amount, status)
        VALUES (?, ?, ?, ?, ?)
    """, (
        customer_name,
        phone,
        address,
        total_amount,
        "Placed"
    ))

    order_id = cursor.lastrowid

    # Create order items
    for item in cart_items:
        item_total = item["price"] * item["quantity"]

        conn.execute("""
            INSERT INTO order_items
            (order_id, product_id, quantity, price, total)
            VALUES (?, ?, ?, ?, ?)
        """, (
            order_id,
            item["product_id"],
            item["quantity"],
            item["price"],
            item_total
        ))

    # Clear cart
    conn.execute("DELETE FROM cart")

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Order placed successfully",
        "order_id": order_id,
        "total_amount": total_amount,
        "status": "Placed"
    }), 201


# Get all orders
@app.route("/api/orders", methods=["GET"])
def get_orders():
    conn = get_db_connection()

    orders = conn.execute("""
        SELECT *
        FROM orders
        ORDER BY id DESC
    """).fetchall()

    conn.close()

    return jsonify([dict(order) for order in orders])


# Get single order
@app.route("/api/orders/<int:order_id>", methods=["GET"])
def get_order(order_id):
    conn = get_db_connection()

    order = conn.execute("""
        SELECT *
        FROM orders
        WHERE id = ?
    """, (order_id,)).fetchone()

    if not order:
        conn.close()

        return jsonify({
            "error": "Order not found"
        }), 404

    items = conn.execute("""
        SELECT
            order_items.id,
            order_items.product_id,
            products.name,
            order_items.quantity,
            order_items.price,
            order_items.total
        FROM order_items
        JOIN products
        ON order_items.product_id = products.id
        WHERE order_items.order_id = ?
    """, (order_id,)).fetchall()

    conn.close()

    return jsonify({
        "order": dict(order),
        "items": [dict(item) for item in items]
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)