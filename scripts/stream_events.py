"""
Stream simulated e-commerce order events to a Fabric Eventstream.
Used in Module 5 — Real-Time Analytics.

Usage:
    pip install azure-eventhub
    python stream_events.py --connection-string "<YOUR_EVENTSTREAM_CONNECTION_STRING>"

The script reads streaming_events.json and sends events one-by-one with a random
delay (1-5 seconds) to simulate a live order stream. It loops continuously until
you stop it with Ctrl+C.
"""

import argparse
import json
import os
import random
import time
from datetime import datetime, timezone


def load_events(filepath: str) -> list:
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def send_events_eventhub(events: list, connection_string: str):
    """Send events via Azure Event Hubs SDK (compatible with Fabric Eventstream)."""
    from azure.eventhub import EventHubProducerClient, EventData

    producer = EventHubProducerClient.from_connection_string(connection_string)

    print(f"Connected. Streaming {len(events)} events (looping)...")
    print("Press Ctrl+C to stop.\n")

    try:
        cycle = 0
        while True:
            cycle += 1
            random.shuffle(events)
            for i, event in enumerate(events):
                # Update event_time to current time
                event["event_time"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
                event["event_id"] = f"evt-{cycle:04d}-{i:04d}"

                batch = producer.create_batch()
                batch.add(EventData(json.dumps(event)))
                producer.send_batch(batch)

                print(f"  [{event['event_time']}] Order {event['order_id']} | "
                      f"{event['product_name']} | ${event['total_amount']:.2f}")

                time.sleep(random.uniform(1, 5))
    except KeyboardInterrupt:
        print("\nStopped by user.")
    finally:
        producer.close()


def send_events_stdout(events: list):
    """Print events to stdout (for testing without an Eventstream)."""
    print("No connection string provided — printing events to stdout.")
    print("Press Ctrl+C to stop.\n")
    try:
        cycle = 0
        while True:
            cycle += 1
            random.shuffle(events)
            for i, event in enumerate(events):
                event["event_time"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
                event["event_id"] = f"evt-{cycle:04d}-{i:04d}"
                print(json.dumps(event))
                time.sleep(random.uniform(1, 5))
    except KeyboardInterrupt:
        print("\nStopped by user.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Stream e-commerce events to Fabric Eventstream")
    parser.add_argument("--connection-string", type=str, default=None,
                        help="Eventstream connection string (Event Hub compatible)")
    args = parser.parse_args()

    data_path = os.path.join(os.path.dirname(__file__), "..", "data", "streaming_events.json")
    events = load_events(data_path)

    if args.connection_string:
        send_events_eventhub(events, args.connection_string)
    else:
        send_events_stdout(events)
