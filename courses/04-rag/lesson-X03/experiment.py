from io import BytesIO
stream = BytesIO()
stream.write("A7".encode())
stream.seek(0)
print(stream.read().decode())
print(list(enumerate(["N2"],1)))
