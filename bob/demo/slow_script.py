"""
Intentionally slow script for Bob optimization demo
"""
import time

def process_data():
    """Simulate slow data processing"""
    print("Processing batch 1...")
    time.sleep(5)  # Unnecessary delay
    
    print("Processing batch 2...")
    time.sleep(5)  # Unnecessary delay
    
    print("Processing batch 3...")
    time.sleep(5)  # Unnecessary delay
    
    # Inefficient loop
    result = []
    for i in range(1000):
        for j in range(1000):
            result.append(i * j)  # Nested loops creating huge list
    
    print("Processing batch 4...")
    time.sleep(5)  # Unnecessary delay
    
    print("Done!")
    return len(result)

if __name__ == "__main__":
    print("Starting data processing...")
    count = process_data()
    print(f"Processed {count} items")
