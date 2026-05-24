# import qrcode

# data=input("enter url or link here:")

# qr= qrcode.make(data)

# save_name=input("enter name what you want to give the QR:")

# qr.save(save_name+".png")

# print("QR Code Generated Successfully!")

import qrcode

qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=5
)

#taking url user input
data=input("enter url or link here:")

#add data to qr
qr.add_data(data)
qr.make(fit=True)

#taking color of QR code 

f_color= input("Enter Fill_colour of Qr code:")
b_color= input("Enter back_colour of Qr code:")

#making qr code colorfull

img=qr.make_image(fill_color=f_color,back_color=b_color)
#save name users

save_name=input("enter name what you want to give the QR:")
#save

img.save(save_name+".png")


