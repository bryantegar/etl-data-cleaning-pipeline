# Technical Test - Data Engineer

## 📌 Overview

Project ini bertujuan untuk melakukan proses **data cleansing, transformation, dan loading (ETL)** terhadap file CSV yang diberikan.

Data dipisahkan menjadi:

* **Clean Data** → data dengan `ids` unik
* **Reject Data** → data dengan `ids` duplikat

Hasil akhir akan:

* Disimpan ke database PostgreSQL
* Dibuat file JSON untuk clean data
* Dibuat file CSV untuk reject data

---

## ⚙️ Tech Stack

* Python (Pandas, SQLAlchemy)
* PostgreSQL
* Docker (optional)

---

## 📂 Project Structure

```
project/
│
├── source/
│   └── scrap.csv
│
├── target/
│   ├── data_YYYYMMDDHHMMSS.json
│   └── data_reject_YYYYMMDDHHMMSS.csv
│
├── main.py
├── ddl.sql
├── Dockerfile
├── docker-compose.yaml
└── README.md
```

---

## 🔄 Data Pipeline Flow

1. Read data dari `source/scrap.csv`
2. Menghapus duplicate berdasarkan kolom `ids`
3. Memisahkan data menjadi:

   * Clean Data
   * Reject Data
4. Transformasi:

   * Kolom `names` menjadi uppercase
5. Insert ke database:

   * Table `data` (clean)
   * Table `data_reject` (duplicate)
6. Export file:

   * JSON (clean data)
   * CSV (reject data)

---

## 🗄️ Database Schema

DDL tersedia di file `ddl.sql`
Terdapat 2 tabel:

* `data`
* `data_reject`

Struktur kolom mengikuti struktur CSV.

---

## ▶️ How to Run (Local)

### 1. Install dependencies

```
pip install pandas sqlalchemy psycopg2-binary
```

### 2. Pastikan PostgreSQL sudah running

* Database: `belajar_sql`
* User: `postgres`
* Password: `postgres`

### 3. Jalankan script

```
python main.py
```

---

## 🐳 How to Run (Docker)

### 1. Build image

```
docker build -t edts-app .
```

### 2. Run container

```
docker run -e DB_HOST=host.docker.internal edts-app
```

---

## 📊 Output

### 1. Database

* Table `data` → clean data
* Table `data_reject` → duplicate data

### 2. File Output (folder target)

* `data_YYYYMMDDHHMMSS.json`
* `data_reject_YYYYMMDDHHMMSS.csv`

---

## ✅ Validation

* Data clean tidak memiliki duplicate `ids`
* Total data:

```
clean + reject = total data awal
```

---

## ⚠️ Notes

* Nama file output menggunakan timestamp sesuai requirement
* Struktur JSON mengikuti format yang diberikan
* Database menggunakan PostgreSQL lokal

---

## 🚀 Improvement

Beberapa improvement yang dapat dilakukan:

* Menambahkan logging system
* Menambahkan unit test (pytest/unittest)
* Menggunakan scheduler (Airflow / Cron)
* Menggunakan environment configuration yang lebih fleksibel

---

## 👤 Author

Bryan Tegar Mahardika
