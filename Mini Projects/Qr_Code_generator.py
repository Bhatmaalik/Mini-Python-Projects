import qrcode
text = input("Enter the text or URL to generate QR code: ")
filename ="C:\\Users\\abdul\\qrcode.png"
qr = qrcode.make(text)
qr.save(filename)
print(f"QR code generated and saved as {filename}")