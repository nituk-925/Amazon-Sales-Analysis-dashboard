import pandas as pd
import random

products = [
    "Wireless Mouse","Gaming Keyboard","Bluetooth Speaker","Smart Watch",
    "Laptop Stand","USB Cable","Headphones","Power Bank","Phone Cover",
    "LED Monitor","Printer","SSD","Webcam","Router","Tablet",
    "Microphone","Projector","Smart TV","Mechanical Keyboard",
    "Mouse Pad","Earbuds","Laptop","Monitor","Charger",
    "Camera","Tripod","Smartphone","Hard Disk","Graphics Card","Pendrive"
]

brands = [
    "Samsung","Sony","HP","Dell","Lenovo",
    "Asus","Apple","Boat","JBL","Logitech"
]

categories = [
    "Electronics",
    "Computer",
    "Mobile",
    "Accessories"
]

cities = [
    "Delhi","Mumbai","Kolkata","Bengaluru",
    "Hyderabad","Chennai","Patna","Lucknow"
]

months = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

data = []

for i in range(1,10001):

    product = random.choice(products)
    brand = random.choice(brands)
    category = random.choice(categories)
    city = random.choice(cities)
    month = random.choice(months)

    price = random.randint(500,50000)
    discount = random.randint(5,70)
    rating = round(random.uniform(3.0,5.0),1)
    reviews = random.randint(100,10000)
    stock = random.randint(20,500)
    sales = random.randint(100,5000)

    revenue = price * sales

    data.append([
        i,
        product,
        brand,
        category,
        city,
        month,
        price,
        discount,
        rating,
        reviews,
        stock,
        sales,
        revenue
    ])

df = pd.DataFrame(data, columns=[
    "Product_ID",
    "Product_Name",
    "Brand",
    "Category",
    "City",
    "Month",
    "Price",
    "Discount",
    "Rating",
    "Reviews",
    "Stock",
    "Sales",
    "Revenue"
])

df.to_csv("amazon.csv", index=False)

print("✅ Professional Amazon Dataset Created Successfully!")