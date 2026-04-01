from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

class MongoDBConnection:
    def __init__(self, uri='mongodb://localhost:27017/', database='eatzy_db'):
        self.uri = uri
        self.database_name = database
        self.client = None
        self.db = None

    def connect(self):
        try:
            self.client = MongoClient(self.uri)
            # Test the connection
            self.client.admin.command('ping')
            self.db = self.client[self.database_name]
            print("Connected to MongoDB")
            return True
        except ConnectionFailure as e:
            print(f"Error connecting to MongoDB: {e}")
            return False

    def disconnect(self):
        if self.client:
            self.client.close()
            print("Disconnected from MongoDB")

    def get_collection(self, collection_name):
        if self.db:
            return self.db[collection_name]
        else:
            print("No database connection")
            return None

    def insert_document(self, collection_name, document):
        collection = self.get_collection(collection_name)
        if collection:
            try:
                result = collection.insert_one(document)
                return str(result.inserted_id)
            except Exception as e:
                print(f"Error inserting document: {e}")
                return None
        return None

    def find_documents(self, collection_name, query=None):
        collection = self.get_collection(collection_name)
        if collection:
            try:
                if query is None:
                    query = {}
                return list(collection.find(query, {'_id': 0}))
            except Exception as e:
                print(f"Error finding documents: {e}")
                return []
        return []

    def test_connection(self):
        try:
            self.client.admin.command('ping')
            return True
        except:
            return False