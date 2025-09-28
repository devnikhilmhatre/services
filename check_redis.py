#!/usr/bin/env python3

import redis

def check_redis():
    try:
        r = redis.Redis(
            host="localhost",
            port=6379,
            socket_connect_timeout=3
        )
        r.ping()
        print("SUCCESS")
    except Exception as e:
        print("FAILED")

if __name__ == "__main__":
    check_redis()