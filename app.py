from pymongo import MongoClient, DESCENDING, ASCENDING
from bson import json_util

connection = "localhost:27017"

#connects to mongo db server 
client = MongoClient("mongodb://" + connection + "/")

#connects to my database
db = client["air_bnb_listing_info"]
#connects to my collection (the listing info) within the database
collection = db["listing"]

#----------------------------question 1: print 3 documents in any order

# find is like a query search and limit is well... limit
def question1():
    q1Data = list(collection.find().limit(3))

    # opens the question 1 file return then writes the resulting data into the file
    with open("returnData/question1Return.json", "w") as write_file:   
        write_file.write(json_util.dumps(q1Data, indent=4))
    
#----------------------------question 2: same as question 1 but with 10 documents
def question2():
    q2Data = list(collection.find().limit(10))
    
    with open("returnData/question2Return.json", "w") as write_file:
        write_file.write(json_util.dumps(q2Data, indent=4))
        
#----------------------------question 3: return all listings from 2 hosts that are super hosts
def question3():    
    # nested order: list, find, query1, list of sub queries with $or, sub query 
    
    # list: just returns the data in list format with json inside instead of one massive json 
    # find: Like SELECT in sql
    # first {} in find: is a condition query where it must be true for the data to be gathered
    # [] next to "$or": similar to sql like "where (condition1 OR condition2 OR etc...) ""
    # {} with above: is conditions1/2 etc within the or statement
    
    # this in sql is: "SELECT * FROM db WHERE (host_id = 13660 OR host_id = 101653)"
    data = list( collection.find( { "$or":[ {"host_id":13660},{"host_id":101653} ] } ) )
    
    # funnily enough there is only two documents that is returned from those two host_id's
    with open("returnData/question3Return.json", "w") as write_file:
        write_file.write(json_util.dumps(data, indent=4))
        
#----------------------------question 4:
def question4():
    # this in sql is: "SELECT host_name FROM db WHERE UNIQUE "host_name"" (i think thats how you do it in sql)
    data = list(collection.distinct("host_name"))
    
    with open("returnData/question4Return.json", "w") as write_file:
        write_file.write(json_util.dumps(data, indent=4))
        
#----------------------------question 5:
def question5():
    # sql: SELECT * FROM db WHERE beds > 2 AND NGC = "Latina" ORDER BY RSR DESCENDING
    data = list(collection.find({"$and":[
            {"beds": {"$gt" : 2} },
            {"neighbourhood_group_cleansed": "Latina"}
        ]}).sort("review_scores_rating",DESCENDING))
    
    with open("returnData/question5Return.json", "w") as write_file:
        write_file.write(json_util.dumps(data, indent=4))
        
#----------------------------question 6:
def question6():
    # sql: i don't even wana try
    # $group is like SELECT attribute1, attribute 2, etc WHERE 
    # aggregate is like how we have multiple sections in sql like GROUP BY, WHERE, ORDER BY, etc
    data = list(collection.aggregate([
            {
                "$group":{ 
                    "_id":"$host_id", 
                    "count": { "$sum" :1 }
                }
            }
        ]))
    
    with open("returnData/question6Return.json", "w") as write_file:
        write_file.write(json_util.dumps(data, indent=4))
        
#----------------------------question 7:
def question7():
    data = list(collection.aggregate([
        {
            "$group":{
                "_id":"$neighbourhood",
                "avgRating": {"$avg": "$review_scores_rating"}
        }},
        {
            "$match": {"avgRating": {"$gte": 95}}
        },
        {
            "$sort": {"avgRating":-1}
        }
    ]))
    
    with open("returnData/question7Return.json", "w") as write_file:
        write_file.write(json_util.dumps(data, indent=4))

#----------------------------question handler:

#question1()
#question2()
#question3()
#question4()
#question5()
#question6()
#question7()
