import secrets
to_encode=input("what would you like to encode? ")
bto_encode="".join(f"{ord(char):08b}" for char in to_encode)
print(f"Binary of {to_encode} is {bto_encode}")
c1="".join(str(secrets.randbits(1)) for _ in bto_encode)
print(f"Random key is {c1}")
xor_result=int(bto_encode,2)^int(c1,2)
c2=f"{xor_result:0{len(bto_encode)}b}"
print(f"Ciphertext is {c2}")
comfirm=int(c1,2)^int(c2,2)
print(f"Decrypted binary is {comfirm:0{len(bto_encode)}b}")
dcomfirm="".join(chr(int(f"{comfirm:0{len(bto_encode)}b}"[i:i+8],2)) for i in range(0,len(bto_encode),8))
print(f"Decrypted text is {dcomfirm}")
print(f"Copy this: [{c1},{c2}] to decrypt the message")