# ☕ Café Order Tracking Application

A progressive 6-week learning project demonstrating full-stack development of a CLI-based café management system, evolving from basic data structures to PostgreSQL database integration.

## Table of Contents

- [Project Overview](#-project-overview)
- [Quick Start](#-quick-start)
- [Weekly Development](#-weekly-development)
- [How to Run](#-how-to-run)
- [Testing](#-testing)
- [Project Structure](#-project-structure)
- [Technologies](#-technologies)
- [Key Features](#-key-features)

---

## 📋 Project Overview

This application helps a pop-up café manage day-to-day operations by tracking:
- **Products**: Menu items with pricing
- **Couriers**: Delivery partners with contact details
- **Orders**: Customer orders with status tracking and delivery assignment
- **Order Status**: Tracking order progress (preparing → out-for-delivery → completed)

The project demonstrates **progressive skill development**, starting with basic Python lists and evolving to a fully normalized PostgreSQL database with proper CRUD operations and unit testing.

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Docker & Docker Compose (for Week 5-6)
- pip

### Installation

Navigate to the Week 6 source directory (recommended for latest features):

```bash
cd mini-project/week-6/source

# Install dependencies
py -m pip install -r requirements.txt

# Start PostgreSQL database
docker compose up
```

### Run the Application

```bash
py main.py
```

Follow the on-screen menu prompts to manage products, couriers, and orders.

### Run Tests

```bash
py test_files.py
```

---

## 📅 Weekly Development

| Week | Focus | Persistence | Key Learning |
|------|-------|-------------|--------------|
| **1** | Basic CLI menus & lists | In-memory | Menu navigation, list operations |
| **2** | Orders as dictionaries | In-memory | Data structures, functions |
| **3** | Couriers & file I/O | `.txt` files | File handling, error handling |
| **4** | CSV persistence | `.csv` files | Data formatting, CRUD operations |
| **5** | Database integration | PostgreSQL | SQL, normalization, environment variables |
| **6** | Full CRUD + Testing | PostgreSQL | Unit testing, complete refactoring |

---

## 🏃 How to Run

Each week is independent and can be run separately:

```bash
# Run Week 1-4 (choose your version)
cd mini-project/week-X/source
py main.py

# Run Week 5-6 (recommended - fully featured)
cd mini-project/week-6/source
py main.py
```

For Week 5-6, ensure Docker is running:
```bash
# In the source directory, start the database
docker compose up
```

---

## 🧪 Testing

Unit tests are included in **Week 6** to validate core functionality:

```bash
cd mini-project/week-6/source
py test_files.py
```

Tests validate:
- Product addition to database
- List operations and CRUD functionality
- Data persistence

---

## 📁 Project Structure

```
mini-project/
├── week-1/          → Basic menu system (in-memory)
│   └── source/
│       └── main.py
├── week-2/          → Orders & dictionaries (in-memory)
│   └── source/
├── week-3/          → File I/O (.txt, .json)
│   └── source/
├── week-4/          → CSV persistence (.csv files)
│   └── source/
├── week-5/          → PostgreSQL integration
│   ├── source/
│   │   ├── main.py
│   │   ├── db_connect.py
│   │   ├── products.py
│   │   ├── couriers.py
│   │   ├── orders.py
│   │   ├── menus.py
│   │   ├── utils.py
│   │   ├── requirements.txt
│   │   └── docker-compose.yml
│   └── test/
├── week-6/          → Full CRUD + Testing ⭐
│   ├── source/
│   │   ├── main.py                 # Entry point
│   │   ├── db_connect.py           # Database operations
│   │   ├── products.py             # Product CRUD
│   │   ├── couriers.py             # Courier CRUD
│   │   ├── orders.py               # Order CRUD & management
│   │   ├── menus.py                # CLI menu displays
│   │   ├── utils.py                # Validation & helpers
│   │   ├── requirements.txt        # Python dependencies
│   │   └── docker-compose.yml      # PostgreSQL setup
│   └── test/
│       └── test_files.py           # Unit tests
└── README.md
```

---

## 🛠 Technologies

| Category | Technology |
|----------|-----------|
| **Language** | Python 3.8+ |
| **Database** | PostgreSQL |
| **Data Formats** | JSON, CSV, SQL |
| **Testing** | Python unittest |
| **DevOps** | Docker & Docker Compose |
| **Configuration** | Environment variables (.env) |

---

## ✨ Key Features

✅ **Multi-level CLI navigation** with intuitive menus  
✅ **Full CRUD operations** for products, couriers, and orders  
✅ **Data validation** (UK phone number formatting, price validation)  
✅ **PostgreSQL persistence** with normalized data models  
✅ **Unit testing** for code reliability  
✅ **Environment configuration** via .env files  
✅ **ASCII art UI** for visual enhancement  
✅ **Error handling** with try-except blocks  
✅ **Type hinting** for better code clarity  
✅ **Modular design** with separate modules per feature
