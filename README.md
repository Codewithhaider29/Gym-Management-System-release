# Gym Management System — Official Release Distribution

[![Version](https://img.shields.io/badge/Release-v1.1.3-red.svg)](https://github.com/Codewithhaider29/Gym-Management-System-release)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-blue.svg)](https://github.com/Codewithhaider29/Gym-Management-System-release)
[![Build](https://img.shields.io/badge/Installer-Inno%20Setup%206-green.svg)](https://github.com/Codewithhaider29/Gym-Management-System-release)

Official production release distribution channel for the **Gym Management System** (`GYM_MGMT`), powered by **HS Services Agency**.

---

## 📥 Download & Installation

| File Name | Version | Architecture | SHA-256 Checksum |
|---|---|---|---|
| `GymManagementSystem_Setup_v1.1.3.exe` | `1.1.3` | Windows (x64) | `b413dcd96f69d41ba62dc0b502e2f3eacc1d9a7c55677b37743e975dda7b92b3` |

### 🚀 How to Install
1. Download **`GymManagementSystem_Setup_v1.1.3.exe`** from this repository or the [Releases tab](https://github.com/Codewithhaider29/Gym-Management-System-release/releases).
2. Double-click the `.exe` file to start the installation wizard.
3. Select your installation folder (default: `%LocalAppData%\Programs\Gym Management System`).
4. Click **Install**.
5. Launch the application from the desktop shortcut or Start Menu.

---

## 🌟 What's New in v1.1.3

- **Clean Topbar Header:** Search bar replaced with clean software version indicator badge (`v1.1.3 Stable`).
- **One-Click Agency Sync Button:** Instant local backup snapshot and synchronization with HS Services Agency Cloud.
- **Automated 6-Hour Cloud Backup Scheduler:** Silent background backups preserving gym operations and member data.
- **Fixed Backup Restoration:** Smooth local backup extraction and full database state reload.
- **User-Created Packages Only:** Default sample packages removed; only custom plans added via "Create Plan" appear.
- **Optional Email & Home Address:** Fast member registration at gym counters without requiring email or home address.
- **Bulk Member Import & Export:** Full Excel (.xlsx, .xls) and CSV batch upload with live validation preview.
- **Multi-Currency POS Engine:** Instant currency switching (PKR, USD, EUR, GBP, CAD, AUD, SAR, AED).
- **ADMIN Simulation Engine:** 5 & 10-year historical test data generation with zero collision guarantee.
- **Offline Grace Guard:** 72-hour continuous gym operations during internet outages.

---

## 🔒 Verification & Integrity

To verify the integrity of the downloaded installer in Windows PowerShell:
```powershell
Get-FileHash -Algorithm SHA256 .\GymManagementSystem_Setup_v1.1.3.exe
```
Expected hash:
```
B413DCD96F69D41BA62DC0B502E2F3EACC1D9A7C55677B37743E975DDA7B92B3
```

---

## 📞 Support & Inquiries

For license activation, cloud synchronization, and agency support, contact **HS Services Agency**.
