# Clothing Store
## Description
This website help you to choose clothes from different types and brands.

---

## Features
- User can search? filter and sort products  
- View products by categories and brands.  
- User registration and login system.  
- Shopping cart to see selected products.  
- Order creation and order history.  
- Admin can add, edit, and delete products, categories, brands, and manage orders.  

---

### Authentication
- **POST** /api/auth/register - For new user
- **POST** /api/auth/login - Login user  

---

### Users
- **GET** /api/users/{id} - Get user profile  
- **PUT** /api/users/{id} - Update user profile  

---

### Products
- **GET** /api/products  
- **GET** /api/products/{id} - See more about product  
- **POST** /api/products (admin) - Create new product  
- **PUT** /api/products/{id} (admin) - Update product  
- **DELETE** /api/products/{id} (admin) - Delete product  

---

### Categories
- **GET** /api/categories - See all categories  
- **GET** /api/categories/{id} - Choose category and see products  
- **POST** /api/categories (admin) - Add category  
- **PUT** /api/categories/{id} (admin) - Update category  
- **DELETE** /api/categories/{id} (admin) - Delete category  

---

### Brands
- **GET** /api/brands - See all brands  
- **GET** /api/brands/{id} - Choose brand and see products  
- **POST** /api/brands (admin) - Add brand  
- **PUT** /api/brands/{id} (admin) - Update brand  
- **DELETE** /api/brands/{id} (admin) - Delete brand  

---

### Cart
- **GET** /api/cart - You can see your cart  
- **POST** /api/cart - Add product to cart
- **PUT** /api/cart/{item_id} - Update quantity  
- **DELETE** /api/cart/{item_id} - Remove product from cart  

---

## Database Scheme

![Database Scheme](Scheme.png)

---

## Tech Stack
- **Backend**: Python Django  
- **Database**: SQLite
- **Frontend**: JS framework  
"""

