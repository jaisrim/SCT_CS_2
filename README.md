# SCT_CS_2 - Image Encryption Tool

## Task Description

This project is part of the **SkillCraft Technology Cyber Security Internship**.

The objective of this task is to develop a simple image encryption and decryption tool using pixel manipulation techniques. The program encrypts an image by applying a mathematical operation to each pixel and restores the original image using the same secret key.

---

## Objective

- Encrypt an image using pixel manipulation.
- Decrypt the encrypted image using the same key.
- Understand the basics of image encryption.
- Learn how pixel values can be modified using Python.

---

## Technologies Used

- Python 3
- Pillow (PIL)
- Visual Studio Code

---

## Concepts Used

- Functions
- Image Processing
- Pixel Manipulation
- RGB Color Model
- Nested Loops
- User Input
- Modulo Arithmetic
- Conditional Statements

---

## Features

- Encrypt images using a secret key
- Decrypt images using the same key
- Pixel-by-pixel encryption
- Preserves image dimensions
- Simple and beginner-friendly implementation
- Function-based code structure

---

## Project Structure

```
SCT_CS_2/
│
├── image_encryption.py
├── README.md
├── REPORT.md
├── original_image.png
├── encrypted_image.png
├── decrypted_image.png
└── screenshots/
    ├── encryption_output.png
    └── decryption_output.png
```

---

## How to Run

1. Install Pillow

```bash
pip install pillow
```

2. Run the program

```bash
python image_encryption.py
```

3. Enter

- Image Path
- Secret Key
- Encrypt (e) or Decrypt (d)

---

## Sample Output

### Encryption

```
Enter image path:
original_image.png

Enter key:
50

Enter 'e' for Encrypt or 'd' for Decrypt:
e

Image encrypted successfully!
Saved as: Encrypted_image.png
```

### Decryption

```
Enter image path:
Encrypted_image.png

Enter key:
50

Enter 'e' for Encrypt or 'd' for Decrypt:
d

Image decrypted successfully!
Saved as: Decrypted_image.png
```

---

## Encryption Workflow

```
Original Image
       │
       ▼
Load Pixels
       │
       ▼
Read RGB Values
       │
       ▼
Add Secret Key
       │
       ▼
Modulo 256
       │
       ▼
Encrypted Image
       │
       ▼
Subtract Secret Key
       │
       ▼
Original Image Restored
```

---

## Learning Outcomes

Through this project, I learned:

- Fundamentals of Image Encryption
- Pixel Manipulation
- RGB Color Representation
- Python Pillow Library
- Image Processing
- Nested Loops
- Functions
- Modulo Arithmetic
- Writing Clean Python Programs

---

## Author

**Jaisri M**

SkillCraft Technology Cyber Security Internship