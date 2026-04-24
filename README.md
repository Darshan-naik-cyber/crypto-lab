# Crypto CTF Lab 🔐

A hands-on **Python-based Cryptography CTF Lab** designed for students and cybersecurity learners to practice encryption, decryption, and cryptographic attack concepts in a structured, challenge-driven environment.

This project was built as a **command-line learning platform** with optional web-based expansion for classroom training, workshops, and self-paced practice.

---

## 🚀 Features

* Multiple **CTF-style cryptography challenges**
* Covers **classical + modern cryptography**
* Beginner-friendly but extensible
* Fully **command-line driven**
* Includes:

  * challenge files
  * support files
  * encrypted artifacts
  * solution scripts
* Ideal for **training sessions, labs, and workshops**

---

## 📂 Project Structure

```bash
crypto-ctf-lab/
│
├── README.md
├── requirements.txt
├── run_lab.py
│
├── challenges/
│   ├── 01_caesar_cipher/
│   ├── 02_xor_cipher/
│   ├── 03_aes_vault/
│   ├── 04_rsa_misconfig/
│   ├── 05_hybrid_message/
│   └── 06_signature_verification/
```

---

## 🧠 Learning Objectives

This lab covers:

* Encryption & Decryption fundamentals
* Symmetric Cryptography
* Asymmetric Cryptography
* AES (Advanced Encryption Standard)
* RSA vulnerabilities
* Hybrid encryption models
* Integrity verification using hashing/signatures

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd crypto-ctf-lab
```

---

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Lab

```bash
python run_lab.py
```

You’ll see an interactive menu:

```bash
=========================================
   WELCOME TO THE CRYPTO CTF LAB
=========================================

[1] 01_caesar_cipher
[2] 02_xor_cipher
[3] 03_aes_vault
[4] 04_rsa_misconfig
[5] 05_hybrid_message
[6] 06_signature_verification
[0] Exit
```

---

## 🏁 Challenge Workflow

1. Select a challenge
2. Analyze the provided files
3. Solve manually or script your attack
4. Validate using `solution.py`
5. Recover the hidden flag

---

## 📘 Example Challenges

| Challenge              | Concept                        |
| ---------------------- | ------------------------------ |
| Caesar Cipher          | Classical cryptography         |
| XOR Cipher             | Symmetric key operations       |
| AES Vault              | Modern encryption              |
| RSA Misconfig          | Weak public-key implementation |
| Hybrid Message         | Multi-layer encryption         |
| Signature Verification | Integrity + authentication     |

---

## 🛠 Recommended Improvements

To expand this lab:

* Add scoring system
* Introduce flag submission portal
* Create difficulty levels
* Add more algorithms (DES, ECC, JWT, TLS)
* Deploy as a web-based cyber range

---

## 👨‍🏫 Use Cases

* University cybersecurity labs
* Cryptography workshops
* Capture-the-Flag training
* Security awareness programs
* Self-paced learner practice

---

## 📜 License

This project is intended for **educational purposes only**.

Use responsibly and only in authorized environments.

---

## 🤝 Contributions

Pull requests and challenge ideas are welcome.

If you improve the lab, share it with the community.

---

## ⭐ Final Note

Cryptography is best learned by breaking and building systems.

This lab helps students move from theory to practical understanding—one challenge at a time.
