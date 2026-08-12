# Encryption & Decryption Program

## 📌 Description

A simple Python program that demonstrates **encryption and decryption** using a randomized substitution cipher.

The program creates a list of characters containing letters, numbers, punctuation, and spaces. It then creates a shuffled copy of that list and uses the shuffled version as the encryption key.

## ⚙️ How It Works

### 1. Create the character set

The program combines:

* Spaces
* Uppercase and lowercase letters
* Numbers
* Punctuation

### 2. Generate the key

A copy of the character list is created and shuffled randomly:

```python
key = chars.copy()
random.shuffle(key)
```

> `random.shuffle()` changes the list directly and returns `None`.

### 3. Encryption

For every character in the original text:

1. Find its index in `chars`.
2. Get the character at the same index from `key`.
3. Add it to the encrypted text.

### 4. Decryption

For every character in the encrypted text:

1. Find its index in `key`.
2. Get the character at the same index from `chars`.
3. Reconstruct the original text.

## ▶️ How to Run

Make sure Python is installed, then run:

```bash
python main.py
```

The program will ask you to enter text to encrypt and then text to decrypt.

## 💡 Example

```text
enter the text you want to encrypt >> I LOVE YOU
I LOVE YOU
[encrypted text]
```

The encrypted output will be different each time because the key is randomly shuffled.

## 🛠️ Technologies Used

* Python
* `string` module
* `random` module
* Lists
* Loops
* String indexing
* `.index()`
* `random.shuffle()`

## ⚠️ Important Note

This project is intended for **learning purposes**. It demonstrates the basic idea of substitution-based encryption, but it is **not secure enough for protecting real sensitive data**.

## 🎯 Learning Goals

This project helps practice:

* Lists and list copying
* Randomization
* Loops
* String manipulation
* Indexing
* Encryption/decryption concepts
* Python modules and functions
