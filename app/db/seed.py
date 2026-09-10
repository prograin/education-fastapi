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
        {
            "name": "Ergonomic Office Chair",
            "description": "Adjustable office chair with lumbar support and breathable mesh back.",
            "price": 159.99,
            "stock": 8,
        },
        {
            "name": "4K Monitor 27 Inch",
            "description": "Ultra HD monitor with slim bezels, HDR support and adjustable stand.",
            "price": 289.99,
            "stock": 11,
        },
        {
            "name": "Noise Cancelling Earbuds",
            "description": "Compact wireless earbuds with active noise cancellation and charging case.",
            "price": 79.99,
            "stock": 24,
        },
        {
            "name": "Smart Fitness Watch",
            "description": "Fitness watch with heart-rate tracking, GPS and sleep monitoring.",
            "price": 129.50,
            "stock": 17,
        },
        {
            "name": "Tablet 10 Inch",
            "description": "Lightweight tablet with full HD display, 64GB storage and long battery life.",
            "price": 199.99,
            "stock": 14,
        },
        {
            "name": "Action Camera",
            "description": "Waterproof action camera with 4K recording and image stabilization.",
            "price": 149.95,
            "stock": 19,
        },
        {
            "name": "Streaming Microphone",
            "description": "USB condenser microphone with desk stand and built-in mute control.",
            "price": 69.99,
            "stock": 21,
        },
        {
            "name": "Graphics Tablet",
            "description": "Digital drawing tablet with pressure-sensitive pen and shortcut keys.",
            "price": 84.99,
            "stock": 13,
        },
        {
            "name": "Mini Projector",
            "description": "Portable projector with HDMI input, built-in speaker and 1080p support.",
            "price": 119.99,
            "stock": 10,
        },
        {
            "name": "Smart Doorbell",
            "description": "Video doorbell with motion detection, two-way audio and night vision.",
            "price": 99.99,
            "stock": 15,
        },
        {
            "name": "Mesh Wi-Fi Router",
            "description": "Dual-band mesh router for reliable whole-home wireless coverage.",
            "price": 139.99,
            "stock": 16,
        },
        {
            "name": "Electric Kettle",
            "description": "Stainless steel electric kettle with temperature control and auto shut-off.",
            "price": 42.99,
            "stock": 28,
        },
        {
            "name": "Air Purifier",
            "description": "Compact air purifier with HEPA filter and quiet night mode.",
            "price": 129.99,
            "stock": 12,
        },
        {
            "name": "Robot Vacuum",
            "description": "Smart robot vacuum with app control, scheduling and automatic charging.",
            "price": 229.99,
            "stock": 7,
        },
        {
            "name": "Digital Photo Frame",
            "description": "Wi-Fi photo frame with cloud albums and automatic slideshow mode.",
            "price": 89.50,
            "stock": 20,
        },
        {
            "name": "Travel Power Adapter",
            "description": "Universal travel adapter with USB-A and USB-C charging ports.",
            "price": 27.99,
            "stock": 33,
        },
        {
            "name": "Portable Power Bank",
            "description": "20000mAh power bank with fast charging and dual USB outputs.",
            "price": 44.99,
            "stock": 26,
        },
        {
            "name": "Laptop Backpack",
            "description": "Water-resistant backpack with padded laptop sleeve and organizer pockets.",
            "price": 54.99,
            "stock": 23,
        },
        {
            "name": "Smart Thermostat",
            "description": "Programmable thermostat with Wi-Fi control and energy usage reports.",
            "price": 119.50,
            "stock": 9,
        },
        {
            "name": "HDMI Capture Card",
            "description": "USB capture card for streaming and recording HDMI video sources.",
            "price": 36.99,
            "stock": 18,
        },
    ])

    db.execute(stmt)
    db.commit()

    db.close()
