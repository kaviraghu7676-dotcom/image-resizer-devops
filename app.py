from PIL import Image

def resize_image(input_file, output_file):
    image = Image.open(input_file)
    image = image.resize((300, 300))
    image.save(output_file)
    print("Image resized successfully!")

resize_image("input.jpg", "output.jpg")
