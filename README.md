#  Secure Password Generator

A simple Python program that generates secure random passwords using Python's built-in `secrets` module.

DIFERENT VERSIONS IN A NEW BRANCH!!!!

## Features

- Generates cryptographically secure passwords.
- Uses uppercase and lowercase letters.
- Includes numbers.
- Includes punctuation symbols.
- Easy to modify the password length.

## Requirements

- Python 3.6 or newer

## Installation

1. Clone the repository:

```bash
git clone https://github.com/LInux456-lang/CREATE-SECURE-PASSWORD.git
```

2. Enter the project folder:

```bash
cd CREATE-SECURE-PASSWORD
```

## Usage

Run the script with:

```bash
python password_generator.py
```

The program will output something similar to:

```text
------CREATING SECURE PASSWORD------
------------------------------------

Your password is: *******************
```

## Configuration

To change the password length, edit this line in the code:

```python
length = 9
```

For example:

```python
length = 16
```

#The default is 20 characters.

## How it works

The program creates a character pool containing:

- Uppercase letters (`A-Z`)
- Lowercase letters (`a-z`)
- Numbers (`0-9`)
- Symbols (`!"#$%&'()*+,-./:;<=>?@[\\]^_\`{|}~`)

It then uses Python's `secrets.choice()` to securely select random characters from this pool.

Unlike the `random` module, `secrets` is designed for generating passwords and other security-sensitive data.

## Project Structure

```
.
├── password_generator.py
└── README.md
```

## License

This project is licensed under the MIT License.

## Author

Created by **Llinux456-lang**
