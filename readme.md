
# 🎮 Gaming Top-Up Management System (Django Backend)

A Django-based backend system that simulates a **Gaming Top-Up Management System**, designed to test real-world backend concepts like model design, API validation, and analytics.

---

## 📂 Project Structure

```
gaming_topup_backend/
│
├── gaming_topup_backend/       # Main project settings
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── topup/                      # Main application
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── templates/              # For dashboard rendering
│
├── manage.py                   # Django CLI
├── requirements.txt            # Project dependencies
└── venv/                       # Virtual environment (ignored in Git)
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/gaming_topup_backend.git
cd gaming_topup_backend
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate     # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Migrations

```bash
python manage.py migrate
```

### 5. Create a Superuser

```bash
python manage.py createsuperuser
```

### 6. Run the Server

```bash
python manage.py runserver
```

### 7. Open in Browser

- Admin Panel → http://127.0.0.1:8000/admin/  
- Top-Up API → POST http://127.0.0.1:8000/api/topup/  
- Dashboard → http://127.0.0.1:8000/dashboard/ 

---

## 🔌 API Details

### ➤ POST `/api/topup/`

#### Request Body Example:

```json
{
  "gamename": "PUBG Mobile",
  "game_id": "pubg123",
  "product_name": "UC Pack 500",
  "product_id": 4,
  "product_price": 399,
  "user_email": "player@example.com",
  "payment_status": "pending"
}
```

#### Validations:

- Game must exist and be `is_active=True`
- Product must be associated with the specified game

---

## 📊 Dashboard (`/dashboard/`)

Available only to **staff users**, this dashboard displays:

- ✅ **Top 5 Most Purchased Products**
- 💰 **Daily Revenue (last 7 days)** from successful orders
- ❌ **Failed Payments Count** (current month)

ORM optimization using:
- `annotate`, `aggregate`, `select_related`, `prefetch_related`

---

## 🧠 Models Summary

### Game
- `name`, `game_id`, `is_active`

### TopUpProduct
- `game` (FK), `name`, `price`, `in_game_currency`

### TopUpOrder
- `user_email`, `product` (FK), `status`, `created_at`

---

## ✅ Admin Features

- Game and Product models registered with:
  - `list_display` for key fields
  - `search_fields` for name and game_id

---

## 📦 Dependencies (from `requirements.txt`)

```txt
Django>=4.0
djangorestframework>=3.14
```

You can regenerate this via:

```bash
pip freeze > requirements.txt
```

---

## ✍️ Author

**Amit Sharma**  
Backend Developer  
[GitHub](https://github.com/amitgarg31) | [LinkedIn](https://www.linkedin.com/in/amit-sharma-994982267/)

---

## 📄 License

This project is for demonstration and educational purposes only.
