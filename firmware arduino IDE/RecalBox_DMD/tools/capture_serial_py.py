import serial, sys, time, datetime, os
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "serial_logs", "dmd_pyserial_" + datetime.datetime.now().strftime("%Y-%m-%d_%H%M%S") + ".txt")
os.makedirs(os.path.dirname(out), exist_ok=True)
s = serial.Serial(); s.port = sys.argv[1] if len(sys.argv) > 1 else "COM4"; s.baudrate = 115200; s.timeout = 0.5; s.dtr = False; s.rts = False; s.open()
print("=== %s -> %s ===" % (s.port, out), flush=True)
buf = b""
with open(out, "a", encoding="utf-8", buffering=1) as f:
    while True:
        b = s.read(256)
        if not b: continue
        buf += b
        while b"\n" in buf:
            line, buf = buf.split(b"\n", 1)
            t = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3] + " " + line.decode("utf-8", "replace").rstrip("\r")
            f.write(t + "\n"); print(t, flush=True)
