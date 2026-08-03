```markdown
# ipinfo

A minimal, zero-dependency CLI tool to fetch IP and domain geolocation details right from your terminal.

Powered by [ip-api.com](https://ip-api.com/).

---

## ⚡ Features

* 🚀 **Zero Dependencies:** Uses Python's standard library only (`urllib`, `argparse`, `json`).
* 🌐 **IP & Domain Support:** Query specific IP addresses, domain names, or your own public IP.
* 🔍 **Verbose Mode (`-v`):** Get full raw JSON output with detailed network parameters.
* 💾 **Save to File (`-o`):** Export geolocation data directly into formatted JSON files.

---

## 🛠️ Usage

### Basic Query
Get summary info for a target domain or IP:
```bash
python3 main.py google.com

```

### Query Your Own Public IP

Run without arguments to check your current external location:

```bash
python3 main.py

```

### Verbose Mode (`-v`)

Fetch detailed JSON data with full ISP and location fields:

```bash
python3 main.py ya.ru -v

```

### Save Output to JSON (`-o`)

Save the results directly to a local JSON file:

```bash
python3 main.py 8.8.8.8 -o output.json

```

---

## 📜 License

This project is licensed under the [MIT License](https://www.google.com/search?q=LICENSE).

```

```
