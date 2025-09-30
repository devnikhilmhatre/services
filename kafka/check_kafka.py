#!/usr/bin/env python3

from kafka import KafkaProducer, KafkaConsumer
import socket

def check_kafka():
    try:
        # Check if Kafka port is open
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(3)
        result = sock.connect_ex(('localhost', 9092))
        sock.close()

        if result != 0:
            print("FAILED")
            return

        # Try to create a producer to test connectivity
        producer = KafkaProducer(
            bootstrap_servers=['localhost:9092'],
            request_timeout_ms=3000,
            api_version_auto_timeout_ms=3000
        )
        producer.close()
        print("SUCCESS")
    except Exception as e:
        print("FAILED")

if __name__ == "__main__":
    check_kafka()