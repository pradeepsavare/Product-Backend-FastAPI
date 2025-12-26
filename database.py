from pymongo import MongoClient

# connect to mongodb
client = MongoClient("yourdblink")

# database
db = client["product_db"]

# collection
product_collection = db["products"]
