# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        USER = 'aacuser' 
        PASS = 'Felter925!' 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)]
        
    def __init__(self, user_name, password):
        #overloaded method to take in a user_name and password instead 
        USER = user_name 
        PASS = password 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        try:
            self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
            self.database = self.client['%s' % (DB)] 
            self.collection = self.database['%s' % (COL)]
            
            self.connected = True
            self.connection_status = "Login Successful!"
        except OperationFailure:
            self.connected = False
            self.connection_status = "Username or Password is incorrect."
        except ConnectionFailure:
            self.connected = False
            self.connection_status = "Failed to connected to MongoDB."
        

    # Create a method to return the next available record number for use in the create method
    def get_next_record_number(self):
        try:
            #limiting one, but it still returns an array/list
            recent_doc_list = list(self.database.animals.find().sort("_id", -1).limit(1))
            
            #if it is empty the record number available is 1
            if len(recent_doc_list) == 0:
                return 1
            
            #get the most recent document
            most_recent_doc = recent_doc_list[0]
            
            #return the next number
            return most_recent_doc[""] + 1
        
        except Exception as e:
            print("Error getting the next record number: ", e)
            return None
            
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        try:
            if data is not None: 
                #set the record number for some reason it is an empty string currently
                next_record_number = self.get_next_record_number()
                
                #set it if not empty
                if next_record_number is None:
                    raise Exception("No record number returned to persist a document")
                data[""] = next_record_number

                # persist the document
                result = self.database.animals.insert_one(data)  # data should be dictionary             

                #guard clause to check if we successfully saved the record
                if result.inserted_id:
                    return True
                
                #default behavior if the document wasn't inserted
                raise Exception("Document failed to save")
            else: 
                raise Exception("Nothing to save, because data parameter is empty")
        except Exception as e:
            print("An error occurred while creating a document: ", e)
            return False

    # Create method to implement the R in CRUD.
    def read(self, query):
        try:
            if query is not None:
                
                #find the dictionary query of key/value pairs
                result = list(self.database.animals.find(query))

                return result
            else:
                raise Exception("query is required")
        except Exception as e:
            print("An error occured while reading documents: ", e)
            return []
        
    #Method to Update documents in the mongo database.
    def update(self, query, data):
        try:
            if data is not None and query is not None:
                
                #update any document that matches the query
                result = self.database.animals.update_many(
                    query,
                    {"$set": data}
                )
                
                #return the number of modified records
                return result.modified_count
            else:
                raise Exception("query and data parameters are required for updates")
        except:
            print("An error occured while updating documents: ", e)
            return 0;
        
    #method to delete documents in the mongo database
    def delete(self, query):
        try:
            if query is not None:
                
                #delete any document that mathces the query
                result = self.database.animals.delete_many(query)
                
                #return the amount of documents deleted
                return result.deleted_count
            else:
                raise Exception("query parameter is required to delete documents")
        except:
            print("An error occured while deleteing documents: ", e)
            return 0;