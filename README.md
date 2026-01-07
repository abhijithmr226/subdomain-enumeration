# Subdomain Enumeration Tool

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)
![Contributors](https://img.shields.io/badge/Contributors-Welcome-brightgreen?style=for-the-badge)

**A powerful and efficient subdomain enumeration tool using passive and active reconnaissance techniques**

[Features](#features) • [Installation](#installation) • [Usage](#usage) • [Advanced](#advanced) • [Contributing](#contributing)

</div>

---

## 🎯 Features

- **Passive Enumeration**
  - Certificate Transparency logs (crt.sh)
  - Wayback Machine archives
  - No direct DNS queries to target

- **Active Enumeration**
  - Dictionary-based brute forcing
  - Asynchronous DNS resolution
  - Configurable wordlists

- **Wildcard Detection**
  - Automatic wildcard DNS detection
  - Skips active enumeration when detected

- **Rich Output**
  - Beautiful formatted tables
  - Save results in TXT format
  - Export to JSON format
  - Color-coded console output

- **Async Processing**
  - Fast parallel DNS lookups
  - Optimized for large wordlists
  - Non-blocking I/O operations

---

## 📋 Requirements

- Python 3.8+
- pip package manager

---

## 🚀 Installation

### Quick Start

```bash
# Clone the repository
git clone https://github.com/yourusername/subdomain-enumeration-tool.git
cd subdomain-enumeration-tool

# Create virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Dependencies

The tool requires the following packages:
- `dnspython` - DNS queries and resolution
- `aiohttp` - Asynchronous HTTP client
- `requests` - HTTP library for passive sources
- `rich` - Beautiful terminal output

---

## 📖 Usage

### Basic Usage

```bash
python main.py example.com
```

### Advanced Options

```bash
# Custom wordlist for brute forcing
python main.py example.com -w /path/to/wordlist.txt

# Using default wordlist
python main.py example.com -w wordlists/common.txt
```

### Example Output

```
[*] Passive enumeration...
[*] Checking wildcard DNS...
[*] Active enumeration...
[+] api.example.com -> 93.184.216.34
[+] mail.example.com -> 93.184.216.35
[+] www.example.com -> 93.184.216.36

┏━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Discovered Subdomains    ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ api.example.com          │
│ mail.example.com         │
│ www.example.com          │
└──────────────────────────┘
```

Results are saved to `{domain}_subs.txt`

---

## 🔧 Advanced

### Project Structure

```
subdomain-enumeration-tool/
├── main.py                 # Entry point
├── requirements.txt        # Dependencies
├── core/
│   ├── passive.py         # Passive enumeration
│   ├── active.py          # Active brute forcing
│   ├── wildcard.py        # Wildcard detection
│   └── resolver.py        # DNS resolution
├── utils/
│   ├── validators.py      # Domain validation
│   └── output.py          # Output formatting
└── wordlists/
    └── common.txt         # Default wordlist
```

### Creating Custom Wordlists

Create a text file with one subdomain per line:

```txt
api
admin
mail
ftp
test
staging
dev
```

Then use it with the `-w` option:

```bash
python main.py example.com -w custom_wordlist.txt
```

### Understanding the Process

1. **Passive Enumeration**
   - Queries Certificate Transparency logs
   - Checks Wayback Machine archives
   - No detection risk

2. **Wildcard Detection**
   - Tests random subdomain resolution
   - Skips active enumeration if wildcard exists

3. **Active Enumeration**
   - Attempts DNS resolution for each wordlist entry
   - Reports found subdomains with IP addresses

---

## ⚠️ Legal Notice

This tool is designed for authorized security testing only. Unauthorized network scanning may be illegal. Always:

- ✅ Obtain written permission before testing
- ✅ Use responsibly and ethically
- ✅ Comply with local laws and regulations
- ✅ Test only on systems you own or have permission to test

The author assumes no liability for misuse.

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

### Contribution Ideas

- [ ] Add more passive sources (Censys, Shodan API)
- [ ] Implement DNS brute force optimization
- [ ] Add threading for faster enumeration
- [ ] Support for output formats (CSV, XML)
- [ ] API integration for threat intelligence
- [ ] GUI interface
- [ ] Docker support
- [ ] Configuration file support

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- DNS resolution powered by [dnspython](https://www.dnspython.org/)
- Beautiful output by [Rich](https://rich.readthedocs.io/)
- Certificate data from [crt.sh](https://crt.sh)
- Archive data from [Wayback Machine](https://web.archive.org/)

---

## 📧 Contact & Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/subdomain-enumeration-tool/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/subdomain-enumeration-tool/discussions)

---

## 🔮 Roadmap

- [ ] v2.0: Multi-threaded resolution
- [ ] v2.0: Additional passive sources
- [ ] v2.0: Results filtering and sorting
- [ ] v2.5: Configuration file support
- [ ] v3.0: Web UI dashboard
- [ ] v3.0: Database storage

---

<div align="center">

**[⬆ back to top](#subdomain-enumeration-tool)**

</div>
