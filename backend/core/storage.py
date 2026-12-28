import mimetypes
import os
import re
import unicodedata
from urllib.parse import quote

import requests
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible


def sanitize_storage_path(name: str) -> str:
    """Normaliza acentos e caracteres especiais para chaves válidas no Supabase Storage."""
    name = name.replace("\\", "/").lstrip("/")
    parts = name.split("/")
    clean_parts = []
    for part in parts:
        normalized = unicodedata.normalize("NFKD", part).encode("ascii", "ignore").decode("ascii")
        normalized = re.sub(r"[^A-Za-z0-9._-]+", "_", normalized)
        normalized = re.sub(r"\.{2,}", ".", normalized)
        clean_parts.append(normalized)
    return "/".join(clean_parts)


@deconstructible
class SupabaseStorage(Storage):
    def __init__(self, bucket_name=None):
        self.supabase_url = os.getenv("SUPABASE_URL", "").rstrip("/")
        self.service_key = os.getenv("SUPABASE_SERVICE_KEY", "")
        self.bucket = bucket_name or os.getenv("SUPABASE_BUCKET", "media")

    def _headers(self, content_type=None):
        headers = {
            "apikey": self.service_key,
            "Authorization": f"Bearer {self.service_key}",
        }
        if content_type:
            headers["Content-Type"] = content_type
        return headers

    def _save(self, name, content):
        clean_name = sanitize_storage_path(name)
        content_type = (
            getattr(content, "content_type", None)
            or mimetypes.guess_type(clean_name)[0]
            or "application/octet-stream"
        )
        data = content.read()

        url = f"{self.supabase_url}/storage/v1/object/{self.bucket}/{quote(clean_name, safe='/')}"
        headers = self._headers(content_type)
        headers["x-upsert"] = "true"

        res = requests.post(url, headers=headers, data=data, timeout=30)
        if res.status_code not in (200, 201):
            raise IOError(f"Erro ao enviar imagem para o Supabase Storage ({res.status_code}): {res.text}")
        return clean_name

    def url(self, name):
        clean_path = name.replace("\\", "/").lstrip("/")
        return f"{self.supabase_url}/storage/v1/object/public/{self.bucket}/{quote(clean_path, safe='/')}"

    def exists(self, name):
        return False

    def delete(self, name):
        if not name:
            return
        clean_path = name.replace("\\", "/").lstrip("/")
        url = f"{self.supabase_url}/storage/v1/object/{self.bucket}/{quote(clean_path, safe='/')}"
        requests.delete(url, headers=self._headers(), timeout=15)
