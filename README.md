# CatalogX 🛒

CatalogX is a **production-style FastAPI backend** for managing product catalogs.  
It demonstrates clean API design, strong validation, and realistic business rules using modern FastAPI and Pydantic v2 practices.

---

## 🚀 Features

- Product CRUD APIs (Create, Read, Update, Delete)
- Strong request & response validation using **Pydantic v2**
- Business-rule enforcement:
  - SKU uniqueness
  - Stock & active state consistency
  - Discount and rating validation
- Nested schemas (Seller, Dimensions)
- Computed fields (final price, product volume)
- File-based persistence (JSON)
- Clean separation of schemas, services, and API routes
- Production-style error handling

---

## 🧱 Tech Stack

- **Python 3.10+**
- **FastAPI**
- **Pydantic v2**
- **Uvicorn**
- **python-dotenv**

---

## 📂 Project Structure

```
catalogx/
├── main.py
├── schema/
│   └── products.py
├── service/
│   └── products.py
├── data/
│   └── dump.json
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup & Run

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/catalogx.git
cd catalogx
```

### 2️⃣ Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Configure environment variables
Create a `.env` file in the project root:

```env
BASE_URL=http://localhost:8000
```

---

### 5️⃣ Run the application
```bash
uvicorn main:app --reload
```

---

## 📘 API Documentation

- Swagger UI → http://localhost:8000/docs  
- ReDoc → http://localhost:8000/redoc  

---

## 📌 Available Endpoints

```
GET    /
GET    /products
GET    /products/{product_id}
POST   /products
PUT    /products/{product_id}
DELETE /products/{product_id}
```

---

## 👨‍💻 Author

**Shubham Yadav**  
Backend Engineer | FastAPI | Python

---

## 📄 License

MIT License
