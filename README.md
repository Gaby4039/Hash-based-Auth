# 🔐 Cryptographic Hash Authentication System

A Python-based user registration and authentication application that uses **MD5 hashing** to store passwords and explores security mechanisms against brute-force attacks.

## 📌 Project Overview

This project was developed as part of a cybersecurity assignment focused on cryptographic hashing, password authentication, and password security.

The application allows users to register accounts and authenticate using their credentials. Instead of storing passwords in plaintext, the system applies the MD5 hashing algorithm before saving them to a local text file.

The project also explores the vulnerabilities of MD5 and investigates techniques to reduce the effectiveness of brute-force attacks.

## 🎯 Objectives

The main objectives of this project are:

- Implement a user registration and authentication system.
- Apply the MD5 hashing algorithm to passwords before storage.
- Understand the differences between plaintext passwords and hashed passwords.
- Research and execute a brute-force attack against MD5 hashes.
- Measure the time required to recover four users' passwords.
- Implement a security mechanism to reduce the effectiveness of brute-force authentication attempts.

## ⚙️ System Features

### 1. User Registration

The application allows users to create accounts using a username and password.

**Registration requirements:**

- Username must contain exactly 4 characters.
- Password must contain exactly 4 characters.
- Passwords are hashed using MD5 before being stored.
- User information is saved in a local text file named `usuarios.txt`.

**Stored data format:**

Each registered account is stored as a username followed by its corresponding MD5 hash, separated by a comma.

```text
username,md5_hash
```

Example:

```text
gaby,098f6bcd4621d373cade4e832627b4f6
```

*Note: The example hash corresponds to the MD5 digest of the string `test`, not an actual account credential.*

### 2. User Authentication

When authenticating, the application requests the username and password.

The authentication process follows these steps:

1. The user enters their credentials.
2. The application applies MD5 hashing to the entered password.
3. The system reads the registered accounts from `usuarios.txt`.
4. The entered username and generated hash are compared against the stored information.
5. Access is granted only when both values match.

This approach allows the application to verify passwords without storing their original plaintext values.

## 🔑 Understanding MD5 Hashing

MD5 (Message-Digest Algorithm 5) is a cryptographic hash function that transforms input data into a fixed-length digest of **128 bits (32 hexadecimal characters)**.

Unlike encryption, hashing is designed to be a one-way process: the original input is not directly recovered through decryption.

In this project, the `hashlib` module is used to generate password hashes.

**Example implementation:**

```python
import hashlib

senha = "test"

hash_senha = hashlib.md5(
    senha.encode()
).hexdigest()

print(hash_senha)
```

The generated digest is then stored instead of the original password.

### Why Use Hashing Instead of Plaintext Storage?

Storing passwords directly in a file exposes users to credential theft if the file is accessed by an unauthorized person.

Hashing provides an additional layer of protection because the stored value is not the original password.

However, the security of this approach depends heavily on the hashing algorithm and its implementation.

**Important:** MD5 is considered cryptographically broken and is not suitable for modern password storage. Its high processing speed and lack of built-in salting make it vulnerable to brute-force and precomputed-hash attacks.

## 💥 Brute-Force Attack Research

As part of the assignment, a brute-force attack was researched and executed against the file containing the stored MD5 hashes.

### Attack Objective

The purpose of this experiment was to evaluate how easily passwords with only four characters could be recovered from their MD5 hashes.

The attack attempts to generate possible password combinations, hash each candidate using MD5, and compare the resulting digest against the target hash.

When a match is found, the original password has been identified.

### Experimental Procedure

The research involved:

1. Obtaining the file containing the stored MD5 hashes.
2. Selecting four user hashes for analysis.
3. Executing a brute-force implementation compatible with MD5.
4. Generating and testing possible password combinations.
5. Recording the time required to recover each password.
6. Organizing the results into a comparison table.

### Password Recovery Results

The assignment requires the recovery time for four users to be documented.

