import qrcode

website_url = "http://192.168.0.125:5000/home"

qr = qrcode.make(website_url)

qr.save("techsync_qr.png")

print("TechSync QR Code Generated Successfully!")