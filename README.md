# Download Speed Check

A small command-line tool that downloads a URL 10 times in sequence, waits for each response body to finish, and reports the average request time, total downloaded data, and average download speed.

The reported speed is in **MiB/s**, where 1 MiB = 1,048,576 bytes. It is calculated as the total bytes received divided by the combined time spent completing all 10 requests. This measures application-level response-body throughput, so network latency and server response time are included.

## Requirements

- Python 3.10 or newer
- No third-party packages

## Run

```bash
python download_speed.py https://example.com/image.jpg
```

On some systems, use `python3` instead of `python`:

```bash
python3 download_speed.py https://example.com/image.jpg
```

The URL must use HTTP or HTTPS. Each request has a 60-second timeout. If any request fails, the script prints an error and exits with a non-zero status.

## Example output

```text
Request 1/10: 1,234,567 bytes in 0.521 s
...
Request 10/10: 1,234,567 bytes in 0.488 s

Summary
Average request time: 0.503 s
Total downloaded: 12,345,670 bytes (11.773 MiB)
Average download speed: 2.346 MiB/s
```
