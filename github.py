import qrcode 
from PIL import Image

qr = qrcode.QRCode(
                    version = 1,
                    error_correction = qrcode.constants.ERROR_CORRECT_H,
                    box_size = 30,border = 5)
qr.add_data("https://www.github.com/Bheemshen")
qr.make(fit = True)
img = qr.make_image(fill_color = "green" , back_color = "pink")
img.save("Github.png")