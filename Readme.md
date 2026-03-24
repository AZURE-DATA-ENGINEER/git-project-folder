# 🧮 Simple Calculator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

A clean, beginner-friendly command-line calculator built in Python. Supports addition, subtraction, multiplication, and division — with full input validation and error handling.

---

## 📋 Table of Contents

- [Features](#features)
- [Demo](#demo)
- [Getting Started](#getting-started)
- [Project Structure](#project-structure)
- [Usage](#usage)
- [Contributing](#contributing)
- [License](#license)

---

## ✨ Features

- ➕ Addition, ➖ Subtraction, ✖️ Multiplication, ➗ Division
- Input validation — re-prompts on invalid entry
- Division by zero handling
- Interactive loop — run multiple calculations in one session
- Clean, modular code with type hints and docstrings

---

## 🎬 Demo

```
Welcome to Calculator v1.0

==============================
       Simple Calculator
==============================
  [1]  +
  [2]  -
  [3]  *
  [4]  /
  [q]  Quit
==============================
Select an operation: 1
Enter first number : 42
Enter second number: 58

  ✔  42.0 + 58.0 = 100.0
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher

Check your version:
```bash
python --version
```

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/simple-calculator.git

# 2. Navigate into the project folder
cd simple-calculator

# 3. Run the calculator
python calculator.py
```

No external dependencies — uses Python standard library only.

---

## 📁 Project Structure

```
simple-calculator/
│
├── calculator.py       # Main application
├── README.md           # Project documentation
├── .gitignore          # Ignored files (pycache, .env, etc.)
└── LICENSE             # MIT License
```

---

## 💻 Usage

| Option | Operation   | Example          |
|--------|-------------|------------------|
| `1`    | Addition    | 10 + 5 = 15      |
| `2`    | Subtraction | 10 - 5 = 5       |
| `3`    | Multiply    | 10 × 5 = 50      |
| `4`    | Division    | 10 ÷ 5 = 2.0     |
| `q`    | Quit        | Exits the program |

Enter `q` at the operation menu to exit gracefully.

---

## 🤝 Contributing

Contributions are welcome! Here's how:

```bash
# 1. Fork the repo
# 2. Create your feature branch
git checkout -b feature/your-feature-name

# 3. Commit your changes (follow Conventional Commits)
git commit -m "feat: add modulo operation"

# 4. Push to your branch
git push origin feature/your-feature-name

# 5. Open a Pull Request
```

Please make sure your code:
- Passes all existing functionality
- Follows the existing code style (type hints, docstrings)
- Includes a clear PR description

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).  
Feel free to use, modify, and distribute.

---

## 👤 Author

**Karthik**  
Azure Data Engineer | Python Enthusiast  
[GitHub](https://github.com/YOUR_USERNAME) · [LinkedIn](https://linkedin.com/in/YOUR_PROFILE)

---

*Made with ❤️ and Python*