import asyncio
import tempfile
import mimetypes
from pathlib import Path
from typing import List
from urllib.parse import urlparse

import httpx
from config import Config


class Downloader:
    MAX_SIZE = Config.MAX_DOWNLOAD_SIZE
    TIMEOUT = httpx.Timeout(Config.DOWNLOAD_TIMEOUT, connect=Config.DOWNLOAD_CONNECT_TIMEOUT)

    @staticmethod
    def _get_extension(resp: httpx.Response, url_path: str) -> str:
        # Try Content-Type
        content_type = resp.headers.get("content-type", "").split(";")[0]
        ext = mimetypes.guess_extension(content_type) if content_type else None
        if ext:
            return ext
        # Fallback to URL suffix
        return Path(url_path).suffix or ""

    @staticmethod
    async def fetch(url: str) -> Path | None:
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https"):
            return None
        async with httpx.AsyncClient(timeout=Downloader.TIMEOUT) as client:
            try:
                resp = await client.get(url, follow_redirects=True)
                resp.raise_for_status()
                total = 0
                ext = Downloader._get_extension(resp, parsed.path)
                tmp = tempfile.NamedTemporaryFile(delete=False, suffix=ext)

                async for chunk in resp.aiter_bytes(8192):
                    total += len(chunk)
                    if total > Downloader.MAX_SIZE:
                        tmp.close()
                        Path(tmp.name).unlink(missing_ok=True)
                        return None
                    tmp.write(chunk)
                tmp.close()
                return Path(tmp.name)
            except Exception:
                return None

    @staticmethod
    async def fetch_many(urls: List[str]) -> List[Path]:
        tasks = [Downloader.fetch(url) for url in urls]
        files = await asyncio.gather(*tasks)
        return [file for file in files if file and file.is_file()]
