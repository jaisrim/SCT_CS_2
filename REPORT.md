# Project Report

# SkillCraft Technology Cyber Security Internship

## Task 2 - Image Encryption Tool

---

## Project Title

**Image Encryption and Decryption using Pixel Manipulation**

---

## Objective

The objective of this project is to develop a simple image encryption and decryption tool using Python. The program encrypts an image by modifying the RGB values of every pixel using a secret key and restores the original image by applying the reverse operation.

---

## Problem Statement

Design and implement a Python application that encrypts and decrypts digital images using pixel manipulation techniques. The application should:

- Read an image
- Modify pixel values
- Encrypt the image
- Restore the original image using the same key

---

## About Image Encryption

Image encryption is the process of converting an original image into an unreadable format to protect it from unauthorized access.

In this project, every pixel's RGB value is modified using a mathematical operation with a secret key.

Encryption Formula:

(R + Key) % 256

(G + Key) % 256

(B + Key) % 256

Decryption Formula:

(R - Key) % 256

(G - Key) % 256

(B - Key) % 256

---

## Algorithm

### Encryption

1. Read the image.
2. Read the secret key.
3. Load image pixels.
4. Traverse every pixel.
5. Extract RGB values.
6. Add the key to every RGB component.
7. Apply modulo 256.
8. Store the modified pixel.
9. Save the encrypted image.

### Decryption

1. Read the encrypted image.
2. Read the secret key.
3. Load image pixels.
4. Traverse every pixel.
5. Extract RGB values.
6. Subtract the key from every RGB component.
7. Apply modulo 256.
8. Store the modified pixel.
9. Save the decrypted image.

---

## Python Concepts Used

- Functions
- Pillow (PIL)
- Image Processing
- Pixel Manipulation
- RGB Color Model
- Nested Loops
- User Input
- Conditional Statements
- Modulo Operator (%)

---

## Functions Implemented

### encrypt_image(image_path, key)

Encrypts the image by modifying each pixel's RGB values using the provided key.

### decrypt_image(image_path, key)

Decrypts the encrypted image and restores the original image using the same key.

---

## Features

- Image Encryption
- Image Decryption
- Pixel-by-Pixel Processing
- RGB Manipulation
- Function-Based Programming
- Easy to Understand
- Beginner Friendly

---

## Sample Test Case

### Input

```
Image:
original_image.png

Key:
50

Option:
e
```

### Output

```
Image encrypted successfully!
Saved as: Encrypted_image.png
```

---

### Input

```
Image:
Encrypted_image.png

Key:
50

Option:
d
```

### Output

```
Image decrypted successfully!
Saved as: Decrypted_image.png
```

---

## Workflow

```
Original Image
       │
       ▼
Open Image
       │
       ▼
Load Pixels
       │
       ▼
Read RGB Values
       │
       ▼
Apply Encryption / Decryption Formula
       │
       ▼
Modify Pixels
       │
       ▼
Save New Image
```

---

## Challenges Faced

- Understanding image pixels.
- Learning RGB color values.
- Using the Pillow library.
- Processing every pixel using nested loops.
- Applying modulo arithmetic correctly.
- Designing separate encryption and decryption functions.

---

## Learning Outcomes

Through this project, I learned:

- Image encryption fundamentals.
- Image processing using Python.
- Pixel manipulation.
- RGB color representation.
- Pillow library.
- Nested loops.
- Functions.
- Modulo arithmetic.
- Writing reusable Python code.

---

## Conclusion

This project demonstrates a simple image encryption and decryption technique using pixel manipulation. By modifying the RGB values of each pixel with a secret key, the image is securely transformed and later restored using the reverse operation. This project strengthened my understanding of image processing, Python programming, and the fundamentals of data protection techniques.

---

## Author

**Jaisri M**

SkillCraft Technology Cyber Security Internship