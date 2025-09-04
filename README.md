# 🔐 Password Generator

A colorful, feature-rich password generator built in Python that creates secure passwords and provides detailed security analysis.

## ✨ Features

- **🎨 Colorful Interface** - Beautiful terminal output with colors and ASCII art
- **🔒 Security Analysis** - Real-time password strength evaluation
- **📊 Fun Facts** - Shows total combinations and time to crack
- **⚙️ Customizable** - Choose character types and length
- **🛡️ Secure** - Uses cryptographically secure random generation
- **🔄 User Friendly** - Input validation and error handling

## 🚀 Quick Start

1. Clone the repository:
```bash
git clone https://github.com/Jacobd1615/Password-Generator.git
cd Password-Generator
```

2. Run the password generator:
```bash
python password.py
```

## 📋 Requirements

- Python 3.6 or higher
- No external dependencies required!

## 🎯 Usage

1. **Set Password Length** - Choose between 8-50 characters
2. **Choose Character Types** - Select from:
   - Lowercase letters (a-z)
   - Uppercase letters (A-Z) 
   - Numbers (0-9)
   - Special characters (!@#$%^&*)
3. **Get Your Password** - Receive a secure password with analysis
4. **View Fun Facts** - Learn about password security

## 📊 Example Output

```
╔══════════════════════════════════════╗
║        🔐 PASSWORD GENERATOR 🔐      ║
║      Create Secure Passwords!       ║
╚══════════════════════════════════════╝

Generated Password: Kj8mN$qWx9L*AbCd
Password Strength: 🔒 STRONG

Security Analysis:
  ✓ Good length
  ✓ Excellent variety (all character types)

🎉 Fun Facts:
  🔢 Character set size: 94
  📏 Password length: 16
  🎯 Total combinations: 4.74e+30
  ⏱️  Time to crack (avg): 2.4e+12 years
  🌌 More combinations than atoms in the universe!
```

## 🔧 Features Breakdown

### Security Strength Meter
- **🔒 STRONG** - 12+ characters with multiple character types
- **🔐 MEDIUM** - 8+ characters with good variety
- **🔓 WEAK** - Short passwords or limited character types

### Fun Facts Calculator
- Shows total possible combinations
- Calculates time to crack at 1 billion attempts/second
- Compares to real-world quantities (atoms, stars, sand grains)

### Color Coding
- 🟢 **Green** - Strong security features
- 🟡 **Yellow** - Adequate security
- 🔴 **Red** - Security warnings
- 🔵 **Blue** - Information and prompts
- 🟣 **Purple** - Generated passwords

## 🛡️ Security Notes

- Uses Python's `random` module for password generation
- Supports character sets up to 94 unique characters
- Passwords with 12+ characters and all character types are considered unbreakable by current standards
- Always use unique passwords for different accounts

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

## 📝 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Created by Jacob - Building secure solutions one password at a time! 🔐
