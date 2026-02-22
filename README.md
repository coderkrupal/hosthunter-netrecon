# 🔥 HostHunter

> Advanced Host Discovery & Port Scanning Engine  
> Built for Authorized Security Testing & Network Reconnaissance  

```
██╗  ██╗ ██████╗ ███████╗████████╗██╗  ██╗██╗   ██╗███╗   ██╗████████╗███████╗██████╗ 
██║  ██║██╔═══██╗██╔════╝╚══██╔══╝██║  ██║██║   ██║████╗  ██║╚══██╔══╝██╔════╝██╔══██╗
███████║██║   ██║███████╗   ██║   ███████║██║   ██║██╔██╗ ██║   ██║   █████╗  ██████╔╝
██╔══██║██║   ██║╚════██║   ██║   ██╔══██║██║   ██║██║╚██╗██║   ██║   ██╔══╝  ██╔══██╗
██║  ██║╚██████╔╝███████║   ██║   ██║  ██║╚██████╔╝██║ ╚████║   ██║   ███████╗██║  ██║
╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
```

---

## 🚀 Overview

**HostHunter** is a high-performance network reconnaissance tool designed to:

- 🔍 Discover live hosts on a network  
- 🌐 Identify open TCP/UDP ports  
- ⚡ Perform fast and efficient scanning  
- 🧠 Provide structured reconnaissance output  

Built for red teamers, blue teamers, and security researchers performing **authorized security testing**.

---

## ✨ Features

- ✅ ICMP / TCP Host Discovery  
- ✅ Fast Multi-threaded Port Scanning  
- ✅ Service Detection (optional)  
- ✅ Clean CLI Interface  
- ✅ Lightweight & Python-Based  
- ✅ Modular & Extensible Architecture  

---

## 🛠 Installation

```bash
git clone https://github.com/yourusername/hosthunter.git
cd hosthunter
pip install -r requirements.txt
```

---

## ⚡ Usage

### Host Discovery

```bash
python hosthunter.py -t 192.168.1.0/24 --discover
```

### Port Scan Single Host

```bash
python hosthunter.py -t 192.168.1.10 -p 1-1000
```

### Full Scan (Discovery + Ports)

```bash
python hosthunter.py -t 192.168.1.0/24 --full
```

---

## 🧩 Example Output

```
[+] Host Alive: 192.168.1.10
[+] Open Port: 22/tcp (SSH)
[+] Open Port: 80/tcp (HTTP)
[+] Open Port: 443/tcp (HTTPS)
```

---

## 🏗 Project Structure

```
hosthunter/
│── core/
│   ├── discovery.py
│   ├── scanner.py
│   └── utils.py
│── hosthunter.py
│── requirements.txt
│── README.md
```

---

## 🔐 Legal Disclaimer

⚠️ HostHunter is intended strictly for authorized security testing.

The developer assumes no liability and is not responsible for misuse or damage caused by this program.  
Always ensure you have explicit permission before scanning any network.

---

## 🧠 Roadmap

- [ ] OS Detection  
- [ ] Banner Grabbing  
- [ ] Stealth Scan Modes  
- [ ] Export Results (JSON / CSV)  
- [ ] Web UI Dashboard  
- [ ] OSINT Integration  

---

## 🤝 Contributing

1. Fork the repository  
2. Create a new branch  
3. Commit your changes  
4. Submit a Pull Request  

---

## ⭐ Support

If you find this tool useful:

- ⭐ Star the repository  
- 🐛 Report issues  
- 🛠 Suggest features  

---

## 👨‍💻 Author
coderkruapl

Developed for cybersecurity professionals & ethical hackers.
