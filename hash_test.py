# Test Standalone Hash Table, with NEW functions
tb = HashTable(capacity=8, alpha=0.5)
tb.insert("apple", 10)
tb.insert("banana", 20)
tb.insert("apricot", 30)  # Likely triggers collisions/resize

print("=== Standalone HashTable Metrics (C-to-Python Bootstrap) ===")
print(f"Active Table Size: {tb.size}")
print(f"Current Table Capacity: {tb.capacity}")
print(f"New function (get_collision_count) output: {tb.get_collision_count()} probes")
print(f"New function (load_factor_history) output: {tb.load_factor_history}")
