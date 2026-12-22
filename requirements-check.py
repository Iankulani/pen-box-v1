#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║  pen-Box-v1 Requirements Checker                                             ║
║  Validates all dependencies are installed and working correctly              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import sys
import importlib
import subprocess
import platform
import os

# Color codes
class Colors:
    RESET = '\033[0m' if os.name != 'nt' else ''
    BOLD = '\033[1m' if os.name != 'nt' else ''
    RED = '\033[91m' if os.name != 'nt' else ''
    GREEN = '\033[92m' if os.name != 'nt' else ''
    YELLOW = '\033[93m' if os.name != 'nt' else ''
    BLUE = '\033[94m' if os.name != 'nt' else ''
    CYAN = '\033[96m' if os.name != 'nt' else ''
    WHITE = '\033[97m' if os.name != 'nt' else ''

# Core requirements (module_name, pip_name, required, description)
REQUIREMENTS = [
    # Core
    ("requests", "requests", True, "HTTP library for API calls"),
    ("urllib3", "urllib3", True, "HTTP client (dependency of requests)"),
    
    # Visualization
    ("matplotlib", "matplotlib", True, "Plotting library for graphics"),
    ("seaborn", "seaborn", True, "Statistical data visualization"),
    ("numpy", "numpy", True, "Numerical computing library"),
    ("PIL", "Pillow", True, "Image processing library"),
    
    # PDF
    ("reportlab", "reportlab", True, "PDF generation library"),
    
    # Messaging platforms (optional)
    ("discord", "discord.py", False, "Discord bot integration"),
    ("telegram", "python-telegram-bot", False, "Telegram bot integration"),
    ("slack_sdk", "slack-sdk", False, "Slack integration"),
    
    # Google Chat (optional)
    ("google.oauth2", "google-auth", False, "Google authentication"),
    ("googleapiclient", "google-api-python-client", False, "Google API client"),
    
    # Web app (optional)
    ("flask", "Flask", False, "Web application framework"),
    ("flask_cors", "flask-cors", False, "CORS support for Flask"),
    
    # Utilities
    ("httpx", "httpx", False, "Modern HTTP client"),
    ("dotenv", "python-dotenv", False, "Environment variable management"),
    ("dateutil", "python-dateutil", False, "Date/time utilities"),
    ("yaml", "PyYAML", False, "YAML parser"),
    ("tqdm", "tqdm", False, "Progress bars"),
    ("colorama", "colorama", False, "Cross-platform colored terminal text"),
    ("dns", "dnspython", False, "DNS resolution"),
    ("whois", "python-whois", False, "WHOIS lookup"),
    ("netaddr", "netaddr", False, "Network address manipulation"),
    ("aiohttp", "aiohttp", False, "Async HTTP client"),
    
    # Testing
    ("pytest", "pytest", False, "Testing framework"),
    ("pytest_cov", "pytest-cov", False, "Coverage plugin for pytest"),
]

# Python version requirements
MIN_PYTHON_VERSION = (3, 8)
RECOMMENDED_PYTHON_VERSION = (3, 10)


def check_python_version():
    """Check Python version"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}  Python Version Check{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}\n")
    
    current = sys.version_info[:2]
    print(f"  Current Python version: {Colors.CYAN}{platform.python_version()}{Colors.RESET}")
    print(f"  Platform: {Colors.CYAN}{platform.system()} {platform.release()}{Colors.RESET}")
    
    if current < MIN_PYTHON_VERSION:
        print(f"  {Colors.RED}✗ Python {MIN_PYTHON_VERSION[0]}.{MIN_PYTHON_VERSION[1]}+ is required!{Colors.RESET}")
        return False
    elif current < RECOMMENDED_PYTHON_VERSION:
        print(f"  {Colors.YELLOW}⚠ Python {RECOMMENDED_PYTHON_VERSION[0]}.{RECOMMENDED_PYTHON_VERSION[1]}+ recommended{Colors.RESET}")
        return True
    else:
        print(f"  {Colors.GREEN}✓ Python version is compatible{Colors.RESET}")
        return True


def check_pip():
    """Check pip is available"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}  pip Check{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}\n")
    
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            capture_output=True, text=True, timeout=10
        )
        if result.returncode == 0:
            print(f"  {Colors.GREEN}✓ {result.stdout.strip()}{Colors.RESET}")
            return True
        else:
            print(f"  {Colors.RED}✗ pip is not working correctly{Colors.RESET}")
            return False
    except Exception as e:
        print(f"  {Colors.RED}✗ pip not found: {e}{Colors.RESET}")
        return False


