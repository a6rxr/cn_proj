# 📁 File Integrity Monitoring System

A robust Python-based **File Integrity Monitoring System (FIMS)** that tracks and detects unauthorized changes in files using cryptographic hashing techniques. Perfect for system administrators and security professionals who need real-time file monitoring.

## 📋 Table of Contents
- [Features](#-features)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Usage](#-usage)
- [Configuration](#-configuration)
- [Screenshots](#-screenshots)
- [Architecture](#-architecture)
- [Contributing](#-contributing)
- [Authors](#-authors)
- [License](#-license)

## ✨ Features

- **Real-time Monitoring** - Continuously monitors file changes with configurable intervals
- **Cryptographic Hashing** - Uses SHA-256 and MD5 hash verification for file integrity
- **Alert System** - Instant notifications when unauthorized changes are detected
- **Comprehensive Logging** - Detailed logs of all file modifications and system events
- **Easy Configuration** - Simple setup for monitoring specific directories
- **Cross-platform Support** - Works on Linux, macOS, and Windows

## 📦 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## 🔧 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/a6rxr/cn_proj.git
   cd cn_proj
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

### Basic Monitoring
```bash
python monitor.py
```

### Monitor Specific Directory
```bash
python monitor.py --path /path/to/directory
```

### Set Monitoring Interval (in seconds)
```bash
python monitor.py --interval 60
```

### Enable Alert Notifications
```bash
python monitor.py --alert
```

## ⚙️ Configuration

Edit the configuration file to customize:
- Monitored directories
- Hash algorithm (SHA-256, MD5)
- Monitoring intervals
- Log file location
- Alert thresholds

Example:
```python
CONFIG = {
    'monitored_dirs': ['/path/to/important/files'],
    'hash_algorithm': 'sha256',
    'check_interval': 30,  # seconds
    'log_file': 'integrity_monitor.log',
    'enable_alerts': True
}
```

## 📸 Screenshots

<img width="745" height="408" alt="Dashboard Overview" src="https://github.com/user-attachments/assets/c5c6fb00-37d6-4dcd-bde3-b3c8ea1e78a5" />
<img width="717" height="502" alt="File Hash Verification" src="https://github.com/user-attachments/assets/63a9114f-ec5b-4ef0-a4d0-f32c2c64460a" />
<img width="651" height="507" alt="Alert Notification" src="https://github.com/user-attachments/assets/6de147bc-ba8d-4677-be85-bc4673ce506e" />
<img width="664" height="361" alt="System Logs" src="https://github.com/user-attachments/assets/1b859f72-ff07-4618-a623-d1dd9cb19629" />
<img width="1000" height="563" alt="Monitoring Statistics" src="https://github.com/user-attachments/assets/a79c9d56-76ee-48d4-8639-bcf1aebb20c2" />

## 🏗️ Architecture

```
cn_proj/
├── monitor.py           # Main monitoring module
├── hash_manager.py      # Hash computation and verification
├── alert_system.py      # Alert notification handler
├── logger.py            # Logging functionality
├── config.py            # Configuration settings
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🛠️ Tech Stack

- **Language**: Python 3.8+
- **Core Libraries**: 
  - `hashlib` - Cryptographic hashing
  - `os` - File system operations
  - `time` - Time-based monitoring
  - `logging` - Event logging

## 🤝 Contributing

We welcome contributions! Here's how to help:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 👨‍💻 Authors

- **Abrar Hussain** (ID: 2420090140)
- **Sandeep** (ID: 2420030265)

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📧 Support

For issues, questions, or suggestions, please open an [issue](https://github.com/a6rxr/cn_proj/issues) on GitHub.

---

**Last Updated**: April 2026