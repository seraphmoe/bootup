import time
import sys
import random

import boot_config as config

def slow_print(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def progress_bar(label, duration=2, steps=20, char='█'):
    print(label, end='', flush=True)
    for i in range(steps):
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(duration / steps)
    print(" [OK]")

def bootup_sequence():
    print(config.COLOR_BANNER, end='')
    
    time.sleep(0.5)
    slow_print("╔" + "═" * 58 + "╗")
    slow_print("║" + " " * 58 + "║")
    slow_print("║" + "SERAPH-OS BIOS SETUP UTILITY - Version 6.7.0".center(58) + "║")
    slow_print("║" + " " * 58 + "║")
    slow_print("╚" + "═" * 58 + "╝")
    
    print(config.COLOR_RESET)
    print()
    time.sleep(1)
    
    slow_print("POST (Power-On Self Test) Starting...", delay=0.02)
    time.sleep(0.5)
    
    tests = [
        ("Cuteness Test", 3),
        ("Silliness Test", 2),
        ("Breedability Test", 1.5),
        ("Intelligence Test", 0.8),
        ("Hard Disk Drive Test", 1.2),
        ("BPD Spiral Test", 3),
        ("AGP Hon Test", 0.6),
        ("Lesbian Dyke Test", 0.6),
    ]
    
    for test_name, duration in tests:
        progress_bar(f"  {test_name}: ", duration=duration, steps=16)
    
    print()
    time.sleep(0.5)
    slow_print("All tests passed successfully!", delay=0.02)
    print()
    time.sleep(1)
    
    slow_print("Boot sequence starting from Hard Drive (C:)...", delay=0.02)
    print()
    time.sleep(0.5)
    
    progress_bar("  Loading boot sector: ", duration=2)
    progress_bar("  Decompressing kernel: ", duration=3)
    
    print()
    time.sleep(0.5)
    
    slow_print("Mounting filesystems...", delay=0.02)
    filesystems = [
        "  /dev/hda1 on / type ext3 [OK]",
        "  /dev/hda2 on /home type ext3 [OK]",
        "  /dev/hdb1 on /media type vfat [OK]",
    ]
    
    for fs in filesystems:
        slow_print(fs, delay=0.01)
        time.sleep(0.2)
    
    print()
    time.sleep(0.5)
    
    slow_print("Starting network services...", delay=0.02)
    services = [
        "  eth0: configured [OK]",
        "  DNS resolver: initialized [OK]",
        "  SSH daemon: started [OK]",
    ]
    
    for service in services:
        slow_print(service, delay=0.01)
        time.sleep(0.2)
    
    print()
    time.sleep(0.5)
    slow_print("═" * 60, delay=0.01)
    slow_print("SYSTEM BOOT COMPLETED SUCCESSFULLY", delay=0.02)
    slow_print("═" * 60, delay=0.01)
    
    print()
    time.sleep(0.5)
    slow_print("Entering shell...", delay=0.03)
    print()

if __name__ == "__main__":
    bootup_sequence()