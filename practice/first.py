import qrcode

data = {
    'url': 'https://www.coplur.com/home',
    'name': 'Coplur',
    'description': 'Coplur is a platform that provides programming courses and resources for learners of all levels.'
}

qr = qrcode.QRCode(version=1, box_size=10, border=5)
qr.add_data(data['url'])
qr.make(fit=True)
img = qr.make_image(fill='black', back_color='white')
img.save('coplur_qr.png')

import cv2

image = cv2.imread('coplur_qr.png')
detector = cv2.QRCodeDetector()
data, vertices_array,binary_qrcode = detector.detectAndDecode(image)
if vertices_array is not None and data:
    print("Decoded data:", data)
else:
    print("QR code not detected.")