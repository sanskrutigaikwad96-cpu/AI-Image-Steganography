# MySQL Database Setup Guide

## ✅ Configuration Summary

Your project is now configured to use **MySQL** with the following settings:

```
Host:     localhost
Port:     3306
Username: root
Password: sanskruti@2008
Database: steganography_db
```

---

## 🚀 Installation & Setup

### Step 1: Install MySQL Server

#### **Linux (Ubuntu/Debian)**
```bash
sudo apt-get update
sudo apt-get install mysql-server
```

#### **macOS (using Homebrew)**
```bash
brew install mysql
```

#### **Windows**
Download from: https://dev.mysql.com/downloads/mysql/

---

### Step 2: Start MySQL Service

#### **Linux**
```bash
# Start MySQL service
sudo systemctl start mysql

# Enable auto-start
sudo systemctl enable mysql

# Check status
sudo systemctl status mysql
```

#### **macOS**
```bash
# Start MySQL
mysql.server start

# Stop MySQL
mysql.server stop

# Restart MySQL
mysql.server restart
```

#### **Windows**
```bash
# Start MySQL service
net start MySQL80
# (or MySQL57, MySQL56 depending on your version)

# Stop MySQL service
net stop MySQL80
```

---

### Step 3: Secure MySQL Installation

```bash
sudo mysql_secure_installation
```

This script will help you:
- Set root password
- Remove anonymous users
- Disable remote root login
- Remove test databases

---

### Step 4: Verify Python MySQL Connector

The required packages are already in `requirements.txt`:
- `mysql-connector-python` - MySQL connector for Python
- `python-dotenv` - Environment variable management

They were installed when you ran: `pip install -r requirements.txt`

---

## 🧪 Test the Connection

### Run the Test Script

```bash
python test_db_connection.py
```

**Expected Output:**
```
============================================================
DATABASE CONNECTION TEST
============================================================

📋 Configuration:
   Host: localhost
   Port: 3306
   User: root
   Database: steganography_db
   Charset: utf8mb4

🔄 Testing connection...
✅ Connection test PASSED!

🔄 Initializing database...
✅ Database initialization SUCCESSFUL!

============================================================
✨ All tests passed! Database is ready to use.
============================================================
```

---

## 📝 Configuration Files

### `.env` File
Located at: `/workspaces/AI-Image-Steganography/.env`

```
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=sanskruti@2008
MYSQL_DATABASE=steganography_db
MYSQL_PORT=3306
```

**⚠️ Security Note:** 
- Add `.env` to `.gitignore` to avoid committing credentials
- In production, use environment variables instead

### `config/settings.py`
Contains the MySQL configuration that's loaded from `.env`

---

## 🔍 Database Schema

The `history` table is automatically created with:

```sql
CREATE TABLE history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    operation VARCHAR(100) NOT NULL,
    filename VARCHAR(255),
    payload_size INT,
    encryption VARCHAR(100),
    mse FLOAT,
    psnr FLOAT,
    ssim FLOAT,
    ai_label VARCHAR(100),
    ai_confidence FLOAT,
    attack VARCHAR(100),
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_created_at (created_at),
    INDEX idx_operation (operation)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

---

## 💻 Common MySQL Commands

### Connect to MySQL
```bash
mysql -h localhost -u root -p
# Enter password: sanskruti@2008
```

### Inside MySQL Shell

```sql
-- Show databases
SHOW DATABASES;

-- Use steganography database
USE steganography_db;

-- Show tables
SHOW TABLES;

-- View history table structure
DESCRIBE history;

-- View all records
SELECT * FROM history;

-- View latest 10 records
SELECT * FROM history ORDER BY created_at DESC LIMIT 10;

-- Delete old records (older than 30 days)
DELETE FROM history WHERE created_at < DATE_SUB(NOW(), INTERVAL 30 DAY);
```

---

## 🐛 Troubleshooting

### Issue: Connection Refused (Error 111 / Error 2003)

**Cause:** MySQL server is not running

**Solution:**
```bash
# Start MySQL
sudo systemctl start mysql    # Linux
mysql.server start            # macOS
net start MySQL80             # Windows

# Verify it's running
sudo systemctl status mysql   # Linux
mysql.server status           # macOS
```

---

### Issue: Access Denied for user 'root'@'localhost'

**Cause:** Wrong password or MySQL root user not set up

**Solution:**
```bash
# Reset MySQL root password
sudo mysql -u root
> ALTER USER 'root'@'localhost' IDENTIFIED BY 'sanskruti@2008';
> FLUSH PRIVILEGES;
> EXIT;
```

---

### Issue: Can't Connect with Python

**Solution:**
1. Verify MySQL is running
2. Test with command line first:
   ```bash
   mysql -h localhost -u root -p -e "SELECT 1;"
   ```
3. Check if `mysql-connector-python` is installed:
   ```bash
   pip list | grep mysql-connector
   ```

---

## 🔐 Security Best Practices

1. **Never commit `.env` file** - Add to `.gitignore`
2. **Use strong passwords** in production
3. **Limit user privileges** - Don't always use root
4. **Enable SSL/TLS** for remote connections
5. **Regular backups**:
   ```bash
   mysqldump -u root -p steganography_db > backup.sql
   ```
6. **Restore from backup**:
   ```bash
   mysql -u root -p steganography_db < backup.sql
   ```

---

## 🎯 Using Database in Your Code

### Log an Operation
```python
from core.database import log_history

log_history(
    operation="encode",
    filename="image.png",
    payload_size=1024,
    encryption="AES-256",
    mse=0.5,
    psnr=45.2,
    ssim=0.95,
    ai_label="no_stego",
    ai_confidence=0.98
)
```

### Fetch History
```python
from core.database import fetch_history

records = fetch_history(limit=50)
for record in records:
    print(record)
```

### Test Connection
```python
from core.database import test_connection

if test_connection():
    print("✅ Database is ready!")
else:
    print("❌ Database connection failed!")
```

---

## 📊 Connection Pool

The database module uses a connection pool for better performance:
- Pool size: 5 connections
- Auto-reconnect enabled
- Thread-safe operations

---

## ✨ Next Steps

1. ✅ Install MySQL server on your system
2. ✅ Start MySQL service
3. ✅ Run `python test_db_connection.py` to verify
4. ✅ Your app is ready to use the database!

---

## 📞 Support

If you encounter issues:
1. Check MySQL is running
2. Verify credentials in `.env`
3. Review error logs in terminal output
4. Check MySQL error log: `/var/log/mysql/error.log` (Linux)

---

**Last Updated:** 2026-08-12
**Configuration Version:** 1.0
