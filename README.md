# Paccafe Data Pipeline
## Pendahuluan

Pemilik toko paccafe mengalami kesulitan melakukan analisis transaksi pada tokonya. Hal ini karena mereka memiliki 2 data source, yaitu data `relational database` dan `spreadseet`.
- Database: berisi informasi customer, employees, inventory_tracking, order_details, orders dan products
- Spreadsheet: berisi informasi cabang toko

Solusi yang ditawarkan adalah membuat sebuah data pipeline yang mana melakukan integrasi dari data source menjadi data target untuk kebutuhan analisis. Pipeline yang ditawarkan meliputi beberapa langkah berikut:

1. Data Extraction: Menggunakan full extraction pada source spreadsheet dan incremental extraction pada database
2. Data Load: 
   - Load Staging: Menyimpan data source sementara ke dalama staging database tanpa transformasi.
   - Final Load: Menyimpan data hasil transformasi ke dalam database warehouse.
   - Failure Handling: menyimpan data yang gagal load, baik staging maupun final, kedalam object storage
3. Data Transformation: Mencakup pembersihan data yang hilang, mengubah format data atau masalah terkait data quality yang dapat mengganggun analisis.
4. Data Validation: Memastikan data yang telaj ditransformasi memenuhi kualitas yang ditetapkan.

`Tools yang digunakan`
- Python: Untuk membuat data pipeline.
- PostgreSQL: Untuk menyimpan log, staging dan final data storage.
- MinIO: Untuk menyimpan failure data.
- Docker: Untuk menjalankan minio dan mengakses database PostgreSQL.
