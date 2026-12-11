# Day 5 - Tests - PDF Week 1 Move On Check

def clean_title(title):
    cleaned = title.strip()
    if cleaned == "":
        return "FLAG: Blank Title"
    return cleaned

# Test 1 - Normal ticket
result1 = clean_title(" VPN keeps dropping ")
print(f"Test 1: {result1}")
assert result1 == "VPN keeps dropping", "Test 1 Failed"
print("Test 1 Passed!")

# Test 2 - Blank ticket
result2 = clean_title("   ")
print(f"Test 2: {result2}")
assert result2 == "FLAG: Blank Title", "Test 2 Failed"
print("Test 2 Passed!")

# Test 3 - Extra spaces both sides
result3 = clean_title("  Wifi issue  ")
print(f"Test 3: {result3}")
assert result3 == "Wifi issue", "Test 3 Failed"
print("Test 3 Passed!")

print("Day 5 Done! Week 1 Complete!")