from PIL import Image
import pytesseract

image_input = "image_2.png"      # keeping the image in a variable
image_open = Image.open(image_input)   # opening the image with a built-in function called Image.open
text = pytesseract.image_to_string(image_open)  # for extracting text from an image pytesseract

print(text)
