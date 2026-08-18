# 🛒 Shopping Cart System

A basic full-stack **Shopping Cart System** developed as a team project.

The application allows users to view products, add products to a shopping cart, manage quantities, checkout, and place orders.

## 👥 Project Team

* **Frontend:** Team Member 1
* **Backend:** Sai Kiran

## 🛠️ Technology Stack

### Frontend

* HTML5
* CSS3
* JavaScript

### Backend

* Python
* Flask
* Flask-CORS

### Database

* SQLite

### API Testing

* Postman

## 📁 Project Structure

```text
SHOPPING-CART/
│
├── .gitignore
├── README.md
│
├── backend/
│   ├── app.py
│   ├── database.py
│   ├── requirements.txt
│   └── shopping_cart.db
│
└── frontend/
    └── ...
```

## 🚀 Backend Setup

### 1. Open the project

```bash
cd shopping-cart
```

### 2. Go to backend

```bash
cd backend
```

### 3. Create virtual environment

```bash
python -m venv venv
```

### 4. Activate virtual environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the backend

```bash
python app.py
```

The backend will run at:

```text
http://localhost:5000
```

## 🔗 API Endpoints

### Products

| Method | Endpoint             | Description        |
| ------ | -------------------- | ------------------ |
| GET    | `/api/products`      | Get all products   |
| GET    | `/api/products/<id>` | Get single product |
| POST   | `/api/products`      | Add a product      |
| PUT    | `/api/products/<id>` | Update a product   |
| DELETE | `/api/products/<id>` | Delete a product   |

### Cart

| Method | Endpoint         | Description         |
| ------ | ---------------- | ------------------- |
| GET    | `/api/cart`      | Get cart items      |
| POST   | `/api/cart`      | Add product to cart |
| PUT    | `/api/cart/<id>` | Update quantity     |
| DELETE | `/api/cart/<id>` | Remove cart item    |

### Orders

| Method | Endpoint           | Description       |
| ------ | ------------------ | ----------------- |
| POST   | `/api/orders`      | Place an order    |
| GET    | `/api/orders`      | Get all orders    |
| GET    | `/api/orders/<id>` | Get order details |

## 🛒 Main Features

* Product management
* Product CRUD operations
* View products
* Add products to cart
* Update cart quantity
* Remove cart items
* Automatic cart total calculation
* Checkout
* Place orders
* Order item management
* Automatic cart clearing after order placement

## 🗄️ Database Tables

### Products

```text
products
├── id
├── name
├── price
├── description
└── image
```

### Cart

```text
cart
├── id
├── product_id
└── quantity
```

### Orders

```text
orders
├── id
├── customer_name
├── phone
├── address
├── total_amount
├── status
└── created_at
```

### Order Items

```text
order_items
├── id
├── order_id
├── product_id
├── quantity
├── price
└── total
```

## 🔄 Application Flow

```text
User
  ↓
View Products
  ↓
Add Product to Cart
  ↓
View Cart
  ↓
Update Quantity
  ↓
Checkout
  ↓
Place Order
  ↓
Order Created
  ↓
Cart Cleared
```

## 🧪 API Testing

The backend APIs are tested using **Postman**.

Tested functionality:

* Product Create
* Product Read
* Product Update
* Product Delete
* Add to Cart
* View Cart
* Update Cart Quantity
* Remove Cart Item
* Place Order
* View Orders
* View Order Details

## 🚧 Future Improvements

* User Registration and Login
* JWT Authentication
* Admin Dashboard
* Product Categories
* Product Search
* Product Filtering
* Payment Gateway
* MySQL Database
* Order Status Management
* User Order History
* Product Image Upload
* Deployment

## 📌 Project Status

### Backend

* [x] Flask setup
* [x] SQLite database
* [x] Product CRUD
* [x] Cart system
* [x] Quantity management
* [x] Automatic total calculation
* [x] Checkout
* [x] Orders
* [x] Order details
* [x] CORS

### Frontend

* [ ] Frontend setup
* [ ] Product page
* [ ] Cart page
* [ ] Checkout page
* [ ] Order page
* [ ] Backend API integration

---

**Shopping Cart System — Basic Full-Stack Team Project**
