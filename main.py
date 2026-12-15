import socket as sc
import time
import argparse
from concurrent.futures import ThreadPoolExecutor

parser = argparse.ArgumentParser(description="Simple port scanner")
parser.add_argument("host")
parser.add_argument("-p", "--port", default="1-1024")
parser.add_argument("-o", "--output", help="save results to file")
args = parser.parse_args()
host = args.host
ports = args.port
start, end = ports.split("-")
start = int(start)
end = int(end)
services = {
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        135: "MSRPC",
        139: "NetBIOS",
        143: "IMAP",
        443: "HTTPS",
        445: "SMB",
        3306: "MySQL",
        3389: "RDP"
    }
start_time = time.time()
found = []


def scan_port(host, port):
      s = sc.socket(sc.AF_INET, sc.SOCK_STREAM)
      s.settimeout(0.3)
      result = s.connect_ex((host, port))
      banner = ""
      try:
          if port in (80, 8080):
              s.send(b"HEAD / HTTP/1.0\r\n\r\n")
          s.settimeout(1)
          data = s.recv(1024).decode(errors="ignore")
          lines = data.splitlines()
          if lines:
              banner = lines[0]
              for line in lines:
                  if line.lower().startswith("server:"):
                      banner = line
      except OSError:
          pass
      s.close()

      if result == 0:
        vi = service(port)
        line = f"{port}/tcp open {vi}  {banner}"
        print(line)
        found.append(line)
      return
def service(num):
    return services.get(num, "unknown")

try:
    sc.gethostbyname(host)
except sc.gaierror:
    print(f"invalid host: {host}")
    exit()
try:
    with ThreadPoolExecutor(max_workers=100) as executor:
        results = executor.map(lambda p: scan_port(host, p), range(start, end + 1))
except KeyboardInterrupt:
    print("\nscan stopped by user")
    exit()

if not found:
    print("no open ports found")

if args.output:
    found.sort(key=lambda l: int(l.split("/")[0]))
    with open(args.output, "w") as f:
        f.write(f"Scan results for {host}\n")
        for line in found:
            f.write(line + "\n")
    print(f"saved to {args.output}")

print(f"Time taken: {round(time.time() - start_time, 2)} seconds")