def check_module(module_name, pip_name, required, description):
    """Check a single module"""
    try:
        mod = importlib.import_module(module_name)
        version = getattr(mod, "__version__", "unknown")
        status = f"{Colors.GREEN}✓{Colors.RESET}"
        print(f"  {status} {Colors.CYAN}{module_name:<20}{Colors.RESET} "
              f"v{version:<12} {Colors.BLUE}{description}{Colors.RESET}")
        return True, version
    except ImportError:
        if required:
            status = f"{Colors.RED}✗{Colors.RESET}"
            print(f"  {status} {Colors.RED}{module_name:<20}{Colors.RESET} "
                  f"{'MISSING':<12} {Colors.RED}{description} (REQUIRED){Colors.RESET}")
            return False, None
        else:
            status = f"{Colors.YELLOW}○{Colors.RESET}"
            print(f"  {status} {Colors.YELLOW}{module_name:<20}{Colors.RESET} "
                  f"{'NOT INSTALLED':<12} {Colors.YELLOW}{description} (optional){Colors.RESET}")
            return True, None
    except Exception as e:
        status = f"{Colors.RED}✗{Colors.RESET}"
        print(f"  {status} {Colors.RED}{module_name:<20}{Colors.RESET} "
              f"{'ERROR':<12} {Colors.RED}{str(e)[:40]}{Colors.RESET}")
        return False, None


def check_all_modules():
    """Check all required modules"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}  Module Dependencies Check{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}\n")
    
    required_ok = True
    optional_missing = []
    results = {}
    
    for module_name, pip_name, required, description in REQUIREMENTS:
        ok, version = check_module(module_name, pip_name, required, description)
        results[module_name] = {"ok": ok, "version": version, "required": required, "pip_name": pip_name}
        if not ok and required:
            required_ok = False
        elif not ok and not required:
            optional_missing.append((module_name, pip_name, description))
    
    return required_ok, results, optional_missing


def check_sqlite():
    """Check SQLite availability"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}  SQLite Check{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}\n")
    
    try:
        import sqlite3
        version = sqlite3.sqlite_version
        print(f"  {Colors.GREEN}✓{Colors.RESET} SQLite {Colors.CYAN}v{version}{Colors.RESET} is available")
        return True
    except Exception as e:
        print(f"  {Colors.RED}✗ SQLite not available: {e}{Colors.RESET}")
        return False


def check_network():
    """Check network connectivity"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}  Network Connectivity Check{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}\n")
    
    try:
        import socket
        socket.create_connection(("8.8.8.8", 53), timeout=5)
        print(f"  {Colors.GREEN}✓{Colors.RESET} Network connectivity is available")
        return True
    except Exception as e:
        print(f"  {Colors.YELLOW}⚠{Colors.RESET} Network connectivity check failed: {e}")
        print(f"  {Colors.YELLOW}  Some features (threat intel, geolocation) may not work{Colors.RESET}")
        return True  # Not fatal


def check_directories():
    """Check required directories"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}  Directory Check{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}\n")
    
    directories = [
        ".penbox",
        "penbox_reports",
        "penbox_reports/scans",
        "penbox_reports/blocked",
        "penbox_reports/graphics",
        "penbox_temp",
        ".penbox/threat_intel",
        ".penbox/webapp",
    ]
    
    all_ok = True
    for d in directories:
        if os.path.exists(d):
            print(f"  {Colors.GREEN}✓{Colors.RESET} {Colors.CYAN}{d}{Colors.RESET}")
        else:
            try:
                os.makedirs(d, exist_ok=True)
                print(f"  {Colors.GREEN}✓{Colors.RESET} {Colors.CYAN}{d}{Colors.RESET} (created)")
            except Exception as e:
                print(f"  {Colors.RED}✗{Colors.RESET} {Colors.RED}{d}{Colors.RESET}: {e}")
                all_ok = False
    
    return all_ok


def install_missing(missing_packages):
    """Install missing packages"""
    if not missing_packages:
        return True
    
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}  Installing Missing Packages{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}\n")
    
    for pip_name, description in missing_packages:
        print(f"  Installing {Colors.CYAN}{pip_name}{Colors.RESET}...")
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", pip_name],
                capture_output=True, text=True, timeout=120
            )
            if result.returncode == 0:
                print(f"  {Colors.GREEN}✓{Colors.RESET} {pip_name} installed successfully")
            else:
                print(f"  {Colors.RED}✗{Colors.RESET} Failed to install {pip_name}: {result.stderr[:100]}")
        except Exception as e:
            print(f"  {Colors.RED}✗{Colors.RESET} Error installing {pip_name}: {e}")
    
    return True


