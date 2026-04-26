import base64

# Given encoded string
encoded = "VTJGc2RHVmtYMStkR0Z6ZEhKcGJtY3VZMjl0TDJGMFlTNWpiMjB2Y0hKdmRHOXNiM2N1WTI5dEwybHpMbkJvY0M1amIyMHZjM1J5YVc1bkx6RXhNREF6T0RjeE5qRXlNVEV3T0RVeU1Eaz0="

# Step 1: Decode Base64
step1 = base64.b64decode(encoded)

# Step 2: Decode again
step2 = base64.b64decode(step1)

# Final output
decoded_message = step2.decode()

print("Decoded Message:", decoded_message)
print("Flag: flag{" + decoded_message + "}")