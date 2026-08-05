# 🌐 Python Socket Programming

A beginner-friendly project demonstrating TCP and UDP socket programming in Python.

This repository contains simple client-server implementations using Python's built-in `socket` module. The goal is to understand how network communication works at a fundamental level by building applications that exchange data over TCP and UDP protocols.

---

## 📚 Features

- TCP Client
- TCP Server
- UDP Client
- UDP Server
- Cross-platform (Windows, Linux, macOS)
- Lightweight and beginner-friendly
- Built using Python's standard library (no external dependencies)

---

## 📂 Repository Structure

```text
python-socket-programming/
├── README.md
├── LICENSE
├── .gitignore
├── TCP_Client.py
├── TCP_Server.py
├── UDP_Client.py
└── UDP_Server.py
```

---

## ⚙️ Requirements

- Python 3.8 or later

Verify your installation:

```bash
python --version
```

or

```bash
python3 --version
```

---

# 🚀 Running

## 🪟 Windows

### 1. Clone the repository

```bash
git clone https://github.com/Abdullahsadeed/python-socket-programming.git
```

### 2. Open the project

```bash
cd python-socket-programming
```

### 3. Start the server

TCP

```bash
python TCP_Server.py
```

or

```bash
py TCP_Server.py
```

UDP

```bash
python UDP_Server.py
```

### 4. Open another terminal

Run the client.

TCP

```bash
python TCP_Client.py
```

UDP

```bash
python UDP_Client.py
```

---

## 🐧 Linux

Clone the repository

```bash
git clone https://github.com/Abdullahsadeed/python-socket-programming.git
```

Enter the directory

```bash
cd python-socket-programming
```

Start the server

TCP

```bash
python3 TCP_Server.py
```

UDP

```bash
python3 UDP_Server.py
```

Open another terminal

TCP

```bash
python3 TCP_Client.py
```

UDP

```bash
python3 UDP_Client.py
```

---

## 🍎 macOS

Clone the repository

```bash
git clone https://github.com/Abdullahsadeed/python-socket-programming.git
```

Navigate to the project

```bash
cd python-socket-programming
```

Start the server

```bash
python3 TCP_Server.py
```

or

```bash
python3 UDP_Server.py
```

Open another terminal

```bash
python3 TCP_Client.py
```

or

```bash
python3 UDP_Client.py
```

---

# 🧠 Understanding the Protocols

## TCP (Transmission Control Protocol)

- Connection-oriented
- Reliable communication
- Error checking
- Packet ordering
- Used for web browsing, email, SSH, FTP, etc.

### Flow

```text
Client
   │
   │ Connect
   ▼
Server
   │
   │ Data Exchange
   ▼
Connection Closed
```

---

## UDP (User Datagram Protocol)

- Connectionless
- Faster than TCP
- No delivery guarantee
- No packet ordering
- Used for gaming, VoIP, streaming, DNS, etc.

### Flow

```text
Client
   │
   │ Send Datagram
   ▼
Server
```

---

# 📖 What You'll Learn

- Socket Programming
- TCP Communication
- UDP Communication
- Client-Server Architecture
- IP Addresses
- Port Numbers
- Python Networking Basics

---

# 🛠 Built With

- Python
- socket module

---

# 🚧 Future Improvements

- Multi-client TCP server
- Chat application
- File transfer
- Threading
- Logging
- IPv6 support
- GUI version
- Encrypted communication (TLS)

---

# 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

Feel free to fork the repository and submit a pull request.

---

# 👨‍💻 Author

**Abdullah Sadeed**

- 🇵🇰 Pakistan
- Cybersecurity Enthusiast
- Linux Learner
- Networking Student
- Python Learner

---

⭐ If you found this project useful, consider giving it a star.