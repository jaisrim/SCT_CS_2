from PIL import Image

def encrypt_image(image_path, key):
    image = Image.open(image_path)

    pixels = image.load()
    width, height = image.size

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]

            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

            pixels[x, y] = (r, g, b)

    image.save("Encrypted_image.png")
    print("Image encrypted successfully!")
    print("Saved as: Encrypted_image.png")


def decrypt_image(image_path, key):
    image = Image.open(image_path)

    pixels = image.load()
    width, height = image.size

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]

            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

            pixels[x, y] = (r, g, b)

    image.save("Decrypted_image.png")
    print("Image decrypted successfully!")
    print("Saved as: Decrypted_image.png")


image_path = input("Enter image path: ")
key = int(input("Enter encryption/decryption key: "))
option = input("Enter 'e' for Encrypt or 'd' for Decrypt: ").lower()

if option == "e":
    encrypt_image(image_path, key)

elif option == "d":
    decrypt_image(image_path, key)

else:
    print("Invalid option!")
