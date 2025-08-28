import pyqrcode
import png

print('Enter 1 for text ->')
# print('Enter 2 for text file->')

n = int(input('Enter your choice->'))


if n==1:
    content = input('Enter your text here ->')
else: 
    loc = input('Enter the path here ->')
    with open(loc) as file:
        content = file.read()
        



name = input('Enter image name ->')

qr = pyqrcode.create(content)
qr.png(name+'.png', scale=5)
print('Sucess')

