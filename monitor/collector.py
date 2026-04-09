# only job is to spawn powermetrics subprocess and stream raw plist bytes out. does not know about parsing or storage.
import subprocess


def start():
    print("Starting process...")
    return subprocess.Popen(
        [
            "sudo",
            "powermetrics",
            "--samplers",
            "gpu_power,cpu_power,ane_power,thermal",
            "-i",
            "1000",
            "-f",
            "plist",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )


def stream(proc):
    buffer = b""  # b"" is an empty bytes object; powermetrics output is raw bytes, not a string
    for chunk in proc.stdout:
        buffer += chunk
        if b"</plist>" in buffer:
            end = buffer.index(b"</plist>") + len(b"</plist>")
            yield buffer[:end]  # yield pauses here and sends one complete plist to the caller
            buffer = buffer[end:]  # keep anything after </plist> (start of the next plist)
