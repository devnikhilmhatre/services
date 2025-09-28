#!/usr/bin/env python3

import pymongo

def check_mongo():
    try:
        client = pymongo.MongoClient(
            "mongodb://test:test@localhost:27017/",
            serverSelectionTimeoutMS=3000
        )
        client.server_info()
        client.close()
        print("SUCCESS")
    except Exception as e:
        print("FAILED")

if __name__ == "__main__":
    check_mongo()