| User | Password Hash | Recovery Time |
|---|---|---|
| User 1 | MD5 hash | To be measured |
| User 2 | MD5 hash | To be measured |
| User 3 | MD5 hash | To be measured |
| User 4 | MD5 hash | To be measured |

*Note: Actual execution times and recovered passwords should be documented in the accompanying experimental report.*

### Why Are Short Passwords Vulnerable?

A four-character password significantly reduces the number of possible combinations an attacker needs to test.

The smaller the password search space, the easier it becomes to recover the original password through brute-force attacks.

Additionally, MD5 was designed to be computationally fast, allowing attackers to test a large number of candidate passwords in a short period.

## 🛡️ Security Solution – Brute-Force Mitigation

To reduce the possibility of successful brute-force authentication attempts, a second version of the application was implemented with an account authentication attempt limit.

### Three-Attempt Authentication Limit

The modified application allows a maximum of **three authentication attempts** during a single authentication session.

The process works as follows:

1. The user enters their username and password.
2. The application verifies the credentials.
3. If authentication fails, the attempt counter increases.
4. The user can try again while the number of attempts remains below three.
5. After three unsuccessful attempts, authentication is interrupted.

This mechanism limits repeated password guessing through the application's authentication interface.

### Security Improvement

The attempt limit introduces a basic defense against repeated online brute-force attempts.

However, it does not prevent offline brute-force attacks against the hashes stored in `usuarios.txt`.

This distinction is important:

| Attack Type | Description | Does the Three-Attempt Limit Help? |
|---|---|:---:|
| Online Brute Force | Repeatedly submits credentials through the application. | Yes, within a single authentication session. |
| Offline Brute Force | Tests password candidates directly against stolen password hashes. | No. |

A more robust authentication system would also require stronger password hashing, unique salts, secure credential management, and additional protections against repeated login attempts.

## 🛠️ Technologies and Programming Concepts

### Technologies

- **Python 3**
- **hashlib:** Used to generate MD5 password hashes.
- **os:** Used to check whether the user database file exists.
- **File Handling:** Used to store and retrieve registered credentials.

### Programming Concepts

The implementation applies fundamental programming concepts, including:

- **Variables:** Store usernames, passwords, hashes, and authentication states.
- **Conditional Statements:** Validate credentials and control application behavior.
- **While Loops:** Maintain the application menu and limit authentication attempts.
- **For Loops:** Iterate through registered users during authentication.
- **String Manipulation:** Process credentials and stored file entries.
- **File Handling:** Read and append user records to a text file.
- **Cryptographic Hashing:** Transform passwords into fixed-length MD5 digests.

## 📁 Project Structure

The assignment requires four deliverables:

```text
cryptographic-hash-authentication/
│
├── authentication.py          # Registration and authentication using MD5
├── brute_force.py             # MD5 brute-force implementation
├── secure_authentication.py   # Authentication with attempt limitation
├── usuarios.txt               # Stored usernames and password hashes
└── report.pdf                 # Experimental report and findings
```

*Note: The filenames above are suggested organizational names. The actual deliverables should follow the files submitted by the project team.*

## 🚀 Getting Started

### Prerequisites

- Python 3 installed on your computer.
- No third-party libraries are required for the authentication applications.

### Running the Application

Execute the original authentication program:

```bash
python authentication.py
```

To run the version with the three-attempt authentication limit:

```bash
python secure_authentication.py
```

The application creates or updates `usuarios.txt` when users register their accounts.

## 👥 Contributors

Developed by:

- **Giulia Sitoni**
- **Gabrielly da Silva Pereira**

## 📚 Academic Context

This project was developed as part of a university cybersecurity assignment focused on cryptographic hashing, authentication mechanisms, and password security.

The activities involved implementing an MD5-based authentication system, researching brute-force techniques, measuring password recovery times, and developing a basic countermeasure against repeated authentication attempts.

The project highlights the importance of understanding both the strengths and limitations of cryptographic mechanisms when designing authentication systems.

---

**Understanding how passwords are protected — and how attackers attempt to break that protection.** 🔐
