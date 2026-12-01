"""Measure sequential HTTP download speed for a URL."""

from __future__ import annotations

import argparse
import sys
import time
from urllib.error import URLError
from urllib.request import Request, urlopen

REQUEST_COUNT = 10
CHUNK_SIZE = 64 * 1024
TIMEOUT_SECONDS = 60


def download_once(url: str) -> tuple[int, float]:
    """Download one response completely and return its byte count and duration."""
    request = Request(url, headers={"User-Agent": "DownloadSpeedCheck/1.0"})
    started_at = time.perf_counter()
    downloaded_bytes = 0

    with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        while chunk := response.read(CHUNK_SIZE):
            downloaded_bytes += len(chunk)

    return downloaded_bytes, time.perf_counter() - started_at


def parse_args() -> argparse.Namespace:
    """Parse and validate the command-line URL argument."""
    parser = argparse.ArgumentParser(
        description="Download a URL 10 times in sequence and measure the transfer speed."
    )
    parser.add_argument("url", help="HTTP or HTTPS URL to download")
    args = parser.parse_args()

    if not args.url.startswith(("http://", "https://")):
        parser.error("URL must start with http:// or https://")

    return args


def main() -> int:
    """Run the downloads and print average time, total size, and average speed."""
    args = parse_args()
    total_bytes = 0
    total_seconds = 0.0

    try:
        for attempt in range(1, REQUEST_COUNT + 1):
            byte_count, elapsed = download_once(args.url)
            total_bytes += byte_count
            total_seconds += elapsed
            print(
                f"Request {attempt}/{REQUEST_COUNT}: "
                f"{byte_count:,} bytes in {elapsed:.3f} s"
            )
    except (URLError, TimeoutError, OSError) as error:
        print(f"Download failed: {error}", file=sys.stderr)
        return 1

    average_seconds = total_seconds / REQUEST_COUNT
    total_mebibytes = total_bytes / (1024**2)
    speed_mebibytes_per_second = (
        total_bytes / total_seconds / (1024**2) if total_seconds else 0.0
    )

    print("\nSummary")
    print(f"Average request time: {average_seconds:.3f} s")
    print(f"Total downloaded: {total_bytes:,} bytes ({total_mebibytes:.3f} MiB)")
    print(f"Average download speed: {speed_mebibytes_per_second:.3f} MiB/s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
