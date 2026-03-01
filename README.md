<h1 align="center">⚡ Internet Speed Test</h1>

<p align="center">
  <b>A clean Python script that measures your real-time internet download and upload speeds — right from your terminal.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Library-speedtest--cli-brightgreen?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Day-2%20of%20Daily%20Build-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" />
  <a href="https://www.linkedin.com/in/mohammadfayaskhan">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" />
  </a>
</p>

---

## 📖 About

This is **Day 2** of my daily project-building challenge — one project shipped every single day until I land my first dev role.

Today's build: a terminal-based Internet Speed Test tool. Run the script, and within seconds you'll get your real download and upload speeds — no browser, no fluff.

> **Run the script → Get Download & Upload speeds instantly from your terminal.**

---

## ✨ Features

- 📥 Measures real-time **download speed**
- 📤 Measures real-time **upload speed**
- 🔢 Converts raw bytes to a clean **Mbps** format
- ⚡ Lightweight — just one Python file
- 🧹 Clean, well-commented code

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core scripting language |
| `speedtest-cli` | Speed test via Speedtest.net servers |
| `math` | Converting bytes to Mbps (built-in) |

---

## 📁 Project Structure

```
Internet-speed-test/
├── internet_speed.py    # Core script
├── requirements.txt     # Dependencies
├── .gitignore           # Ignores cache, venv, etc.
├── LICENSE              # MIT License
└── README.md            # You're here!
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/MohammadFayasKhan/Internet-speed-test.git
cd Internet-speed-test
```

### 2. Set up a virtual environment
```bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
.venv\Scripts\activate      # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the script
```bash
python internet_speed.py
```

---

## 💡 How It Works

```python
import speedtest, math

def bytes_to_mb(size_bytes):
    i = int(math.floor(math.log(size_bytes, 1024)))
    power = math.pow(1024, i)
    return f"{round(size_bytes / power, 2)} Mbps"

wifi = speedtest.Speedtest()
print("Download:", bytes_to_mb(wifi.download()))
print("Upload:  ", bytes_to_mb(wifi.upload()))
```

The script connects to the nearest Speedtest.net server, runs the speed test, then converts the raw byte values into a human-readable **Mbps** format using logarithmic math.

---

## 📊 Example Output

```
Getting Download Speed...
Getting Upload Speed...
Download:  45.32 Mbps
Upload:    12.67 Mbps
```

---

## 🧠 Skills Demonstrated

- ✅ Python scripting fundamentals
- ✅ Working with third-party libraries (`speedtest-cli`)
- ✅ Mathematical data conversion (bytes → Mbps)
- ✅ Clean function design
- ✅ GitHub repo setup best practices

---

## 📅 Daily Build Challenge

This is **Day 2** of a public challenge where I build one project every day.  
Follow along on [LinkedIn](https://www.linkedin.com/in/mohammadfayaskhan) as I post daily updates.

| Day | Project | Status |
|-----|---------|--------|
| 01 | [QR Code Generator](https://github.com/MohammadFayasKhan/qr-code-generator) | ✅ Done |
| 02 | Internet Speed Test | ✅ Done |
| 03 | Coming soon... | ⏳ |

---

## 📄 License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

---

<p align="center">
  Made with ❤️ as part of a daily build challenge · <b>Day 2 of ∞</b><br/>
  <a href="https://www.linkedin.com/in/mohammadfayaskhan">Connect with me on LinkedIn</a> · <a href="https://github.com/MohammadFayasKhan">More projects on GitHub</a>
</p>
