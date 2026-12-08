import time
import random
import string
import matplotlib.pyplot as plt

def generate_random_string(length=8):
    return ''.join(random.choices(string.ascii_lowercase, k=length))

# Benchmarking Configuration
dataset_sizes = [10, 50, 100, 200, 400, 600, 800, 1000]
custom_table_times = []
built_in_dict_times = []

for size in dataset_sizes:
    # Generate test keys and values
    test_keys = [generate_random_string() for _ in range(size)]
    test_vals = [random.randint(1, 10000) for _ in range(size)]

    # Setup structures
    custom_hash_table = HashTable(capacity=size*2, alpha=0.75)
    python_builtin_dict = {}

    # Populate data
    for k, v in zip(test_keys, test_vals):
        custom_hash_table.insert(k, v)
        python_builtin_dict[k] = v

    # 1. Benchmark Custom HashTable Searches
    start_time = time.perf_counter()
    for key in test_keys:
        _ = custom_hash_table.search(key)
    end_time = time.perf_counter()
    custom_table_times.append((end_time - start_time) * 1000)  # milliseconds

    # 2. Benchmark Python Built-In dict Searches
    start_time = time.perf_counter()
    for key in test_keys:
        _ = python_builtin_dict[key]
    end_time = time.perf_counter()
    built_in_dict_times.append((end_time - start_time) * 1000)  # milliseconds

# Plotting empirical Big-O Performance Curves
plt.figure(figsize=(10, 6))
plt.plot(dataset_sizes, custom_table_times, label='Custom Linear Probing HashTable', marker='o', color='crimson')
plt.plot(dataset_sizes, built_in_dict_times, label='Python Built-In dict (C-optimized)', marker='s', color='navy')
plt.title('Lookup Performance & Scaling Complexity (O(1) Average)')
plt.xlabel('Dataset Size (Number of Elements)')
plt.ylabel('Total Search Time (milliseconds)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.show()

import time
import random
import string
import matplotlib.pyplot as plt

def generate_random_string(length=8):
    return ''.join(random.choices(string.ascii_lowercase, k=length))

# Benchmark insertion latency step-by-step to catch O(N) resize spikes
num_elements = 500
test_keys = [generate_random_string() for _ in range(num_elements)]
test_vals = [random.randint(1, 10000) for _ in range(num_elements)]

# Initialize custom HashTable with small capacity to force frequent resizes
custom_table = HashTable(capacity=8, alpha=0.5)
insertion_times = []
resize_points = []

current_capacity = custom_table.capacity

for i, (k, v) in enumerate(zip(test_keys, test_vals)):
    start_time = time.perf_counter_ns()  # Nanoseconds for microsecond resolution
    custom_table.insert(k, v)
    end_time = time.perf_counter_ns()

    elapsed_us = (end_time - start_time) / 1000.0  # Convert to microseconds
    insertion_times.append(elapsed_us)

    # Check if a resize just occurred
    if custom_table.capacity > current_capacity:
        resize_points.append((i, elapsed_us, custom_table.capacity))
        current_capacity = custom_table.capacity

# Plotting individual insertion latency and marking resize triggers
plt.figure(figsize=(12, 6))
plt.plot(range(num_elements), insertion_times, label='Single Insertion Time', color='darkorange', alpha=0.7)

# Highlight resize events
for idx, val, new_cap in resize_points:
    plt.scatter(idx, val, color='red', s=100, zorder=5, label=f'Resize Event (New Cap: {new_cap})' if idx == resize_points[0][0] else "")
    plt.annotate(f'Cap: {new_cap}', (idx, val), textcoords="offset points", xytext=(10,10), ha='center', fontweight='bold', color='red')

plt.title('Insertion Profile: Catching Amortized O(1) vs. O(N) Resize Spikes')
plt.xlabel('Insertion Index (Time Progression)')
plt.ylabel('Insertion Overhead (Microseconds)')
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()
plt.show()
