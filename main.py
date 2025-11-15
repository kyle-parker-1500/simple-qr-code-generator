import qrcode

data = "https://www.youtube.com/channel/UC6vIdc9A4_7XvQERTUTBBvw"

qr = qrcode.QRCode(version=1, box_size=10, border=5)

qr.add_data(data)

qr.make(fit=True)
img = qr.make_image(fill_color = 'red', back_color = 'white')

img.save('X:/coding/python/qr_code/customizedyt.png')
