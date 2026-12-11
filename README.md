# Digital Signature System

<div align="center">

![Django](https://img.shields.io/badge/django-5.1.4-green?style=for-the-badge&logo=django&color=green)
![Python](https://img.shields.io/badge/python-3.12-yellow?style=for-the-badge&logo=python)
![PostgreSQL](https://img.shields.io/badge/postgresql-16-blue?style=for-the-badge&logo=postgresql&logoColor=white)
![JQuery](https://img.shields.io/badge/jquery-3.7.1-blue?style=for-the-badge&logo=jquery)
![BootStrap](https://img.shields.io/badge/bootstrap-5.3.3-purple?style=for-the-badge&logo=bootstrap)
![Docker](https://img.shields.io/badge/Docker-Compose-blue?style=for-the-badge&logo=docker)

</div>

## Description

Web system to digitally sign files, verify signatures, and manage cryptographic key pairs for each user. The system is built using Django framework, PostgreSQL database, and Docker for containerization.

This project was created as a project for the course "Web Systems Development" (DSW) at the University Veracruzana. The system allows users to register an account with an automatic ECDSA key pair, sign files with their private key, verify the authenticity of a signed file using another user's public key, and regenerate their key pair when needed. The system is designed to be secure and follows best practices for web development as:

- Generation of asymmetric key pairs using Elliptic Curve cryptography (`ECDSA` with `SECP384R1` and `SHA-256`) to sign and verify files.
- Encryption of the user's private key with `AES-256-CTR`, using a key derived from the user's password via `HKDF` (`SHA-256`) and a random 16-byte initialization vector (`IV`).
- Password policy validation (minimum 12 characters, at least one uppercase letter, one number, and one special character) and `SHA-512` password hashing.
- Key expiration control (10 minutes by default in production) with an option to regenerate a new key pair and revoke the previous one.
- Input validation on both client and server sides, along with Django CSRF protection and session-based authentication.

This project can be deployed on every platform that supports Docker.

## Installation

1. Clone the repository and copy the example environment file:

```bash
git clone https://github.com/Dark869/Proyect_DSW.git
cd Proyect_DSW
cp .env.example .env
```

2. Edit `.env` with your configuration (database credentials, `SECRET_KEY`, allowed hosts, and execution mode). The main variables are:

```bash
# App
APP_PORT=8000
SECRET_KEY=cambia-esta-clave-secreta-en-produccion
DEBUG=False

# Execution mode (True = production; False = demo/portfolio mode with automatic root user and quick-fill credentials)
PRODUCTION=True

ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0
CSRF_TRUSTED_ORIGINS=http://localhost:8000,http://127.0.0.1:8000

# Database
DB_NAME=proyect_dsw
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=db
DB_PORT=5432
```

3. Build and start the containers:

```bash
docker compose up -d --build
```

If you want to run it in **demo mode** (automatically creates the `root` user and displays quick-fill credentials on the login page):

```bash
PRODUCTION=False docker compose up -d --build
```

4. Access the application in your browser at **`http://localhost:8000`** (migrations and static files are applied automatically on container startup).

## Usage

To use the application, you need to register an account. When you register, the system automatically generates your ECDSA key pair and encrypts your private key with your password. After registering, you can log in and start using the system. You can sign a file from the main page by uploading the file and entering your password, then the signed file will be downloaded automatically. You can verify a signature by going to the "Verificar archivo" option in the menu, uploading the original file, the signature file, and entering the username of the person who signed it. If your keys expire or you want to replace them, you can go to "Generar nuevo par de llaves" in the menu and enter your password to create a new pair of keys.

## Authors

- [Victor Emmanuel López Espejo (Dark869)](https://github.com/Dark869)
- [Carlos Alberto Tamariz Morales (Monkey D. Cat)](https://github.com/CarlosAlbertoTamarizMorales)
- [Rodrigo Domínguez Jiménez](https://github.com/RodrigoDominguezJimenez)
