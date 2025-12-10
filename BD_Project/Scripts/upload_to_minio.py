from minio import Minio
from minio.error import S3Error
import os
from pathlib import Path

# -------------------------
# MinIO Configuration
# -------------------------
MINIO_ENDPOINT = "localhost:9000"
ACCESS_KEY = "bdprojectfcds4"
SECRET_KEY = "bdprojectfcds4"
BUCKET = "bronze"

FILES_TO_UPLOAD = [
    ("./Data/weather_raw.csv", "weather_raw.csv"),
    ("./Data/traffic_raw.csv", "traffic_raw.csv"),
]

# -------------------------
# MinIO Client
# -------------------------
client = Minio(
    MINIO_ENDPOINT,
    access_key=ACCESS_KEY,
    secret_key=SECRET_KEY,
    secure=False
)

# -------------------------
# Upload Files
# -------------------------
def upload_files():
    for local_path, object_name in FILES_TO_UPLOAD:
        try:
            if not os.path.exists(local_path):
                print(f" File not found: {local_path}")
                continue
            
            print(f" Uploading {local_path} → {BUCKET}/{object_name}")
            client.fput_object(BUCKET, object_name, local_path)
            print(f" Uploaded: {object_name}")

        except S3Error as e:
            print(f" Upload failed for {object_name}: {e}")

if __name__ == "__main__":
    upload_files()
