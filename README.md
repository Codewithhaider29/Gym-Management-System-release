# Gym Management System — Official Release Distribution

[![Version](https://img.shields.io/badge/Release-v1.1.0-red.svg)](https://github.com/Codewithhaider29/Gym-Management-System-release)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-blue.svg)](https://github.com/Codewithhaider29/Gym-Management-System-release)
[![Build](https://img.shields.io/badge/Installer-Inno%20Setup%206-green.svg)](https://github.com/Codewithhaider29/Gym-Management-System-release)

Official production release distribution channel for the **Gym Management System** (`GYM_MGMT`), powered by **HS Services Agency**.

---

## 📥 Download & Installation

| File Name | Version | Architecture | SHA-256 Checksum |
|---|---|---|---|
| `GymManagementSystem_Setup_v1.1.0.exe` | `1.1.0` | Windows (x64) | `a06334a8dfaa75264e1fea6f759b07f080874c400974220d770099183db96728` |

### 🚀 How to Install
1. Download **`GymManagementSystem_Setup_v1.1.0.exe`** from this repository or the [Releases tab](https://github.com/Codewithhaider29/Gym-Management-System-release/releases).
2. Double-click the `.exe` file to start the installation wizard.
3. Select your installation folder (default: `C:\Program Files\Gym Management System`).
4. Click **Install**.
5. Launch the application from the desktop shortcut or Start Menu.

---

## 🌟 What's New in v1.1.0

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
Get-FileHash -Algorithm SHA256 .\GymManagementSystem_Setup_v1.1.0.exe
```
Expected hash:
```
A06334A8DFAA75264E1FEA6F759B07F080874C400974220D770099183DB96728
```

---

## 📞 Support & Inquiries

For license activation, cloud synchronization, and agency support, contact **HS Services Agency**.