def print_summary(results, optional_missing, required_ok):
    """Print final summary"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}  SUMMARY{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}\n")
    
    total = len(results)
    installed = sum(1 for r in results.values() if r["ok"])
    required_total = sum(1 for r in results.values() if r["required"])
    required_installed = sum(1 for r in results.values() if r["required"] and r["ok"])
    optional_total = sum(1 for r in results.values() if not r["required"])
    optional_installed = sum(1 for r in results.values() if not r["required"] and r["ok"])
    
    print(f"  Total modules checked:    {Colors.CYAN}{total}{Colors.RESET}")
    print(f"  Installed:                {Colors.GREEN}{installed}{Colors.RESET}")
    print(f"  Required:                 {Colors.CYAN}{required_installed}/{required_total}{Colors.RESET}")
    print(f"  Optional:                 {Colors.YELLOW}{optional_installed}/{optional_total}{Colors.RESET}")
    print(f"  Missing optional:         {Colors.YELLOW}{len(optional_missing)}{Colors.RESET}")
    
    print()
    if required_ok:
        print(f"  {Colors.GREEN}{Colors.BOLD}✓ ALL REQUIRED DEPENDENCIES ARE INSTALLED{Colors.RESET}")
        print(f"  {Colors.GREEN}  pen-Box-v1 is ready to run!{Colors.RESET}")
    else:
        print(f"  {Colors.RED}{Colors.BOLD}✗ SOME REQUIRED DEPENDENCIES ARE MISSING{Colors.RESET}")
        print(f"  {Colors.RED}  Please install missing required packages:{Colors.RESET}")
        
        missing_required = [
            r["pip_name"] for r in results.values() 
            if r["required"] and not r["ok"]
        ]
        for pkg in missing_required:
            print(f"    {Colors.RED}pip install {pkg}{Colors.RESET}")
    
    if optional_missing:
        print(f"\n  {Colors.YELLOW}Optional packages not installed:{Colors.RESET}")
        for mod, pip_name, desc in optional_missing:
            print(f"    {Colors.YELLOW}○{Colors.RESET} {pip_name} - {desc}")
        print(f"\n  {Colors.YELLOW}To install all optional: pip install {' '.join(p for _, p, _ in optional_missing)}{Colors.RESET}")
    
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}\n")


def main():
    """Main entry point"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}╔{'═'*68}╗{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}║{' '*15}pen-Box-v1 Requirements Checker{' '*22}║{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}║{' '*22}Version 1.0.0{' '*29}║{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}╚{'═'*68}╝{Colors.RESET}")
    
    # Check Python version
    if not check_python_version():
        print(f"\n{Colors.RED}Please upgrade Python to {MIN_PYTHON_VERSION[0]}.{MIN_PYTHON_VERSION[1]}+{Colors.RESET}")
        sys.exit(1)
    
    # Check pip
    if not check_pip():
        print(f"\n{Colors.RED}Please install pip first{Colors.RESET}")
        sys.exit(1)
    
    # Check all modules
    required_ok, results, optional_missing = check_all_modules()
    
    # Check SQLite
    check_sqlite()
    
    # Check network
    check_network()
    
    # Check directories
    check_directories()
    
    # Print summary
    print_summary(results, optional_missing, required_ok)
    
    # Offer to install missing
    if not required_ok:
        try:
            response = input(f"{Colors.YELLOW}Install missing required packages now? (y/n): {Colors.RESET}")
            if response.lower() == 'y':
                missing = [
                    (r["pip_name"], "") for r in results.values() 
                    if r["required"] and not r["ok"]
                ]
                install_missing(missing)
                print(f"\n{Colors.GREEN}Installation complete. Please re-run this script to verify.{Colors.RESET}")
        except KeyboardInterrupt:
            pass
        
        sys.exit(1)
    
    if optional_missing:
        try:
            response = input(f"{Colors.YELLOW}Install missing optional packages? (y/n): {Colors.RESET}")
            if response.lower() == 'y':
                install_missing([(p, d) for _, p, d in optional_missing])
        except KeyboardInterrupt:
            pass
    
    print(f"{Colors.GREEN}✓ Requirements check complete!{Colors.RESET}")
    sys.exit(0)


if __name__ == "__main__":
    main()
