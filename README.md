# Gym Management System — Official Release Distribution

[![Version](https://img.shields.io/badge/Release-v1.1.1-red.svg)](https://github.com/Codewithhaider29/Gym-Management-System-release)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-blue.svg)](https://github.com/Codewithhaider29/Gym-Management-System-release)
[![Build](https://img.shields.io/badge/Installer-Inno%20Setup%206-green.svg)](https://github.com/Codewithhaider29/Gym-Management-System-release)

Official production release distribution channel for the **Gym Management System** (`GYM_MGMT`), powered by **HS Services Agency**.

---

## 📥 Download & Installation

| File Name | Version | Architecture | SHA-256 Checksum |
|---|---|---|---|
| `GymManagementSystem_Setup_v1.1.1.exe` | `1.1.1` | Windows (x64) | `507c6ff6ef4f132c945927add5338b8ab08d82f2c0c7f6b9d71fac1f88f5ab11` |

### 🚀 How to Install
1. Download **`GymManagementSystem_Setup_v1.1.1.exe`** from this repository or the [Releases tab](https://github.com/Codewithhaider29/Gym-Management-System-release/releases).
2. Double-click the `.exe` file to start the installation wizard.
3. Select your installation folder (default: `C:\Program Files\Gym Management System`).
4. Click **Install**.
5. Launch the application from the desktop shortcut or Start Menu.

---

## 🌟 What's New in v1.1.1

- **Optional Email & Home Address:** Register gym members instantly at the front desk without requiring email or home address.
- **Bulk Member Import & Export:**
  - Import members in bulk using `.xlsx`, `.xls`, or `.csv` files.
  - Interactive table preview with pre-commit validation and row-level error reporting.
  - Automatic unique member code assignment (`MEM-xxxx`).
  - Export members with flexible filters (All, Filtered, or Selected) in Excel or CSV formats.
- **Subscription Access Controls:** Tiered licensing (`BASIC`, `PRO`, `ADMIN`) with backend IPC enforcement.
- **Multi-Currency POS & Billing:** Full support for PKR (`Rs.`), USD (`$`), EUR (`€`), GBP (`£`), and custom symbols.
- **Offline Grace Guard:** Up to 72 hours of uninterrupted offline gym operations with clock-tampering detection.
- **System Tray Quick Check-in:** Background scanner integration with one-click attendance check-in.
- **Simulation Stress Engine:** Historical test dataset generator with safe data isolation.

---

## 🔒 Verification & Integrity

To verify the integrity of the downloaded installer in Windows PowerShell:
```powershell
Get-FileHash -Algorithm SHA256 .\GymManagementSystem_Setup_v1.1.1.exe
```
Expected hash:
```
507C6FF6EF4F132C945927ADD5338B8AB08D82F2C0C7F6B9D71FAC1F88F5AB11
```

---

## 📞 Support & Inquiries

For license activation, cloud synchronization, and agency support, contact **HS Services Agency**.
