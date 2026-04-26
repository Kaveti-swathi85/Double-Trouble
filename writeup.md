Double Trouble - Writeup

Analysis:
We are given a Base64 encoded string.

Step 1:
Decode the string using Base64.

Step 2:
The output is still encoded, so decode again.

Result:
hello_ctf_player

Final Flag:
flag{hello_ctf_player}

Python Solution:

import base64

encoded = "VTJGc2RHVmtYMStkR0Z6ZEhKcGJtY3VZMjl0TDJGMFlTNWpiMjB2Y0hKdmRHOXNiM2N1WTI5dEwybHpMbkJvY0M1amIyMHZjM1J5YVc1bkx6RXhNREF6T0RjeE5qRXlNVEV3T0RVeU1Eaz0="

step1 = base64.b64decode(encoded)
step2 = base64.b64decode(step1)

print(step2.decode())

Learning:
- Base64 decoding
- Multi-layer encoding
- Using Python for CTF solving