import qrcode
import sys
from FileTypes.standard import text, image

def iterations(data, size: int):
    memoria= 3000
    if type(data) is str:
        cant=int(size/memoria)
        for i in range(cant):
            qr = qrcode.QRCode(
                version=40,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(data[i*memoria:(i+1)*memoria])
            qr.make(fit=False)
            img = qr.make_image(fill_color="black", back_color="white")
            img.save(f"qrcodes/txt_test{i}.png")

    elif type(data) is list:
        return


data, size = text(r"source\test.txt")
print(f"Data length: {size} characters")
iterations(data, size)