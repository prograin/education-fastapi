from sqlalchemy.orm import Session
from app.models.product import Product
from sqlalchemy import insert
from app.db.session import sessionLocal


def create_products_seed():
    db: Session = sessionLocal()
    stmt = insert(Product).values([
        {
            "name": "Wireless Headphones",
            "description": "Noise-cancelling wireless headphones with 30-hour battery life.",
            "price": 89.99,
            "stock": 25,
        },
        {
            "name": "Mechanical Keyboard",
            "description": "RGB mechanical keyboard with blue switches and compact layout.",
            "price": 74.50,
            "stock": 18,
        },
        {
            "name": "Gaming Mouse",
            "description": "Lightweight gaming mouse with adjustable DPI and six programmable buttons.",
            "price": 39.99,
            "stock": 42,
        },
        {
            "name": "USB-C Hub",
            "description": "7-in-1 USB-C hub with HDMI, USB 3.0, SD card and power delivery.",
            "price": 29.95,
            "stock": 31,
        },
        {
            "name": "Laptop Stand",
            "description": "Adjustable aluminum laptop stand suitable for laptops up to 17 inches.",
            "price": 45.00,
            "stock": 12,
        },
        {
            "name": "Smart LED Lamp",
            "description": "Wi-Fi enabled LED desk lamp with adjustable brightness and color temperature.",
            "price": 34.99,
            "stock": 27,
        },
        {
            "name": "Portable SSD 1TB",
            "description": "Compact external SSD with 1TB storage and USB-C connectivity.",
            "price": 109.99,
            "stock": 9,
        },
        {
            "name": "Webcam Full HD",
            "description": "1080p webcam with built-in microphone and automatic light correction.",
            "price": 59.90,
            "stock": 16,
        },
        {
            "name": "Bluetooth Speaker",
            "description": "Portable Bluetooth speaker with waterproof design and 12-hour battery.",
            "price": 49.99,
            "stock": 22,
        },
        {
            "name": "Wireless Charger",
            "description": "Fast wireless charging pad compatible with modern Qi-enabled smartphones.",
            "price": 24.99,
            "stock": 35,
        },
    ])

    db.execute(stmt)
    db.commit()

    db.close()
