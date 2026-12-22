#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║   ██████╗ ███████╗███╗   ██╗    ██████╗  ██████╗ ██╗  ██╗    ██╗             ║
║   ██╔══██╗██╔════╝████╗  ██║    ██╔══██╗██╔═══██╗╚██╗██╔╝   ███║             ║
║   ██████╔╝█████╗  ██╔██╗ ██║    ██████╔╝██║   ██║ ╚███╔╝    ╚██║             ║
║   ██╔═══╝ ██╔══╝  ██║╚██╗██║    ██╔══██╗██║   ██║ ██╔██╗     ██║             ║
║   ██║     ███████╗██║ ╚████║    ██████╔╝╚██████╔╝██╔╝ ██╗   ██║             ║
║   ╚═╝     ╚══════╝╚═╝  ╚═══╝    ╚═════╝  ╚═════╝ ╚═╝  ╚═╝   ╚═╝             ║
║                                                                              ║
║   pen-Box-v1: Advanced Cybersecurity Threat Detection & Analysis Tool        ║
║   Version: 1.0.0 | Blue Theme Edition                                        ║
║   Author: Ian Carter Kulani                                                  ║
║   License: MIT                                                               ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import os
import sys
import json
import time
import socket
import threading
import subprocess
import requests
import logging
import platform
import sqlite3
import ipaddress
import re
import datetime
import shutil
import hashlib
import base64
import random
import string
import uuid
import ssl
import urllib3
import urllib.parse
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any, Union
from dataclasses import dataclass, asdict, field
from collections import Counter, defaultdict
from enum import Enum
from concurrent.futures import ThreadPoolExecutor, as_completed
from functools import wraps
import inspect
import traceback

# Suppress SSL warnings for security scanning
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ============================================================================
# WINDOWS ENCODING FIX
# ============================================================================
if platform.system().lower() == 'windows':
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

# ============================================================================
# DATA VISUALIZATION IMPORTS
# ============================================================================
try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import matplotlib.patches as mpatches
    from matplotlib.patches import Circle, Wedge, FancyBboxPatch
    import matplotlib.dates as mdates
    import seaborn as sns
    import numpy as np
    VISUALIZATION_AVAILABLE = True
except ImportError:
    VISUALIZATION_AVAILABLE = False
    print("⚠️ Warning: matplotlib/seaborn not available. Install with: pip install matplotlib seaborn numpy")

# ============================================================================
# PDF GENERATION IMPORTS
# ============================================================================
try:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
        Image, PageBreak, KeepTogether, Frame, PageTemplate
    )
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch, mm
    from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
    from reportlab.pdfgen import canvas
    from reportlab.graphics.shapes import Drawing, Rect, String, Line
    from reportlab.graphics import renderPDF
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False
    print("⚠️ Warning: reportlab not available. Install with: pip install reportlab")

# ============================================================================
# MESSAGING PLATFORM IMPORTS
# ============================================================================
try:
    import discord
    from discord.ext import commands
    from discord import File
    DISCORD_AVAILABLE = True
except ImportError:
    DISCORD_AVAILABLE = False
    print("⚠️ Warning: discord.py not available. Install with: pip install discord.py")

try:
    from telegram import Bot, Update
    from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
    TELEGRAM_AVAILABLE = True
except ImportError:
    TELEGRAM_AVAILABLE = False
    print("⚠️ Warning: python-telegram-bot not available. Install with: pip install python-telegram-bot")

try:
    from slack_sdk import WebClient
    from slack_sdk.errors import SlackApiError
    SLACK_AVAILABLE = True
except ImportError:
    SLACK_AVAILABLE = False
    print("⚠️ Warning: slack-sdk not available. Install with: pip install slack-sdk")

try:
    from google.oauth2 import service_account
    from googleapilib import build
    GOOGLE_CHAT_AVAILABLE = True
except ImportError:
    GOOGLE_CHAT_AVAILABLE = False
    print("⚠️ Warning: Google Chat SDK not available. Install with: pip install google-auth google-api-python-client")

try:
    from flask import Flask, request, jsonify, render_template_string
    from flask_cors import CORS
    FLASK_AVAILABLE = True
except ImportError:
    FLASK_AVAILABLE = False
    print("⚠️ Warning: Flask not available. Install with: pip install flask flask-cors")

# ============================================================================
# COLOR HANDLING - BLUE THEME
# ============================================================================
class Colors:
    """Terminal color codes - Blue theme focused"""
    RESET = '\033[0m' if os.name != 'nt' else ''
    BOLD = '\033[1m' if os.name != 'nt' else ''
    DIM = '\033[2m' if os.name != 'nt' else ''
    UNDERLINE = '\033[4m' if os.name != 'nt' else ''
    BLINK = '\033[5m' if os.name != 'nt' else ''
    REVERSE = '\033[7m' if os.name != 'nt' else ''
    
    # Standard colors
    BLACK = '\033[30m' if os.name != 'nt' else ''
    RED = '\033[91m' if os.name != 'nt' else ''
    GREEN = '\033[92m' if os.name != 'nt' else ''
    YELLOW = '\033[93m' if os.name != 'nt' else ''
    BLUE = '\033[94m' if os.name != 'nt' else ''
    MAGENTA = '\033[95m' if os.name != 'nt' else ''
    CYAN = '\033[96m' if os.name != 'nt' else ''
    WHITE = '\033[97m' if os.name != 'nt' else ''
    
    # Extended colors
    DARK_BLUE = '\033[38;5;25m' if os.name != 'nt' else ''
    ROYAL_BLUE = '\033[38;5;27m' if os.name != 'nt' else ''
    SKY_BLUE = '\033[38;5;39m' if os.name != 'nt' else ''
    LIGHT_BLUE = '\033[38;5;117m' if os.name != 'nt' else ''
    NAVY = '\033[38;5;17m' if os.name != 'nt' else ''
    STEEL_BLUE = '\033[38;5;67m' if os.name != 'nt' else ''
    SLATE_BLUE = '\033[38;5;61m' if os.name != 'nt' else ''
    DODGER_BLUE = '\033[38;5;33m' if os.name != 'nt' else ''
    DEEP_SKY = '\033[38;5;38m' if os.name != 'nt' else ''
    
    # Background colors
    BG_BLACK = '\033[40m' if os.name != 'nt' else ''
    BG_RED = '\033[41m' if os.name != 'nt' else ''
    BG_GREEN = '\033[42m' if os.name != 'nt' else ''
    BG_YELLOW = '\033[43m' if os.name != 'nt' else ''
    BG_BLUE = '\033[44m' if os.name != 'nt' else ''
    BG_MAGENTA = '\033[45m' if os.name != 'nt' else ''
    BG_CYAN = '\033[46m' if os.name != 'nt' else ''
    BG_WHITE = '\033[47m' if os.name != 'nt' else ''
    BG_DARK_BLUE = '\033[48;5;17m' if os.name != 'nt' else ''
    BG_NAVY = '\033[48;5;17m' if os.name != 'nt' else ''

# ============================================================================
# CONFIGURATION CONSTANTS
# ============================================================================
APP_NAME = "pen-Box-v1"
APP_VERSION = "1.0.0"
APP_AUTHOR = "Security Research Team"
APP_DESCRIPTION = "Advanced Cybersecurity Threat Detection & Analysis Tool"
APP_LICENSE = "MIT"

CONFIG_DIR = ".penbox"
CONFIG_FILE = os.path.join(CONFIG_DIR, "config.json")
DISCORD_CONFIG_FILE = os.path.join(CONFIG_DIR, "discord_config.json")
TELEGRAM_CONFIG_FILE = os.path.join(CONFIG_DIR, "telegram_config.json")
SLACK_CONFIG_FILE = os.path.join(CONFIG_DIR, "slack_config.json")
GOOGLE_CHAT_CONFIG_FILE = os.path.join(CONFIG_DIR, "google_chat_config.json")
DATABASE_FILE = os.path.join(CONFIG_DIR, "penbox.db")
LOG_FILE = os.path.join(CONFIG_DIR, "penbox.log")
REPORT_DIR = "penbox_reports"
SCAN_RESULTS_DIR = os.path.join(REPORT_DIR, "scans")
BLOCKED_IPS_DIR = os.path.join(REPORT_DIR, "blocked")
GRAPHICS_DIR = os.path.join(REPORT_DIR, "graphics")
TEMP_DIR = "penbox_temp"
THREAT_INTEL_DIR = os.path.join(CONFIG_DIR, "threat_intel")
WEBAPP_DIR = os.path.join(CONFIG_DIR, "webapp")

# Create directories
DIRECTORIES = [
    CONFIG_DIR, REPORT_DIR, SCAN_RESULTS_DIR, BLOCKED_IPS_DIR,
    GRAPHICS_DIR, TEMP_DIR, THREAT_INTEL_DIR, WEBAPP_DIR
]
for directory in DIRECTORIES:
    Path(directory).mkdir(exist_ok=True)

# ============================================================================
# LOGGING SETUP
# ============================================================================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - PEN-BOX - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE, encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("PenBox")

# ============================================================================
# ENUMS
# ============================================================================
class ThreatLevel(Enum):
    """Threat severity levels"""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"
    UNKNOWN = "unknown"

class RiskCategory(Enum):
    """Risk categories for findings"""
    NETWORK = "network"
    APPLICATION = "application"
    SYSTEM = "system"
    DATA = "data"
    IDENTITY = "identity"
    CLOUD = "cloud"
    COMPLIANCE = "compliance"
    MALWARE = "malware"
    EXPLOIT = "exploit"
    CONFIGURATION = "configuration"

class ScanType(Enum):
    """Types of security scans"""
    QUICK = "quick"
    FULL = "full"
    STEALTH = "stealth"
    COMPREHENSIVE = "comprehensive"
    VULNERABILITY = "vulnerability"
    COMPLIANCE = "compliance"

class Protocol(Enum):
    """Network protocols"""
    TCP = "tcp"
    UDP = "udp"
    ICMP = "icmp"
    HTTP = "http"
    HTTPS = "https"
    SSH = "ssh"
    FTP = "ftp"
    SMTP = "smtp"
    DNS = "dns"
    SNMP = "snmp"
    SMB = "smb"
    RDP = "rdp"
    TELNET = "telnet"

# ============================================================================
# DATA CLASSES
# ============================================================================
@dataclass
class Vulnerability:
    """Vulnerability finding"""
    id: str
    name: str
    description: str
    severity: ThreatLevel
    category: RiskCategory
    cve_id: Optional[str] = None
    cvss_score: float = 0.0
    port: Optional[int] = None
    service: Optional[str] = None
    remediation: str = ""
    references: List[str] = field(default_factory=list)
    detected_at: str = field(default_factory=lambda: datetime.datetime.now().isoformat())
    
    def to_dict(self) -> Dict:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "severity": self.severity.value,
            "category": self.category.value,
            "cve_id": self.cve_id,
            "cvss_score": self.cvss_score,
            "port": self.port,
            "service": self.service,
            "remediation": self.remediation,
            "references": self.references,
            "detected_at": self.detected_at
        }

@dataclass
class ThreatIntel:
    """Threat intelligence data"""
    ip: str
    reputation_score: int = 50
    is_malicious: bool = False
    is_tor_exit: bool = False
    is_vpn: bool = False
    is_proxy: bool = False
    is_datacenter: bool = False
    blacklists: List[str] = field(default_factory=list)
    malware_families: List[str] = field(default_factory=list)
    last_seen: Optional[str] = None
    source: str = "penbox"
    
    def to_dict(self) -> Dict:
        return asdict(self)

@dataclass
class PortInfo:
    """Port information"""
    port: int
    protocol: str = "tcp"
    state: str = "unknown"
    service: str = "unknown"
    version: str = ""
    banner: str = ""
    risk_level: str = "low"
    vulnerabilities: List[Dict] = field(default_factory=list)
    
    def to_dict(self) -> Dict:
        return asdict(self)

@dataclass
class IPAnalysisResult:
    """Complete IP analysis result"""
    target_ip: str
    timestamp: str = field(default_factory=lambda: datetime.datetime.now().isoformat())
    scan_type: str = ScanType.QUICK.value
    
    # Network analysis
    ping_result: Dict[str, Any] = field(default_factory=dict)
    traceroute_result: Dict[str, Any] = field(default_factory=dict)
    dns_result: Dict[str, Any] = field(default_factory=dict)
    whois_result: Dict[str, Any] = field(default_factory=dict)
    
    # Port analysis
    port_scan_result: Dict[str, Any] = field(default_factory=dict)
    open_ports: List[Dict] = field(default_factory=list)
    services: List[Dict] = field(default_factory=list)
    
    # Geolocation
    geolocation_result: Dict[str, Any] = field(default_factory=dict)
    
    # Traffic analysis
    traffic_monitor_result: Dict[str, Any] = field(default_factory=dict)
    connection_analysis: Dict[str, Any] = field(default_factory=dict)
    
    # Security assessment
    security_status: Dict[str, Any] = field(default_factory=dict)
    vulnerabilities: List[Dict] = field(default_factory=list)
    threat_intel: Dict[str, Any] = field(default_factory=dict)
    risk_score: int = 0
    risk_level: str = "low"
    
    # Recommendations
    recommendations: List[str] = field(default_factory=list)
    
    # Metadata
    success: bool = True
    error: Optional[str] = None
    duration: float = 0.0
    graphics_files: Dict[str, str] = field(default_factory=dict)
    report_paths: Dict[str, str] = field(default_factory=dict)
    
    def to_dict(self) -> Dict:
        return asdict(self)

@dataclass
class ScanConfiguration:
    """Scan configuration"""
    scan_type: ScanType = ScanType.QUICK
    port_range: Tuple[int, int] = (1, 1024)
    timeout: int = 30
    threads: int = 100
    rate_limit: int = 1000
    stealth_mode: bool = False
    detect_services: bool = True
    detect_vulnerabilities: bool = True
    check_threat_intel: bool = True
    max_traceroute_hops: int = 30
    monitoring_duration: int = 60
    generate_graphics: bool = True
    report_formats: List[str] = field(default_factory=lambda: ["pdf", "html"])

@dataclass
class Config:
    """Main configuration"""
    # Platform integrations
    discord_enabled: bool = False
    discord_token: str = ""
    discord_channel_id: str = ""
    discord_admin_role: str = "Admin"
    
    telegram_enabled: bool = False
    telegram_token: str = ""
    telegram_chat_id: str = ""
    
    slack_enabled: bool = False
    slack_token: str = ""
    slack_channel: str = "#security-alerts"
    
    google_chat_enabled: bool = False
    google_chat_credentials: str = ""
    google_chat_space_id: str = ""
    
    webapp_enabled: bool = False
    webapp_port: int = 8080
    webapp_host: str = "0.0.0.0"
    
    # Analysis settings
    scan_timeout: int = 30
    max_threads: int = 100
    auto_block_threshold: int = 70
    monitoring_duration: int = 60
    report_format: str = "both"
    generate_graphics: bool = True
    threat_intel_enabled: bool = True
    
    # API Keys
    abuseipdb_api_key: str = ""
    virustotal_api_key: str = ""
    shodan_api_key: str = ""
    
    def to_dict(self) -> Dict:
        return asdict(self)

# ============================================================================
# DATABASE MANAGER
# ============================================================================
class DatabaseManager:
    """SQLite database manager for pen-Box-v1"""
    
    def __init__(self, db_path: str = DATABASE_FILE):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        self.init_tables()
        logger.info(f"Database initialized: {db_path}")
    
    def init_tables(self):
        """Initialize all database tables"""
        tables = [
            # IP Analysis table
            """
            CREATE TABLE IF NOT EXISTS ip_analysis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                target_ip TEXT NOT NULL,
                analysis_result TEXT NOT NULL,
                risk_score INTEGER DEFAULT 0,
                risk_level TEXT DEFAULT 'low',
                report_path TEXT,
                graphics_path TEXT,
                scan_type TEXT DEFAULT 'quick',
                duration REAL DEFAULT 0,
                source TEXT DEFAULT 'local'
            )
            """,
            
            # Blocked IPs table
            """
            CREATE TABLE IF NOT EXISTS blocked_ips (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                ip_address TEXT UNIQUE NOT NULL,
                reason TEXT NOT NULL,
                blocked_by TEXT NOT NULL,
                is_active BOOLEAN DEFAULT 1,
                analysis_result TEXT,
                expires_at DATETIME
            )
            """,
            
            # Vulnerabilities table
            """
            CREATE TABLE IF NOT EXISTS vulnerabilities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                target_ip TEXT NOT NULL,
                vulnerability_id TEXT,
                name TEXT NOT NULL,
                description TEXT,
                severity TEXT,
                category TEXT,
                cve_id TEXT,
                cvss_score REAL,
                port INTEGER,
                service TEXT,
                remediation TEXT,
                status TEXT DEFAULT 'open'
            )
            """,
            
            # Threat intelligence table
            """
            CREATE TABLE IF NOT EXISTS threat_intel (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                ip_address TEXT NOT NULL,
                reputation_score INTEGER DEFAULT 50,
                is_malicious BOOLEAN DEFAULT 0,
                is_tor_exit BOOLEAN DEFAULT 0,
                is_vpn BOOLEAN DEFAULT 0,
                is_proxy BOOLEAN DEFAULT 0,
                is_datacenter BOOLEAN DEFAULT 0,
                blacklists TEXT,
                malware_families TEXT,
                source TEXT DEFAULT 'penbox'
            )
            """,
            
            # Platform commands log
            """
            CREATE TABLE IF NOT EXISTS platform_commands (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                platform TEXT NOT NULL,
                user_id TEXT,
                user_name TEXT,
                target_ip TEXT,
                command TEXT,
                success BOOLEAN DEFAULT 1,
                response_time REAL
            )
            """,
            
            # Alerts table
            """
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                alert_type TEXT NOT NULL,
                severity TEXT NOT NULL,
                title TEXT NOT NULL,
                description TEXT,
                target_ip TEXT,
                acknowledged BOOLEAN DEFAULT 0,
                acknowledged_by TEXT,
                acknowledged_at DATETIME
            )
            """,
            
            # Scan schedules table
            """
            CREATE TABLE IF NOT EXISTS scan_schedules (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                target TEXT NOT NULL,
                scan_type TEXT DEFAULT 'quick',
                interval_minutes INTEGER DEFAULT 60,
                enabled BOOLEAN DEFAULT 1,
                last_run DATETIME,
                next_run DATETIME,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
            """,
            
            # User preferences table
            """
            CREATE TABLE IF NOT EXISTS user_preferences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                platform TEXT NOT NULL,
                preferences TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(user_id, platform)
            )
            """
        ]
        
        for table_sql in tables:
            try:
                self.cursor.execute(table_sql)
            except Exception as e:
                logger.error(f"Error creating table: {e}")
        
        self.conn.commit()
        logger.info("Database tables initialized")
    
    # ========================================================================
    # IP Analysis Methods
    # ========================================================================
    def save_analysis(
        self,
        target_ip: str,
        analysis_result: Dict,
        report_path: str = None,
        graphics_path: str = None,
        source: str = "local",
        scan_type: str = "quick",
        duration: float = 0.0
    ) -> bool:
        """Save IP analysis to database"""
        try:
            risk_score = analysis_result.get("risk_score", 0)
            risk_level = analysis_result.get("risk_level", "low")
            
            self.cursor.execute('''
                INSERT INTO ip_analysis 
                (target_ip, analysis_result, risk_score, risk_level, report_path, graphics_path, scan_type, duration, source)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                target_ip,
                json.dumps(analysis_result),
                risk_score,
                risk_level,
                report_path,
                graphics_path,
                scan_type,
                duration,
                source
            ))
            self.conn.commit()
            logger.info(f"Analysis saved for {target_ip}")
            return True
        except Exception as e:
            logger.error(f"Failed to save analysis: {e}")
            return False
    
    def get_recent_analyses(self, limit: int = 10) -> List[Dict]:
        """Get recent IP analyses"""
        try:
            self.cursor.execute('''
                SELECT * FROM ip_analysis ORDER BY timestamp DESC LIMIT ?
            ''', (limit,))
            return [dict(row) for row in self.cursor.fetchall()]
        except Exception as e:
            logger.error(f"Failed to get analyses: {e}")
            return []
    
    def get_analysis_by_ip(self, ip: str, limit: int = 10) -> List[Dict]:
        """Get analyses for specific IP"""
        try:
            self.cursor.execute('''
                SELECT * FROM ip_analysis WHERE target_ip = ? ORDER BY timestamp DESC LIMIT ?
            ''', (ip, limit))
            return [dict(row) for row in self.cursor.fetchall()]
        except Exception as e:
            logger.error(f"Failed to get analyses for IP {ip}: {e}")
            return []
    
    def get_analysis_statistics(self) -> Dict[str, Any]:
        """Get overall analysis statistics"""
        try:
            stats = {}
            
            # Total analyses
            self.cursor.execute("SELECT COUNT(*) FROM ip_analysis")
            stats["total_analyses"] = self.cursor.fetchone()[0]
            
            # Risk level distribution
            self.cursor.execute('''
                SELECT risk_level, COUNT(*) as count FROM ip_analysis GROUP BY risk_level
            ''')
            stats["risk_distribution"] = {row["risk_level"]: row["count"] for row in self.cursor.fetchall()}
            
            # Recent analyses count
            self.cursor.execute('''
                SELECT COUNT(*) FROM ip_analysis 
                WHERE timestamp > datetime('now', '-24 hours')
            ''')
            stats["analyses_today"] = self.cursor.fetchone()[0]
            
            # Top targets
            self.cursor.execute('''
                SELECT target_ip, COUNT(*) as count FROM ip_analysis 
                GROUP BY target_ip ORDER BY count DESC LIMIT 10
            ''')
            stats["top_targets"] = [dict(row) for row in self.cursor.fetchall()]
            
            return stats
        except Exception as e:
            logger.error(f"Failed to get statistics: {e}")
            return {}
    
    # ========================================================================
    # Blocked IPs Methods
    # ========================================================================
    def block_ip(
        self,
        ip: str,
        reason: str,
        blocked_by: str = "system",
        analysis: Dict = None,
        expires_at: str = None
    ) -> bool:
        """Block an IP address"""
        try:
            analysis_json = json.dumps(analysis) if analysis else None
            self.cursor.execute('''
                INSERT OR REPLACE INTO blocked_ips 
                (ip_address, reason, blocked_by, analysis_result, expires_at)
                VALUES (?, ?, ?, ?, ?)
            ''', (ip, reason, blocked_by, analysis_json, expires_at))
            self.conn.commit()
            logger.info(f"IP {ip} blocked by {blocked_by}: {reason}")
            
            # Create alert
            self.create_alert(
                alert_type="ip_blocked",
                severity="high",
                title=f"IP Blocked: {ip}",
                description=f"Reason: {reason}\nBlocked by: {blocked_by}",
                target_ip=ip
            )
            
            return True
        except Exception as e:
            logger.error(f"Failed to block IP {ip}: {e}")
            return False
    
    def unblock_ip(self, ip: str) -> bool:
        """Unblock an IP address"""
        try:
            self.cursor.execute('''
                UPDATE blocked_ips SET is_active = 0 WHERE ip_address = ? AND is_active = 1
            ''', (ip,))
            self.conn.commit()
            success = self.cursor.rowcount > 0
            if success:
                logger.info(f"IP {ip} unblocked")
            return success
        except Exception as e:
            logger.error(f"Failed to unblock IP {ip}: {e}")
            return False
    
    def get_blocked_ips(self, active_only: bool = True) -> List[Dict]:
        """Get blocked IPs"""
        try:
            if active_only:
                self.cursor.execute('''
                    SELECT * FROM blocked_ips WHERE is_active = 1 ORDER BY timestamp DESC
                ''')
            else:
                self.cursor.execute('''
                    SELECT * FROM blocked_ips ORDER BY timestamp DESC
                ''')
            return [dict(row) for row in self.cursor.fetchall()]
        except Exception as e:
            logger.error(f"Failed to get blocked IPs: {e}")
            return []
    
    def is_ip_blocked(self, ip: str) -> bool:
        """Check if IP is blocked"""
        try:
            self.cursor.execute('''
                SELECT 1 FROM blocked_ips WHERE ip_address = ? AND is_active = 1
            ''', (ip,))
            return self.cursor.fetchone() is not None
        except Exception as e:
            logger.error(f"Failed to check blocked IP {ip}: {e}")
            return False
    
    # ========================================================================
    # Vulnerability Methods
    # ========================================================================
    def save_vulnerability(self, target_ip: str, vuln: Dict) -> bool:
        """Save a vulnerability finding"""
        try:
            self.cursor.execute('''
                INSERT INTO vulnerabilities 
                (target_ip, vulnerability_id, name, description, severity, category, 
                 cve_id, cvss_score, port, service, remediation)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                target_ip,
                vuln.get("id", ""),
                vuln.get("name", ""),
                vuln.get("description", ""),
                vuln.get("severity", "unknown"),
                vuln.get("category", "unknown"),
                vuln.get("cve_id"),
                vuln.get("cvss_score", 0),
                vuln.get("port"),
                vuln.get("service"),
                vuln.get("remediation", "")
            ))
            self.conn.commit()
            return True
        except Exception as e:
            logger.error(f"Failed to save vulnerability: {e}")
            return False
    
    def get_vulnerabilities(self, target_ip: str = None, severity: str = None) -> List[Dict]:
        """Get vulnerabilities"""
        try:
            query = "SELECT * FROM vulnerabilities WHERE 1=1"
            params = []
            
            if target_ip:
                query += " AND target_ip = ?"
                params.append(target_ip)
            
            if severity:
                query += " AND severity = ?"
                params.append(severity)
            
            query += " ORDER BY cvss_score DESC"
            
            self.cursor.execute(query, params)
            return [dict(row) for row in self.cursor.fetchall()]
        except Exception as e:
            logger.error(f"Failed to get vulnerabilities: {e}")
            return []
    
    # ========================================================================
    # Threat Intelligence Methods
    # ========================================================================
    def save_threat_intel(self, intel: ThreatIntel) -> bool:
        """Save threat intelligence data"""
        try:
            self.cursor.execute('''
                INSERT INTO threat_intel 
                (ip_address, reputation_score, is_malicious, is_tor_exit, is_vpn, 
                 is_proxy, is_datacenter, blacklists, malware_families, source)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                intel.ip,
                intel.reputation_score,
                intel.is_malicious,
                intel.is_tor_exit,
                intel.is_vpn,
                intel.is_proxy,
                intel.is_datacenter,
                json.dumps(intel.blacklists),
                json.dumps(intel.malware_families),
                intel.source
            ))
            self.conn.commit()
            return True
        except Exception as e:
            logger.error(f"Failed to save threat intel: {e}")
            return False
    
    def get_threat_intel(self, ip: str) -> Optional[Dict]:
        """Get threat intelligence for IP"""
        try:
            self.cursor.execute('''
                SELECT * FROM threat_intel WHERE ip_address = ? ORDER BY timestamp DESC LIMIT 1
            ''', (ip,))
            row = self.cursor.fetchone()
            if row:
                data = dict(row)
                data["blacklists"] = json.loads(data.get("blacklists", "[]"))
                data["malware_families"] = json.loads(data.get("malware_families", "[]"))
                return data
            return None
        except Exception as e:
            logger.error(f"Failed to get threat intel for {ip}: {e}")
            return None
    
    # ========================================================================
    # Alert Methods
    # ========================================================================
    def create_alert(
        self,
        alert_type: str,
        severity: str,
        title: str,
        description: str,
        target_ip: str = None
    ) -> bool:
        """Create a security alert"""
        try:
            self.cursor.execute('''
                INSERT INTO alerts (alert_type, severity, title, description, target_ip)
                VALUES (?, ?, ?, ?, ?)
            ''', (alert_type, severity, title, description, target_ip))
            self.conn.commit()
            logger.info(f"Alert created: {title}")
            return True
        except Exception as e:
            logger.error(f"Failed to create alert: {e}")
            return False
    
    def get_alerts(self, unacknowledged_only: bool = False, limit: int = 50) -> List[Dict]:
        """Get alerts"""
        try:
            query = "SELECT * FROM alerts"
            if unacknowledged_only:
                query += " WHERE acknowledged = 0"
            query += " ORDER BY timestamp DESC LIMIT ?"
            
            self.cursor.execute(query, (limit,))
            return [dict(row) for row in self.cursor.fetchall()]
        except Exception as e:
            logger.error(f"Failed to get alerts: {e}")
            return []
    
    def acknowledge_alert(self, alert_id: int, user: str) -> bool:
        """Acknowledge an alert"""
        try:
            self.cursor.execute('''
                UPDATE alerts SET acknowledged = 1, acknowledged_by = ?, acknowledged_at = CURRENT_TIMESTAMP
                WHERE id = ?
            ''', (user, alert_id))
            self.conn.commit()
            return self.cursor.rowcount > 0
        except Exception as e:
            logger.error(f"Failed to acknowledge alert: {e}")
            return False
    
    # ========================================================================
    # Platform Commands Log
    # ========================================================================
    def log_platform_command(
        self,
        platform: str,
        user_id: str,
        user_name: str,
        target_ip: str,
        command: str,
        success: bool = True,
        response_time: float = 0.0
    ):
        """Log platform command usage"""
        try:
            self.cursor.execute('''
                INSERT INTO platform_commands 
                (platform, user_id, user_name, target_ip, command, success, response_time)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (platform, user_id, user_name, target_ip, command, success, response_time))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Failed to log platform command: {e}")
    
    # ========================================================================
    # Scan Schedules
    # ========================================================================
    def create_schedule(
        self,
        name: str,
        target: str,
        scan_type: str = "quick",
        interval_minutes: int = 60
    ) -> bool:
        """Create a scan schedule"""
        try:
            next_run = datetime.datetime.now() + datetime.timedelta(minutes=interval_minutes)
            self.cursor.execute('''
                INSERT INTO scan_schedules (name, target, scan_type, interval_minutes, next_run)
                VALUES (?, ?, ?, ?, ?)
            ''', (name, target, scan_type, interval_minutes, next_run.isoformat()))
            self.conn.commit()
            return True
        except Exception as e:
            logger.error(f"Failed to create schedule: {e}")
            return False
    
    def get_schedules(self, enabled_only: bool = True) -> List[Dict]:
        """Get scan schedules"""
        try:
            if enabled_only:
                self.cursor.execute('''
                    SELECT * FROM scan_schedules WHERE enabled = 1 ORDER BY next_run
                ''')
            else:
                self.cursor.execute('SELECT * FROM scan_schedules ORDER BY next_run')
            return [dict(row) for row in self.cursor.fetchall()]
        except Exception as e:
            logger.error(f"Failed to get schedules: {e}")
            return []
    
    def close(self):
        """Close database connection"""
        try:
            self.conn.close()
            logger.info("Database connection closed")
        except Exception as e:
            logger.error(f"Error closing database: {e}")

# ============================================================================
# THREAT INTELLIGENCE ENGINE
# ============================================================================
class ThreatIntelEngine:
    """Threat intelligence gathering and analysis"""
    
    def __init__(self, config: Config, db: DatabaseManager):
        self.config = config
        self.db = db
        self.cache = {}
        self.cache_ttl = 3600  # 1 hour
        
        # Known malicious IP ranges and patterns
        self.known_malicious = set()
        self.tor_exit_nodes = set()
        self.vpn_ranges = set()
        self.datacenter_ranges = {
            "cloud": ["AWS", "Azure", "Google Cloud", "DigitalOcean", "Linode", "Vultr"],
        }
        
        # Load threat intel data
        self.load_threat_data()
    
    def load_threat_data(self):
        """Load threat intelligence data from files"""
        try:
            # Load TOR exit nodes
            tor_file = os.path.join(THREAT_INTEL_DIR, "tor_exit_nodes.txt")
            if os.path.exists(tor_file):
                with open(tor_file, 'r') as f:
                    for line in f:
                        ip = line.strip()
                        if ip and not ip.startswith('#'):
                            self.tor_exit_nodes.add(ip)
            
            # Load known malicious IPs
            malicious_file = os.path.join(THREAT_INTEL_DIR, "malicious_ips.txt")
            if os.path.exists(malicious_file):
                with open(malicious_file, 'r') as f:
                    for line in f:
                        ip = line.strip()
                        if ip and not ip.startswith('#'):
                            self.known_malicious.add(ip)
            
            logger.info(f"Loaded threat intel: {len(self.tor_exit_nodes)} TOR nodes, "
                       f"{len(self.known_malicious)} malicious IPs")
        except Exception as e:
            logger.error(f"Error loading threat data: {e}")
    
    def analyze_ip(self, ip: str) -> ThreatIntel:
        """Analyze an IP address using threat intelligence"""
        # Check cache
        cache_key = f"intel_{ip}"
        if cache_key in self.cache:
            cached_time, cached_result = self.cache[cache_key]
            if time.time() - cached_time < self.cache_ttl:
                return cached_result
        
        intel = ThreatIntel(ip=ip)
        
        try:
            # Check local lists
            if ip in self.known_malicious:
                intel.is_malicious = True
                intel.reputation_score = max(0, intel.reputation_score - 40)
                intel.blacklists.append("penbox_local")
            
            if ip in self.tor_exit_nodes:
                intel.is_tor_exit = True
                intel.reputation_score = max(0, intel.reputation_score - 20)
            
            # Check if IP is in private range
            try:
                ip_obj = ipaddress.ip_address(ip)
                if ip_obj.is_private:
                    intel.is_datacenter = False
                    intel.reputation_score = 80
            except ValueError:
                pass
            
            # Check against AbuseIPDB if API key available
            if self.config.abuseipdb_api_key:
                abuse_result = self.check_abuseipdb(ip)
                if abuse_result:
                    intel.reputation_score = 100 - abuse_result.get("abuseConfidenceScore", 0)
                    if abuse_result.get("abuseConfidenceScore", 0) > 50:
                        intel.is_malicious = True
                        intel.blacklists.append("AbuseIPDB")
                    intel.last_seen = abuse_result.get("lastReportedAt")
            
            # Check against VirusTotal if API key available
            if self.config.virustotal_api_key:
                vt_result = self.check_virustotal(ip)
                if vt_result:
                    positives = vt_result.get("positives", 0)
                    total = vt_result.get("total", 0)
                    if positives > 0:
                        intel.is_malicious = True
                        intel.reputation_score = max(0, intel.reputation_score - (positives / max(total, 1) * 50))
                        intel.blacklists.append(f"VirusTotal ({positives}/{total})")
            
            # Save to database
            self.db.save_threat_intel(intel)
            
            # Cache result
            self.cache[cache_key] = (time.time(), intel)
            
        except Exception as e:
            logger.error(f"Threat intel analysis error for {ip}: {e}")
        
        return intel
    
    def check_abuseipdb(self, ip: str) -> Optional[Dict]:
        """Check IP against AbuseIPDB"""
        try:
            headers = {
                "Key": self.config.abuseipdb_api_key,
                "Accept": "application/json"
            }
            params = {
                "ipAddress": ip,
                "maxAgeInDays": 90
            }
            response = requests.get(
                "https://api.abuseipdb.com/api/v2/check",
                headers=headers,
                params=params,
                timeout=10
            )
            if response.status_code == 200:
                return response.json().get("data", {})
        except Exception as e:
            logger.error(f"AbuseIPDB error: {e}")
        return None
    
    def check_virustotal(self, ip: str) -> Optional[Dict]:
        """Check IP against VirusTotal"""
        try:
            headers = {
                "x-apikey": self.config.virustotal_api_key
            }
            response = requests.get(
                f"https://www.virustotal.com/api/v3/ip_addresses/{ip}",
                headers=headers,
                timeout=10
            )
            if response.status_code == 200:
                data = response.json().get("data", {}).get("attributes", {})
                stats = data.get("last_analysis_stats", {})
                positives = stats.get("malicious", 0) + stats.get("suspicious", 0)
                total = sum(stats.values()) if stats else 0
                return {"positives": positives, "total": total}
        except Exception as e:
            logger.error(f"VirusTotal error: {e}")
        return None
    
    def get_blacklist_status(self, ip: str) -> Dict[str, Any]:
        """Check IP against multiple blacklists"""
        result = {
            "blacklisted": False,
            "sources": [],
            "total_sources": 0
        }
        
        intel = self.analyze_ip(ip)
        result["sources"] = intel.blacklists
        result["blacklisted"] = len(intel.blacklists) > 0
        result["total_sources"] = len(intel.blacklists)
        
        return result

# ============================================================================
# GRAPHICS GENERATOR - BLUE THEME
# ============================================================================
class GraphicsGenerator:
    """Generate statistical graphics with blue color theme"""
    
    # Blue theme color palette
    BLUE_PALETTE = {
        "primary": "#1a5fb4",
        "secondary": "#3584e4",
        "tertiary": "#62a0ea",
        "light": "#99c1f1",
        "lighter": "#c6d9f5",
        "dark": "#0d3b66",
        "darker": "#082c4a",
        "accent": "#00b4d8",
        "accent_light": "#90e0ef",
        "accent_dark": "#0077b6",
        "success": "#2ecc71",
        "warning": "#f39c12",
        "danger": "#e74c3c",
        "critical": "#c0392b",
        "info": "#3498db",
        "white": "#ffffff",
        "black": "#000000",
        "gray": "#6c757d",
        "light_gray": "#e9ecef"
    }
    
    def __init__(self, output_dir: str = GRAPHICS_DIR):
        self.output_dir = output_dir
        Path(output_dir).mkdir(exist_ok=True)
        
        if VISUALIZATION_AVAILABLE:
            # Set blue theme style
            plt.style.use('seaborn-v0_8-darkgrid')
            sns.set_palette([
                self.BLUE_PALETTE["primary"],
                self.BLUE_PALETTE["secondary"],
                self.BLUE_PALETTE["tertiary"],
                self.BLUE_PALETTE["light"],
                self.BLUE_PALETTE["accent"],
                self.BLUE_PALETTE["accent_light"],
                self.BLUE_PALETTE["accent_dark"],
                self.BLUE_PALETTE["dark"]
            ])
    
    def generate_port_statistics(
        self,
        port_data: List[Dict],
        target_ip: str,
        timestamp: str
    ) -> Dict[str, str]:
        """Generate port statistics graphics with blue theme"""
        if not VISUALIZATION_AVAILABLE:
            logger.warning("Visualization library not available")
            return {}
        
        graphics_files = {}
        
        # Categorize ports
        open_ports = []
        common_services = []
        port_risks = []
        
        for port_info in port_data:
            port = port_info.get('port', 0)
            state = port_info.get('state', 'unknown')
            service = port_info.get('service', 'unknown')
            risk = port_info.get('risk_level', 'low')
            
            if state == 'open':
                open_ports.append(int(port))
                if service != 'unknown':
                    common_services.append(service)
                port_risks.append(risk)
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.patch.set_facecolor(self.BLUE_PALETTE["white"])
        fig.suptitle(
            f'Port Analysis Statistics - {target_ip}\n{timestamp}',
            fontsize=18,
            fontweight='bold',
            color=self.BLUE_PALETTE["dark"]
        )
        
        # Apply blue theme to all axes
        for ax in axes.flat:
            ax.set_facecolor(self.BLUE_PALETTE["lighter"])
            ax.tick_params(colors=self.BLUE_PALETTE["dark"])
            for spine in ax.spines.values():
                spine.set_color(self.BLUE_PALETTE["primary"])
        
        # 1. Open Ports Count
        ax1 = axes[0, 0]
        if open_ports:
            open_ports.sort()
            port_labels = [str(p) for p in open_ports[:15]]
            port_values = [1] * len(port_labels)
            
            colors = [self.BLUE_PALETTE["primary"] if i % 2 == 0 else self.BLUE_PALETTE["secondary"] 
                     for i in range(len(port_labels))]
            
            bars = ax1.bar(range(len(port_labels)), port_values, color=colors, edgecolor=self.BLUE_PALETTE["dark"])
            ax1.set_xticks(range(len(port_labels)))
            ax1.set_xticklabels(port_labels, rotation=45, ha='right', color=self.BLUE_PALETTE["dark"])
            ax1.set_title(f'Open Ports (First {len(port_labels)})', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
            ax1.set_ylabel('Count', color=self.BLUE_PALETTE["dark"])
            ax1.set_xlabel('Port Number', color=self.BLUE_PALETTE["dark"])
            ax1.grid(True, alpha=0.3, color=self.BLUE_PALETTE["primary"])
        else:
            ax1.text(0.5, 0.5, 'No Open Ports Detected', ha='center', va='center',
                    fontsize=12, color=self.BLUE_PALETTE["dark"], transform=ax1.transAxes)
            ax1.set_title('Open Ports', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
        
        # 2. Common Services
        ax2 = axes[0, 1]
        if common_services:
            service_counts = Counter(common_services)
            services = list(service_counts.keys())[:10]
            counts = list(service_counts.values())[:10]
            
            colors = [self.BLUE_PALETTE["accent"] if i % 2 == 0 else self.BLUE_PALETTE["accent_light"] 
                     for i in range(len(services))]
            
            bars = ax2.barh(range(len(services)), counts, color=colors, edgecolor=self.BLUE_PALETTE["dark"])
            ax2.set_yticks(range(len(services)))
            ax2.set_yticklabels(services, color=self.BLUE_PALETTE["dark"])
            ax2.set_title('Common Services Detected', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
            ax2.set_xlabel('Frequency', color=self.BLUE_PALETTE["dark"])
            ax2.grid(True, alpha=0.3, color=self.BLUE_PALETTE["primary"])
        else:
            ax2.text(0.5, 0.5, 'No Common Services Detected', ha='center', va='center',
                    fontsize=12, color=self.BLUE_PALETTE["dark"], transform=ax2.transAxes)
            ax2.set_title('Common Services', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
        
        # 3. Port Range Distribution
        ax3 = axes[1, 0]
        if open_ports:
            port_ranges = {
                'Well-known\n(0-1023)': len([p for p in open_ports if p <= 1023]),
                'Registered\n(1024-49151)': len([p for p in open_ports if 1024 <= p <= 49151]),
                'Dynamic\n(49152-65535)': len([p for p in open_ports if p >= 49152])
            }
            
            # Filter out zero values
            port_ranges = {k: v for k, v in port_ranges.items() if v > 0}
            
            if port_ranges:
                ranges = list(port_ranges.keys())
                values = list(port_ranges.values())
                colors = [self.BLUE_PALETTE["primary"], self.BLUE_PALETTE["secondary"], self.BLUE_PALETTE["accent"]][:len(ranges)]
                
                wedges, texts, autotexts = ax3.pie(
                    values,
                    labels=ranges,
                    autopct='%1.1f%%',
                    colors=colors,
                    startangle=90,
                    explode=[0.05] * len(ranges),
                    textprops={'color': self.BLUE_PALETTE["dark"], 'fontweight': 'bold'}
                )
                ax3.set_title('Port Range Distribution', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
            else:
                ax3.text(0.5, 0.5, 'No Port Data Available', ha='center', va='center',
                        fontsize=12, color=self.BLUE_PALETTE["dark"], transform=ax3.transAxes)
                ax3.set_title('Port Range Distribution', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
        else:
            ax3.text(0.5, 0.5, 'No Port Data Available', ha='center', va='center',
                    fontsize=12, color=self.BLUE_PALETTE["dark"], transform=ax3.transAxes)
            ax3.set_title('Port Range Distribution', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
        
        # 4. Summary
        ax4 = axes[1, 1]
        summary_text = f'Total Open Ports: {len(open_ports)}\n'
        summary_text += f'Unique Services: {len(set(common_services))}'
        
        ax4.text(0.5, 0.5, summary_text, ha='center', va='center',
                fontsize=16, fontweight='bold', color=self.BLUE_PALETTE["primary"], transform=ax4.transAxes)
        ax4.set_title('Summary', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
        ax4.axis('off')
        
        plt.tight_layout()
        
        # Save port statistics graphic
        safe_timestamp = timestamp.replace(':', '-').replace(' ', '_')
        port_graphic = os.path.join(self.output_dir, f'port_stats_{target_ip}_{safe_timestamp}.png')
        plt.savefig(port_graphic, dpi=300, bbox_inches='tight', facecolor=self.BLUE_PALETTE["white"])
        graphics_files['port_statistics'] = port_graphic
        plt.close()
        
        return graphics_files
    
    def generate_traffic_statistics(
        self,
        traffic_data: Dict,
        target_ip: str,
        timestamp: str
    ) -> Dict[str, str]:
        """Generate traffic monitoring statistics graphics with blue theme"""
        if not VISUALIZATION_AVAILABLE:
            return {}
        
        graphics_files = {}
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.patch.set_facecolor(self.BLUE_PALETTE["white"])
        fig.suptitle(
            f'Traffic Analysis Statistics - {target_ip}\n{timestamp}',
            fontsize=18,
            fontweight='bold',
            color=self.BLUE_PALETTE["dark"]
        )
        
        # Apply blue theme
        for ax in axes.flat:
            ax.set_facecolor(self.BLUE_PALETTE["lighter"])
            ax.tick_params(colors=self.BLUE_PALETTE["dark"])
            for spine in ax.spines.values():
                spine.set_color(self.BLUE_PALETTE["primary"])
        
        # 1. Traffic Threat Level
        ax1 = axes[0, 0]
        threat_level = traffic_data.get('threat_level', 'low')
        connection_count = traffic_data.get('connection_count', 0)
        
        levels = {'low': 30, 'medium': 60, 'high': 90, 'critical': 100}
        level_value = levels.get(threat_level, 30)
        
        color_map = {
            'low': self.BLUE_PALETTE["success"],
            'medium': self.BLUE_PALETTE["warning"],
            'high': self.BLUE_PALETTE["danger"],
            'critical': self.BLUE_PALETTE["critical"]
        }
        bar_color = color_map.get(threat_level, self.BLUE_PALETTE["primary"])
        
        ax1.bar(['Threat Level'], [level_value], color=bar_color, edgecolor=self.BLUE_PALETTE["dark"], width=0.5)
        ax1.set_ylim(0, 100)
        ax1.set_ylabel('Level %', color=self.BLUE_PALETTE["dark"])
        ax1.set_title(
            f'Traffic Threat Level: {threat_level.upper()}\n({connection_count} connections)',
            fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"]
        )
        ax1.grid(True, alpha=0.3, color=self.BLUE_PALETTE["primary"])
        
        # Add text annotation
        ax1.text(0.5, 0.9, f'{level_value}%', ha='center', va='top',
                fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"], transform=ax1.transAxes)
        
        # 2. Connection Protocols
        ax2 = axes[0, 1]
        connections = traffic_data.get('connections', [])
        
        if connections:
            protocols = [conn.get('protocol', 'unknown') for conn in connections]
            protocol_counts = Counter(protocols)
            
            protocols_list = list(protocol_counts.keys())
            counts = list(protocol_counts.values())
            
            colors = [self.BLUE_PALETTE["primary"], self.BLUE_PALETTE["secondary"],
                     self.BLUE_PALETTE["accent"], self.BLUE_PALETTE["tertiary"]][:len(protocols_list)]
            
            bars = ax2.bar(range(len(protocols_list)), counts, color=colors,
                          edgecolor=self.BLUE_PALETTE["dark"])
            ax2.set_xticks(range(len(protocols_list)))
            ax2.set_xticklabels(protocols_list, color=self.BLUE_PALETTE["dark"])
            ax2.set_title('Connection Protocols', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
            ax2.set_xlabel('Protocol', color=self.BLUE_PALETTE["dark"])
            ax2.set_ylabel('Count', color=self.BLUE_PALETTE["dark"])
            ax2.grid(True, alpha=0.3, color=self.BLUE_PALETTE["primary"])
        else:
            ax2.text(0.5, 0.5, 'No Traffic Data Available', ha='center', va='center',
                    fontsize=12, color=self.BLUE_PALETTE["dark"], transform=ax2.transAxes)
            ax2.set_title('Connection Protocols', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
        
        # 3. Traffic Timeline
        ax3 = axes[1, 0]
        timeline_points = 20
        time_points = list(range(timeline_points))
        
        if connection_count > 0:
            simulated_traffic = [random.randint(0, max(connection_count + 5, 10)) for _ in range(timeline_points)]
        else:
            simulated_traffic = [0] * timeline_points
        
        ax3.plot(time_points, simulated_traffic, marker='o', linestyle='-',
                color=self.BLUE_PALETTE["primary"], linewidth=2, markersize=6,
                markerfacecolor=self.BLUE_PALETTE["accent"])
        ax3.fill_between(time_points, simulated_traffic, alpha=0.3, color=self.BLUE_PALETTE["light"])
        ax3.set_title('Traffic Activity Timeline', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
        ax3.set_xlabel('Time Interval', color=self.BLUE_PALETTE["dark"])
        ax3.set_ylabel('Connection Count', color=self.BLUE_PALETTE["dark"])
        ax3.grid(True, alpha=0.3, color=self.BLUE_PALETTE["primary"])
        
        # 4. Summary
        ax4 = axes[1, 1]
        summary_text = f'Total Connections: {connection_count}\n'
        summary_text += f'Threat Level: {threat_level.upper()}\n'
        summary_text += f'Active Protocols: {len(set([c.get("protocol", "") for c in connections]))}'
        
        ax4.text(0.5, 0.5, summary_text, ha='center', va='center',
                fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["primary"], transform=ax4.transAxes)
        ax4.set_title('Summary', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
        ax4.axis('off')
        
        plt.tight_layout()
        
        safe_timestamp = timestamp.replace(':', '-').replace(' ', '_')
        traffic_graphic = os.path.join(self.output_dir, f'traffic_stats_{target_ip}_{safe_timestamp}.png')
        plt.savefig(traffic_graphic, dpi=300, bbox_inches='tight', facecolor=self.BLUE_PALETTE["white"])
        graphics_files['traffic_statistics'] = traffic_graphic
        plt.close()
        
        return graphics_files
    
    def generate_security_statistics(
        self,
        security_data: Dict,
        target_ip: str,
        timestamp: str
    ) -> Dict[str, str]:
        """Generate security assessment statistics graphics with blue theme"""
        if not VISUALIZATION_AVAILABLE:
            return {}
        
        graphics_files = {}
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.patch.set_facecolor(self.BLUE_PALETTE["white"])
        fig.suptitle(
            f'Security Assessment Statistics - {target_ip}\n{timestamp}',
            fontsize=18,
            fontweight='bold',
            color=self.BLUE_PALETTE["dark"]
        )
        
        # Apply blue theme
        for ax in axes.flat:
            ax.set_facecolor(self.BLUE_PALETTE["lighter"])
            ax.tick_params(colors=self.BLUE_PALETTE["dark"])
            for spine in ax.spines.values():
                spine.set_color(self.BLUE_PALETTE["primary"])
        
        # 1. Risk Score Gauge
        ax1 = axes[0, 0]
        risk_score = security_data.get('risk_score', 0)
        risk_level = security_data.get('risk_level', 'low')
        
        # Create gauge-like visualization
        colors_map = {
            'low': self.BLUE_PALETTE["success"],
            'medium': self.BLUE_PALETTE["warning"],
            'high': self.BLUE_PALETTE["danger"],
            'critical': self.BLUE_PALETTE["critical"]
        }
        bar_color = colors_map.get(risk_level, self.BLUE_PALETTE["primary"])
        
        ax1.bar(['Risk Score'], [risk_score], color=bar_color, edgecolor=self.BLUE_PALETTE["dark"], width=0.5)
        ax1.set_ylim(0, 100)
        ax1.set_ylabel('Score', color=self.BLUE_PALETTE["dark"])
        ax1.set_title(
            f'Risk Score: {risk_score}\nLevel: {risk_level.upper()}',
            fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"]
        )
        ax1.grid(True, alpha=0.3, color=self.BLUE_PALETTE["primary"])
        
        # Add threshold lines
        ax1.axhline(y=20, color=self.BLUE_PALETTE["secondary"], linestyle='--', alpha=0.7, label='Low/Med')
        ax1.axhline(y=40, color=self.BLUE_PALETTE["warning"], linestyle='--', alpha=0.7, label='Med/High')
        ax1.axhline(y=70, color=self.BLUE_PALETTE["danger"], linestyle='--', alpha=0.7, label='High/Crit')
        ax1.legend(loc='upper right', fontsize=8)
        
        # 2. Threats by Category
        ax2 = axes[0, 1]
        threats = security_data.get('threats_detected', [])
        
        if threats:
            categories = defaultdict(int)
            for threat in threats:
                threat_lower = threat.lower()
                if 'port' in threat_lower:
                    categories['Port'] += 1
                elif 'traffic' in threat_lower:
                    categories['Traffic'] += 1
                elif 'blocked' in threat_lower or 'malicious' in threat_lower:
                    categories['Security'] += 1
                elif 'vulnerability' in threat_lower or 'cve' in threat_lower:
                    categories['Vulnerability'] += 1
                else:
                    categories['Other'] += 1
            
            cat_names = list(categories.keys())
            cat_values = list(categories.values())
            colors = [self.BLUE_PALETTE["primary"], self.BLUE_PALETTE["secondary"],
                     self.BLUE_PALETTE["accent"], self.BLUE_PALETTE["warning"],
                     self.BLUE_PALETTE["gray"]][:len(cat_names)]
            
            bars = ax2.bar(range(len(cat_names)), cat_values, color=colors,
                          edgecolor=self.BLUE_PALETTE["dark"])
            ax2.set_xticks(range(len(cat_names)))
            ax2.set_xticklabels(cat_names, rotation=45, ha='right', color=self.BLUE_PALETTE["dark"])
            ax2.set_title('Threat Categories', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
            ax2.set_ylabel('Number of Threats', color=self.BLUE_PALETTE["dark"])
            ax2.grid(True, alpha=0.3, color=self.BLUE_PALETTE["primary"])
        else:
            ax2.text(0.5, 0.5, 'No Threats Detected', ha='center', va='center',
                    fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["success"], transform=ax2.transAxes)
            ax2.set_title('Threats Detected', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
        
        # 3. Security Metrics
        ax3 = axes[1, 0]
        metrics = {
            'Open Ports': len(security_data.get('open_ports', [])),
            'Sensitive\nPorts': len([p for p in security_data.get('open_ports', []) if p in [21, 22, 23, 3389, 5900]]),
            'Threats': len(threats),
            'Blocked': 1 if security_data.get('is_blocked', False) else 0
        }
        
        metric_names = list(metrics.keys())
        metric_values = list(metrics.values())
        colors = [self.BLUE_PALETTE["primary"], self.BLUE_PALETTE["secondary"],
                 self.BLUE_PALETTE["accent"], self.BLUE_PALETTE["dark"]][:len(metric_names)]
        
        bars = ax3.barh(range(len(metric_names)), metric_values, color=colors,
                       edgecolor=self.BLUE_PALETTE["dark"])
        ax3.set_yticks(range(len(metric_names)))
        ax3.set_yticklabels(metric_names, color=self.BLUE_PALETTE["dark"])
        ax3.set_title('Security Metrics', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
        ax3.set_xlabel('Count', color=self.BLUE_PALETTE["dark"])
        ax3.grid(True, alpha=0.3, color=self.BLUE_PALETTE["primary"])
        
        # 4. Security Score Summary
        ax4 = axes[1, 1]
        summary_text = f"Risk Score: {risk_score}\n"
        summary_text += f"Risk Level: {risk_level.upper()}\n"
        summary_text += f"Threats: {len(threats)}\n"
        summary_text += f"Open Ports: {len(security_data.get('open_ports', []))}\n"
        summary_text += f"Blocked: {'Yes' if security_data.get('is_blocked') else 'No'}"
        
        ax4.text(0.5, 0.5, summary_text, ha='center', va='center',
                fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["primary"], transform=ax4.transAxes)
        ax4.set_title('Security Summary', fontsize=14, fontweight='bold', color=self.BLUE_PALETTE["dark"])
        ax4.axis('off')
        
        plt.tight_layout()
        
        safe_timestamp = timestamp.replace(':', '-').replace(' ', '_')
        security_graphic = os.path.join(self.output_dir, f'security_stats_{target_ip}_{safe_timestamp}.png')
        plt.savefig(security_graphic, dpi=300, bbox_inches='tight', facecolor=self.BLUE_PALETTE["white"])
        graphics_files['security_statistics'] = security_graphic
        plt.close()
        
        return graphics_files
    
    def generate_comprehensive_statistics(
        self,
        analysis_result: IPAnalysisResult
    ) -> Dict[str, str]:
        """Generate comprehensive statistics graphics for all aspects"""
        graphics_files = {}
        
        target_ip = analysis_result.target_ip
        timestamp = analysis_result.timestamp.replace(':', '-').replace(' ', '_')
        
        # Generate port statistics
        port_graphics = self.generate_port_statistics(
            analysis_result.open_ports,
            target_ip,
            timestamp
        )
        graphics_files.update(port_graphics)
        
        # Generate traffic statistics
        traffic_graphics = self.generate_traffic_statistics(
            analysis_result.traffic_monitor_result,
            target_ip,
            timestamp
        )
        graphics_files.update(traffic_graphics)
        
        # Generate security statistics
        security_graphics = self.generate_security_statistics(
            analysis_result.security_status,
            target_ip,
            timestamp
        )
        graphics_files.update(security_graphics)
        
        return graphics_files

# ============================================================================
# REPORT GENERATOR - BLUE THEME
# ============================================================================
class ReportGenerator:
    """Generate comprehensive reports with blue color theme"""
    
    # Blue theme colors for PDF
    BLUE_COLORS = {
        "primary": "#1a5fb4",
        "secondary": "#3584e4",
        "tertiary": "#62a0ea",
        "light": "#99c1f1",
        "lighter": "#c6d9f5",
        "dark": "#0d3b66",
        "darker": "#082c4a",
        "accent": "#00b4d8",
        "accent_light": "#90e0ef",
        "accent_dark": "#0077b6",
        "white": "#ffffff",
        "black": "#000000",
        "success": "#2ecc71",
        "warning": "#f39c12",
        "danger": "#e74c3c",
        "critical": "#c0392b",
        "gray": "#6c757d",
        "light_gray": "#e9ecef"
    }
    
    def __init__(self, output_dir: str = REPORT_DIR):
        self.output_dir = output_dir
        Path(output_dir).mkdir(exist_ok=True)
        self.graphics_gen = GraphicsGenerator()
    
    def _get_risk_color(self, risk_level: str) -> str:
        """Get color for risk level"""
        color_map = {
            "low": self.BLUE_COLORS["success"],
            "medium": self.BLUE_COLORS["warning"],
            "high": self.BLUE_COLORS["danger"],
            "critical": self.BLUE_COLORS["critical"],
            "unknown": self.BLUE_COLORS["gray"]
        }
        return color_map.get(risk_level.lower(), self.BLUE_COLORS["primary"])
    
    def generate_pdf_report(
        self,
        analysis_result: IPAnalysisResult,
        graphics_files: Dict[str, str] = None
    ) -> str:
        """Generate PDF report with blue theme"""
        if not REPORTLAB_AVAILABLE:
            logger.error("ReportLab not available for PDF generation")
            return ""
        
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        report_filename = os.path.join(
            self.output_dir,
            f"penbox_report_{analysis_result.target_ip}_{timestamp}.pdf"
        )
        
        # Create PDF document with blue theme
        doc = SimpleDocTemplate(
            report_filename,
            pagesize=A4,
            rightMargin=54,
            leftMargin=54,
            topMargin=54,
            bottomMargin=54
        )
        
        # Styles with blue theme
        styles = getSampleStyleSheet()
        
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=28,
            textColor=colors.HexColor(self.BLUE_COLORS["dark"]),
            alignment=TA_CENTER,
            spaceAfter=10,
            fontName='Helvetica-Bold'
        )
        
        subtitle_style = ParagraphStyle(
            'CustomSubtitle',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor(self.BLUE_COLORS["primary"]),
            alignment=TA_CENTER,
            spaceAfter=30,
            fontName='Helvetica'
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor(self.BLUE_COLORS["dark"]),
            spaceAfter=12,
            spaceBefore=20,
            fontName='Helvetica-Bold',
            borderPadding=5,
            borderWidth=0,
            borderColor=colors.HexColor(self.BLUE_COLORS["primary"])
        )
        
        subheading_style = ParagraphStyle(
            'CustomSubheading',
            parent=styles['Heading3'],
            fontSize=12,
            textColor=colors.HexColor(self.BLUE_COLORS["primary"]),
            spaceAfter=8,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        )
        
        normal_style = ParagraphStyle(
            'CustomNormal',
            parent=styles['Normal'],
            fontSize=10,
            textColor=colors.HexColor(self.BLUE_COLORS["dark"]),
            leading=14,
            fontName='Helvetica'
        )
        
        # Build document content
        story = []
        
        # ================================================================
        # COVER PAGE
        # ================================================================
        story.append(Spacer(1, 60))
        
        # Title
        story.append(Paragraph("pen-Box-v1", title_style))
        story.append(Paragraph("CYBERSECURITY THREAT DETECTION REPORT", subtitle_style))
        
        story.append(Spacer(1, 20))
        
        # Target info box
        target_data = [
            ['Target IP:', analysis_result.target_ip],
            ['Analysis Time:', analysis_result.timestamp[:19]],
            ['Scan Type:', analysis_result.scan_type.upper()],
            ['Report Version:', APP_VERSION]
        ]
        
        target_table = Table(target_data, colWidths=[1.5*inch, 3.5*inch])
        target_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor(self.BLUE_COLORS["primary"])),
            ('TEXTCOLOR', (0, 0), (0, -1), colors.white),
            ('BACKGROUND', (1, 0), (1, -1), colors.HexColor(self.BLUE_COLORS["lighter"])),
            ('TEXTCOLOR', (1, 0), (1, -1), colors.HexColor(self.BLUE_COLORS["dark"])),
            ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
            ('ALIGN', (1, 0), (1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 11),
            ('PADDING', (0, 0), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor(self.BLUE_COLORS["primary"])),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ]))
        story.append(target_table)
        
        story.append(Spacer(1, 30))
        
        # Risk badge
        risk_level = analysis_result.risk_level.upper()
        risk_color = self._get_risk_color(analysis_result.risk_level)
        
        risk_data = [
            ['RISK LEVEL', f'<font color="{risk_color}"><b>{risk_level}</b></font>'],
            ['RISK SCORE', f'<b>{analysis_result.risk_score}/100</b>']
        ]
        
        risk_table = Table(risk_data, colWidths=[2*inch, 3*inch])
        risk_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor(self.BLUE_COLORS["dark"])),
            ('TEXTCOLOR', (0, 0), (0, -1), colors.white),
            ('BACKGROUND', (1, 0), (1, -1), colors.HexColor(self.BLUE_COLORS["lighter"])),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 14),
            ('PADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 2, colors.HexColor(self.BLUE_COLORS["primary"])),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ]))
        story.append(risk_table)
        
        story.append(Spacer(1, 40))
        
        # Executive Summary
        story.append(Paragraph("EXECUTIVE SUMMARY", heading_style))
        
        ping_ok = analysis_result.ping_result.get('success', False)
        geo = analysis_result.geolocation_result
        ports_count = len(analysis_result.open_ports)
        vulns_count = len(analysis_result.vulnerabilities)
        
        summary_text = f"""
        This report presents a comprehensive cybersecurity analysis of IP address 
        <b>{analysis_result.target_ip}</b>, conducted by pen-Box-v1 on 
        {analysis_result.timestamp[:19]}. The target was evaluated across multiple 
        security dimensions including network reachability, port configuration, 
        service identification, vulnerability assessment, and threat intelligence.
        
        The overall security posture indicates a <font color="{risk_color}"><b>{risk_level}</b></font> 
        risk level with a risk score of <b>{analysis_result.risk_score}/100</b>.
        """
        story.append(Paragraph(summary_text, normal_style))
        
        story.append(Spacer(1, 15))
        
        # Key findings box
        story.append(Paragraph("KEY FINDINGS", subheading_style))
        
        findings = [
            f"• Ping Status: {'Online' if ping_ok else 'Offline / Blocked'}",
            f"• Open Ports: {ports_count}",
            f"• Vulnerabilities Found: {vulns_count}",
            f"• Location: {geo.get('country', 'Unknown')}, {geo.get('city', 'Unknown')}",
            f"• ISP: {geo.get('isp', 'Unknown')}",
        ]
        
        for finding in findings:
            story.append(Paragraph(finding, normal_style))
        
        story.append(PageBreak())
        
        # ================================================================
        # STATISTICAL VISUALIZATIONS
        # ================================================================
        if graphics_files:
            story.append(Paragraph("STATISTICAL VISUALIZATIONS", heading_style))
            story.append(Spacer(1, 10))
            
            for graphic_type, graphic_path in graphics_files.items():
                if os.path.exists(graphic_path):
                    title = graphic_type.replace('_', ' ').title()
                    story.append(Paragraph(title, subheading_style))
                    story.append(Spacer(1, 8))
                    
                    try:
                        from PIL import Image as PILImage
                        img = PILImage.open(graphic_path)
                        img_width, img_height = img.size
                        aspect = img_height / img_width
                        
                        max_width = 6.5 * inch
                        width = min(max_width, 6.5 * inch)
                        height = width * aspect
                        
                        if height > 7 * inch:
                            height = 7 * inch
                            width = height / aspect
                        
                        story.append(Image(graphic_path, width=width, height=height))
                        story.append(Spacer(1, 15))
                    except Exception as e:
                        logger.error(f"Error adding graphic {graphic_path}: {e}")
        
        story.append(PageBreak())
        
        # ================================================================
        # DETAILED ANALYSIS
        # ================================================================
        story.append(Paragraph("DETAILED ANALYSIS", heading_style))
        
        # 1. Network Analysis
        story.append(Paragraph("1. Network Analysis", subheading_style))
        
        ping = analysis_result.ping_result
        network_data = [
            ['Metric', 'Value'],
            ['Ping Status', 'Online' if ping.get('success') else 'Offline'],
            ['Average RTT', f"{ping.get('avg_rtt', 'N/A')}ms"],
            ['Packet Loss', f"{ping.get('packet_loss', 0)}%"],
            ['Min RTT', f"{ping.get('min_rtt', 'N/A')}ms"],
            ['Max RTT', f"{ping.get('max_rtt', 'N/A')}ms"]
        ]
        
        network_table = Table(network_data, colWidths=[2.5*inch, 3.5*inch])
        network_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor(self.BLUE_COLORS["primary"])),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor(self.BLUE_COLORS["lighter"])),
            ('TEXTCOLOR', (0, 1), (-1, -1), colors.HexColor(self.BLUE_COLORS["dark"])),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('PADDING', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor(self.BLUE_COLORS["primary"])),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ]))
        story.append(network_table)
        story.append(Spacer(1, 12))
        
        # 2. Port Scan Results
        story.append(Paragraph("2. Port Scan Results", subheading_style))
        
        if analysis_result.open_ports:
            port_data = [['Port', 'Protocol', 'Service', 'Version', 'Risk']]
            for port_info in analysis_result.open_ports[:25]:
                risk = port_info.get('risk_level', 'low')
                risk_color = self._get_risk_color(risk)
                port_data.append([
                    str(port_info.get('port', 'N/A')),
                    port_info.get('protocol', 'tcp').upper(),
                    port_info.get('service', 'unknown'),
                    port_info.get('version', 'N/A')[:20],
                    f'<font color="{risk_color}"><b>{risk.upper()}</b></font>'
                ])
            
            port_table = Table(port_data, colWidths=[0.8*inch, 0.9*inch, 1.5*inch, 1.8*inch, 1.0*inch])
            port_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor(self.BLUE_COLORS["primary"])),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor(self.BLUE_COLORS["lighter"])),
                ('TEXTCOLOR', (0, 1), (-1, -1), colors.HexColor(self.BLUE_COLORS["dark"])),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('PADDING', (0, 0), (-1, -1), 6),
                ('GRID', (0, 0), (-1, -1), 1, colors.HexColor(self.BLUE_COLORS["primary"])),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ]))
            story.append(port_table)
        else:
            story.append(Paragraph("No open ports detected.", normal_style))
        
        story.append(Spacer(1, 12))
        
        # 3. Geolocation
        story.append(Paragraph("3. Geolocation Information", subheading_style))
        
        geo_data = [
            ['Country', geo.get('country', 'Unknown')],
            ['Region', geo.get('region', 'Unknown')],
            ['City', geo.get('city', 'Unknown')],
            ['ISP', geo.get('isp', 'Unknown')],
            ['Organization', geo.get('org', 'Unknown')],
            ['Latitude', str(geo.get('lat', 'Unknown'))],
            ['Longitude', str(geo.get('lon', 'Unknown'))]
        ]
        
        geo_table = Table(geo_data, colWidths=[2.5*inch, 3.5*inch])
        geo_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor(self.BLUE_COLORS["light"])),
            ('BACKGROUND', (1, 0), (1, -1), colors.HexColor(self.BLUE_COLORS["lighter"])),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor(self.BLUE_COLORS["dark"])),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('PADDING', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor(self.BLUE_COLORS["primary"])),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ]))
        story.append(geo_table)
        story.append(Spacer(1, 12))
        
        # 4. Vulnerability Assessment
        if analysis_result.vulnerabilities:
            story.append(Paragraph("4. Vulnerability Assessment", subheading_style))
            
            vuln_data = [['ID', 'Name', 'Severity', 'CVSS', 'Port', 'Service']]
            for vuln in analysis_result.vulnerabilities[:20]:
                sev = vuln.get('severity', 'unknown')
                sev_color = self._get_risk_color(sev)
                vuln_data.append([
                    vuln.get('id', 'N/A')[:15],
                    vuln.get('name', 'N/A')[:30],
                    f'<font color="{sev_color}"><b>{sev.upper()}</b></font>',
                    f"{vuln.get('cvss_score', 0):.1f}",
                    str(vuln.get('port', 'N/A')),
                    vuln.get('service', 'N/A')[:15]
                ])
            
            vuln_table = Table(vuln_data, colWidths=[1.0*inch, 1.8*inch, 0.8*inch, 0.6*inch, 0.6*inch, 1.0*inch])
            vuln_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor(self.BLUE_COLORS["primary"])),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor(self.BLUE_COLORS["lighter"])),
                ('TEXTCOLOR', (0, 1), (-1, -1), colors.HexColor(self.BLUE_COLORS["dark"])),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 8),
                ('PADDING', (0, 0), (-1, -1), 5),
                ('GRID', (0, 0), (-1, -1), 1, colors.HexColor(self.BLUE_COLORS["primary"])),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ]))
            story.append(vuln_table)
            story.append(Spacer(1, 12))
        
        # 5. Threat Intelligence
        story.append(Paragraph("5. Threat Intelligence", subheading_style))
        
        intel = analysis_result.threat_intel
        if intel:
            intel_data = [
                ['Property', 'Value'],
                ['Reputation Score', f"{intel.get('reputation_score', 50)}/100"],
                ['Malicious', 'Yes' if intel.get('is_malicious') else 'No'],
                ['TOR Exit Node', 'Yes' if intel.get('is_tor_exit') else 'No'],
                ['VPN', 'Yes' if intel.get('is_vpn') else 'No'],
                ['Proxy', 'Yes' if intel.get('is_proxy') else 'No'],
                ['Datacenter', 'Yes' if intel.get('is_datacenter') else 'No'],
                ['Blacklists', ', '.join(intel.get('blacklists', [])) or 'None']
            ]
            
            intel_table = Table(intel_data, colWidths=[2.5*inch, 3.5*inch])
            intel_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor(self.BLUE_COLORS["primary"])),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                ('BACKGROUND', (0, 1), (0, -1), colors.HexColor(self.BLUE_COLORS["light"])),
                ('BACKGROUND', (1, 1), (1, -1), colors.HexColor(self.BLUE_COLORS["lighter"])),
                ('TEXTCOLOR', (0, 1), (-1, -1), colors.HexColor(self.BLUE_COLORS["dark"])),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('PADDING', (0, 0), (-1, -1), 8),
                ('GRID', (0, 0), (-1, -1), 1, colors.HexColor(self.BLUE_COLORS["primary"])),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ]))
            story.append(intel_table)
        else:
            story.append(Paragraph("No threat intelligence data available.", normal_style))
        
        story.append(Spacer(1, 12))
        
        # 6. Security Recommendations
        story.append(Paragraph("6. Security Recommendations", subheading_style))
        
        if analysis_result.recommendations:
            for i, rec in enumerate(analysis_result.recommendations, 1):
                rec_style = ParagraphStyle(
                    f'Rec{i}',
                    parent=normal_style,
                    leftIndent=15,
                    bulletIndent=5,
                    spaceBefore=4
                )
                story.append(Paragraph(f"{i}. {rec}", rec_style))
        else:
            story.append(Paragraph("No specific recommendations at this time.", normal_style))
        
        # Footer
        story.append(Spacer(1, 30))
        story.append(Paragraph(
            f"Report generated by {APP_NAME} v{APP_VERSION} | {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            ParagraphStyle('Footer', parent=normal_style, fontSize=8, textColor=colors.HexColor(self.BLUE_COLORS["gray"]), alignment=TA_CENTER)
        ))
        story.append(Paragraph(
            "This report is confidential and intended for authorized security personnel only.",
            ParagraphStyle('Footer2', parent=normal_style, fontSize=8, textColor=colors.HexColor(self.BLUE_COLORS["gray"]), alignment=TA_CENTER)
        ))
        
        # Build PDF
        try:
            doc.build(story)
            logger.info(f"PDF report generated: {report_filename}")
            return report_filename
        except Exception as e:
            logger.error(f"Failed to generate PDF: {e}")
            return ""
    
    def generate_html_report(
        self,
        analysis_result: IPAnalysisResult,
        graphics_files: Dict[str, str] = None
    ) -> str:
        """Generate HTML report with blue theme"""
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        report_filename = os.path.join(
            self.output_dir,
            f"penbox_report_{analysis_result.target_ip}_{timestamp}.html"
        )
        
        risk_color = self._get_risk_color(analysis_result.risk_level)
        
        html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>pen-Box-v1 Report - {analysis_result.target_ip}</title>
    <style>
        :root {{
            --primary: {self.BLUE_COLORS["primary"]};
            --secondary: {self.BLUE_COLORS["secondary"]};
            --tertiary: {self.BLUE_COLORS["tertiary"]};
            --light: {self.BLUE_COLORS["light"]};
            --lighter: {self.BLUE_COLORS["lighter"]};
            --dark: {self.BLUE_COLORS["dark"]};
            --darker: {self.BLUE_COLORS["darker"]};
            --accent: {self.BLUE_COLORS["accent"]};
            --accent-light: {self.BLUE_COLORS["accent_light"]};
            --accent-dark: {self.BLUE_COLORS["accent_dark"]};
            --success: {self.BLUE_COLORS["success"]};
            --warning: {self.BLUE_COLORS["warning"]};
            --danger: {self.BLUE_COLORS["danger"]};
            --critical: {self.BLUE_COLORS["critical"]};
            --gray: {self.BLUE_COLORS["gray"]};
            --light-gray: {self.BLUE_COLORS["light_gray"]};
            --white: {self.BLUE_COLORS["white"]};
        }}
        
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', 'Roboto', 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.6;
            color: var(--dark);
            background: linear-gradient(135deg, var(--lighter) 0%, var(--light) 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}
        
        .header {{
            background: linear-gradient(135deg, var(--dark) 0%, var(--primary) 100%);
            color: var(--white);
            padding: 40px;
            border-radius: 16px;
            margin-bottom: 30px;
            text-align: center;
            box-shadow: 0 10px 30px rgba(26, 95, 180, 0.3);
        }}
        
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
            letter-spacing: 2px;
        }}
        
        .header .subtitle {{
            font-size: 1.2em;
            opacity: 0.9;
        }}
        
        .header .meta {{
            margin-top: 20px;
            display: flex;
            justify-content: center;
            gap: 30px;
            flex-wrap: wrap;
        }}
        
        .header .meta span {{
            background: rgba(255,255,255,0.2);
            padding: 8px 16px;
            border-radius: 20px;
            font-size: 0.9em;
        }}
        
        .card {{
            background: var(--white);
            border-radius: 16px;
            padding: 30px;
            margin-bottom: 25px;
            box-shadow: 0 4px 20px rgba(13, 59, 102, 0.15);
            border: 1px solid rgba(26, 95, 180, 0.1);
        }}
        
        .card h2 {{
            color: var(--primary);
            border-bottom: 3px solid var(--primary);
            padding-bottom: 12px;
            margin-bottom: 20px;
            font-size: 1.5em;
        }}
        
        .card h3 {{
            color: var(--dark);
            margin-top: 20px;
            margin-bottom: 10px;
            font-size: 1.2em;
        }}
        
        .risk-badge {{
            display: inline-block;
            padding: 12px 24px;
            border-radius: 25px;
            font-weight: bold;
            font-size: 1.2em;
            color: white;
            background-color: {risk_color};
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }}
        
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }}
        
        .stat-box {{
            background: linear-gradient(135deg, var(--lighter) 0%, var(--light) 100%);
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            border-left: 4px solid var(--primary);
        }}
        
        .stat-box .number {{
            font-size: 2em;
            font-weight: bold;
            color: var(--primary);
        }}
        
        .stat-box .label {{
            font-size: 0.9em;
            color: var(--gray);
            margin-top: 5px;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
            border-radius: 8px;
            overflow: hidden;
        }}
        
        th {{
            background: var(--primary);
            color: var(--white);
            padding: 12px;
            text-align: left;
            font-weight: bold;
        }}
        
        td {{
            padding: 10px 12px;
            border-bottom: 1px solid var(--light);
            color: var(--dark);
        }}
        
        tr:nth-child(even) {{
            background: var(--lighter);
        }}
        
        tr:hover {{
            background: var(--light);
        }}
        
        .graphics-container {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(450px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }}
        
        .graphic-item {{
            background: var(--white);
            padding: 15px;
            border-radius: 12px;
            box-shadow: 0 2px 10px rgba(13, 59, 102, 0.1);
            border: 1px solid var(--light);
        }}
        
        .graphic-item h4 {{
            color: var(--primary);
            margin-bottom: 10px;
        }}
        
        .graphic-item img {{
            max-width: 100%;
            height: auto;
            border-radius: 8px;
        }}
        
        .recommendation {{
            background: linear-gradient(135deg, var(--lighter) 0%, var(--white) 100%);
            padding: 15px 20px;
            border-radius: 10px;
            margin: 10px 0;
            border-left: 4px solid var(--accent);
            font-size: 0.95em;
        }}
        
        .vulnerability {{
            padding: 15px;
            margin: 10px 0;
            border-radius: 8px;
            border-left: 4px solid;
        }}
        
        .vulnerability.critical {{ border-left-color: var(--critical); background: #fde8e8; }}
        .vulnerability.high {{ border-left-color: var(--danger); background: #fef0e8; }}
        .vulnerability.medium {{ border-left-color: var(--warning); background: #fef8e8; }}
        .vulnerability.low {{ border-left-color: var(--success); background: #e8f8ee; }}
        
        .footer {{
            text-align: center;
            margin-top: 40px;
            padding: 20px;
            color: var(--gray);
            font-size: 0.85em;
        }}
        
        .info-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 15px;
        }}
        
        .info-item {{
            background: var(--lighter);
            padding: 12px 16px;
            border-radius: 8px;
            border-left: 3px solid var(--primary);
        }}
        
        .info-item .label {{
            font-size: 0.8em;
            color: var(--gray);
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        .info-item .value {{
            font-size: 1.1em;
            font-weight: bold;
            color: var(--dark);
            margin-top: 4px;
        }}
        
        @media (max-width: 768px) {{
            .header h1 {{ font-size: 1.8em; }}
            .graphics-container {{ grid-template-columns: 1fr; }}
            .stats-grid {{ grid-template-columns: repeat(2, 1fr); }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>pen-Box-v1</h1>
            <div class="subtitle">Cybersecurity Threat Detection Report</div>
            <div class="meta">
                <span>Target: {analysis_result.target_ip}</span>
                <span>Time: {analysis_result.timestamp[:19]}</span>
                <span>Scan Type: {analysis_result.scan_type.upper()}</span>
            </div>
        </div>
        
        <div class="card">
            <h2>Risk Assessment</h2>
            <div style="text-align: center; margin: 20px 0;">
                <span class="risk-badge">Risk Level: {analysis_result.risk_level.upper()}</span>
                <div style="font-size: 3em; font-weight: bold; color: var(--primary); margin-top: 15px;">
                    {analysis_result.risk_score}<span style="font-size: 0.5em; color: var(--gray);">/100</span>
                </div>
            </div>
            
            <div class="stats-grid">
                <div class="stat-box">
                    <div class="number">{len(analysis_result.open_ports)}</div>
                    <div class="label">Open Ports</div>
                </div>
                <div class="stat-box">
                    <div class="number">{len(analysis_result.vulnerabilities)}</div>
                    <div class="label">Vulnerabilities</div>
                </div>
                <div class="stat-box">
                    <div class="number">{'Online' if analysis_result.ping_result.get('success') else 'Offline'}</div>
                    <div class="label">Ping Status</div>
                </div>
                <div class="stat-box">
                    <div class="number">{analysis_result.traffic_monitor_result.get('connection_count', 0)}</div>
                    <div class="label">Traffic Connections</div>
                </div>
            </div>
        </div>
        
        <div class="card">
            <h2>Executive Summary</h2>
            <p style="font-size: 1.1em; line-height: 1.8;">
                This report presents a comprehensive cybersecurity analysis of IP address 
                <strong>{analysis_result.target_ip}</strong>, conducted by pen-Box-v1 on 
                {analysis_result.timestamp[:19]}. The target was evaluated across multiple 
                security dimensions including network reachability, port configuration, 
                service identification, vulnerability assessment, and threat intelligence.
            </p>
            <p style="margin-top: 15px; font-size: 1.1em; line-height: 1.8;">
                The overall security posture indicates a 
                <strong style="color: {risk_color};">{analysis_result.risk_level.upper()}</strong> 
                risk level with a risk score of <strong>{analysis_result.risk_score}/100</strong>.
            </p>
            
            <div class="info-grid" style="margin-top: 25px;">
                <div class="info-item">
                    <div class="label">Location</div>
                    <div class="value">{analysis_result.geolocation_result.get('country', 'Unknown')}</div>
                </div>
                <div class="info-item">
                    <div class="label">City</div>
                    <div class="value">{analysis_result.geolocation_result.get('city', 'Unknown')}</div>
                </div>
                <div class="info-item">
                    <div class="label">ISP</div>
                    <div class="value">{analysis_result.geolocation_result.get('isp', 'Unknown')}</div>
                </div>
                <div class="info-item">
                    <div class="label">Scan Type</div>
                    <div class="value">{analysis_result.scan_type.upper()}</div>
                </div>
            </div>
        </div>
"""
        
        # Add graphics section
        if graphics_files:
            html_content += """
            <div class="card">
                <h2>Statistical Visualizations</h2>
                <div class="graphics-container">
            """
            
            for graphic_type, graphic_path in graphics_files.items():
                if os.path.exists(graphic_path):
                    rel_path = os.path.relpath(graphic_path, self.output_dir)
                    title = graphic_type.replace('_', ' ').title()
                    html_content += f"""
                    <div class="graphic-item">
                        <h4>{title}</h4>
                        <img src="{rel_path}" alt="{title}">
                    </div>
                    """
            
            html_content += """
                </div>
            </div>
            """
        
        # Detailed analysis sections
        html_content += f"""
        <div class="card">
            <h2>Network Analysis</h2>
            <table>
                <tr><th>Metric</th><th>Value</th></tr>
                <tr><td>Ping Status</td><td>{'Online' if analysis_result.ping_result.get('success') else 'Offline'}</td></tr>
                <tr><td>Average RTT</td><td>{analysis_result.ping_result.get('avg_rtt', 'N/A')}ms</td></tr>
                <tr><td>Packet Loss</td><td>{analysis_result.ping_result.get('packet_loss', 0)}%</td></tr>
                <tr><td>Min RTT</td><td>{analysis_result.ping_result.get('min_rtt', 'N/A')}ms</td></tr>
                <tr><td>Max RTT</td><td>{analysis_result.ping_result.get('max_rtt', 'N/A')}ms</td></tr>
            </table>
        </div>
        
        <div class="card">
            <h2>Port Scan Results</h2>
        """
        
        if analysis_result.open_ports:
            html_content += """
            <table>
                <tr><th>Port</th><th>Protocol</th><th>Service</th><th>Version</th><th>Risk</th></tr>
            """
            for port_info in analysis_result.open_ports[:30]:
                risk = port_info.get('risk_level', 'low')
                risk_color = self._get_risk_color(risk)
                html_content += f"""
                <tr>
                    <td>{port_info.get('port', 'N/A')}</td>
                    <td>{port_info.get('protocol', 'tcp').upper()}</td>
                    <td>{port_info.get('service', 'unknown')}</td>
                    <td>{port_info.get('version', 'N/A')[:20]}</td>
                    <td style="color: {risk_color}; font-weight: bold;">{risk.upper()}</td>
                </tr>
                """
            html_content += "</table>"
        else:
            html_content += "<p>No open ports detected.</p>"
        
        html_content += "</div>"
        
        # Vulnerability section
        if analysis_result.vulnerabilities:
            html_content += """
            <div class="card">
                <h2>Vulnerability Assessment</h2>
            """
            for vuln in analysis_result.vulnerabilities[:20]:
                sev = vuln.get('severity', 'unknown')
                html_content += f"""
                <div class="vulnerability {sev}">
                    <strong>{vuln.get('name', 'Unknown Vulnerability')}</strong>
                    <span style="float: right; color: {self._get_risk_color(sev)};">{sev.upper()}</span>
                    <p style="margin-top: 5px; font-size: 0.9em; color: var(--gray);">
                        CVE: {vuln.get('cve_id', 'N/A')} | CVSS: {vuln.get('cvss_score', 0)} | 
                        Port: {vuln.get('port', 'N/A')} | Service: {vuln.get('service', 'N/A')}
                    </p>
                    <p style="margin-top: 5px; font-size: 0.9em;">{vuln.get('description', '')[:200]}</p>
                </div>
                """
            html_content += "</div>"
        
        # Threat intel section
        intel = analysis_result.threat_intel
        if intel:
            html_content += f"""
            <div class="card">
                <h2>Threat Intelligence</h2>
                <table>
                    <tr><th>Property</th><th>Value</th></tr>
                    <tr><td>Reputation Score</td><td>{intel.get('reputation_score', 50)}/100</td></tr>
                    <tr><td>Malicious</td><td>{'Yes' if intel.get('is_malicious') else 'No'}</td></tr>
                    <tr><td>TOR Exit Node</td><td>{'Yes' if intel.get('is_tor_exit') else 'No'}</td></tr>
                    <tr><td>VPN</td><td>{'Yes' if intel.get('is_vpn') else 'No'}</td></tr>
                    <tr><td>Proxy</td><td>{'Yes' if intel.get('is_proxy') else 'No'}</td></tr>
                    <tr><td>Datacenter</td><td>{'Yes' if intel.get('is_datacenter') else 'No'}</td></tr>
                </table>
            </div>
            """
        
        # Recommendations section
        html_content += """
        <div class="card">
            <h2>Security Recommendations</h2>
        """
        
        if analysis_result.recommendations:
            for rec in analysis_result.recommendations:
                html_content += f'<div class="recommendation">• {rec}</div>'
        else:
            html_content += '<p>No specific recommendations at this time.</p>'
        
        html_content += f"""
        </div>
        
        <div class="footer">
            <p>Report generated by {APP_NAME} v{APP_VERSION} | {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p>This report is confidential and intended for authorized security personnel only.</p>
        </div>
    </div>
</body>
</html>
"""
        
        with open(report_filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        logger.info(f"HTML report generated: {report_filename}")
        return report_filename
    
    def generate_report(
        self,
        analysis_result: IPAnalysisResult,
        format: str = "both"
    ) -> Dict[str, str]:
        """Generate report in specified format"""
        reports = {}
        
        # Generate graphics
        graphics_files = {}
        if VISUALIZATION_AVAILABLE:
            graphics_files = self.graphics_gen.generate_comprehensive_statistics(analysis_result)
            analysis_result.graphics_files = graphics_files
        
        # Generate PDF report
        if format in ["pdf", "both"] and REPORTLAB_AVAILABLE:
            pdf_report = self.generate_pdf_report(analysis_result, graphics_files)
            if pdf_report:
                reports['pdf'] = pdf_report
        
        # Generate HTML report
        if format in ["html", "both"]:
            html_report = self.generate_html_report(analysis_result, graphics_files)
            if html_report:
                reports['html'] = html_report
        
        return reports

# ============================================================================
# IP ANALYSIS ENGINE
# ============================================================================
class IPAnalysisEngine:
    """Complete IP analysis engine with threat detection"""
    
    # Common ports with service identification
    COMMON_PORTS = {
        20: "FTP-Data", 21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
        53: "DNS", 67: "DHCP", 68: "DHCP", 69: "TFTP", 80: "HTTP",
        110: "POP3", 111: "RPCbind", 119: "NNTP", 123: "NTP", 135: "MSRPC",
        137: "NetBIOS-NS", 138: "NetBIOS-DGM", 139: "NetBIOS-SSN", 143: "IMAP",
        161: "SNMP", 162: "SNMP-Trap", 389: "LDAP", 443: "HTTPS", 445: "SMB",
        465: "SMTPS", 514: "Syslog", 587: "SMTP-Submission", 636: "LDAPS",
        873: "rsync", 993: "IMAPS", 995: "POP3S", 1080: "SOCKS", 1433: "MSSQL",
        1434: "MSSQL-Browser", 1521: "Oracle", 1723: "PPTP", 1883: "MQTT",
        2049: "NFS", 2082: "cPanel", 2083: "cPanel-SSL", 2181: "ZooKeeper",
        2375: "Docker", 2376: "Docker-SSL", 3306: "MySQL", 3389: "RDP",
        4444: "Metasploit", 4848: "GlassFish", 5000: "Flask", 5432: "PostgreSQL",
        5672: "RabbitMQ", 5900: "VNC", 5984: "CouchDB", 6379: "Redis",
        6443: "Kubernetes", 7001: "WebLogic", 8000: "HTTP-Alt", 8080: "HTTP-Proxy",
        8081: "HTTP-Alt", 8443: "HTTPS-Alt", 8888: "HTTP-Alt", 9000: "SonarQube",
        9090: "Prometheus", 9200: "Elasticsearch", 9300: "Elasticsearch",
        11211: "Memcached", 15672: "RabbitMQ-Management", 27017: "MongoDB"
    }
    
    # Sensitive ports with risk levels
    SENSITIVE_PORTS = {
        21: ("high", "FTP - Insecure file transfer protocol"),
        22: ("medium", "SSH - Secure shell, ensure key-based auth"),
        23: ("critical", "Telnet - Unencrypted remote access"),
        25: ("low", "SMTP - Mail server, check for open relay"),
        53: ("low", "DNS - Check for zone transfer"),
        110: ("medium", "POP3 - Unencrypted email"),
        135: ("medium", "MSRPC - Windows RPC endpoint"),
        139: ("high", "NetBIOS - Legacy Windows networking"),
        143: ("medium", "IMAP - Unencrypted email"),
        445: ("critical", "SMB - File sharing, check for EternalBlue"),
        1433: ("high", "MSSQL - Database server"),
        1521: ("high", "Oracle DB - Database server"),
        3306: ("high", "MySQL - Database server"),
        3389: ("critical", "RDP - Remote Desktop Protocol"),
        5432: ("high", "PostgreSQL - Database server"),
        5900: ("critical", "VNC - Remote desktop access"),
        6379: ("high", "Redis - Database/cache server"),
        27017: ("high", "MongoDB - Database server")
    }
    
    def __init__(self, config: Config):
        self.config = config
        self.db = DatabaseManager()
        self.threat_intel = ThreatIntelEngine(config, self.db)
        self.report_gen = ReportGenerator()
    
    # ========================================================================
    # Command Execution
    # ========================================================================
    def execute_command(self, cmd: List[str], timeout: int = 30) -> Tuple[bool, str]:
        """Execute shell command"""
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=timeout,
                encoding='utf-8',
                errors='ignore'
            )
            return result.returncode == 0, result.stdout + result.stderr
        except subprocess.TimeoutExpired:
            return False, f"Command timed out after {timeout} seconds"
        except Exception as e:
            return False, str(e)
    
    # ========================================================================
    # Ping Analysis
    # ========================================================================
    def ping_target(self, target: str, count: int = 4) -> Dict[str, Any]:
        """Ping target IP address"""
        result = {
            "success": False,
            "output": "",
            "avg_rtt": None,
            "min_rtt": None,
            "max_rtt": None,
            "packet_loss": 100,
            "packets_sent": count,
            "packets_received": 0
        }
        
        try:
            if platform.system().lower() == 'windows':
                cmd = ['ping', '-n', str(count), '-w', '3000', target]
            else:
                cmd = ['ping', '-c', str(count), '-W', '3', target]
            
            success, output = self.execute_command(cmd, timeout=15)
            result["success"] = success
            result["output"] = output[:500]
            
            if success:
                if platform.system().lower() == 'windows':
                    match = re.search(r'Average = (\d+)ms', output)
                    if match:
                        result["avg_rtt"] = int(match.group(1))
                    match = re.search(r'Minimum = (\d+)ms', output)
                    if match:
                        result["min_rtt"] = int(match.group(1))
                    match = re.search(r'Maximum = (\d+)ms', output)
                    if match:
                        result["max_rtt"] = int(match.group(1))
                else:
                    match = re.search(r'rtt min/avg/max/mdev = ([\d.]+)/([\d.]+)/([\d.]+)/', output)
                    if match:
                        result["min_rtt"] = float(match.group(1))
                        result["avg_rtt"] = float(match.group(2))
                        result["max_rtt"] = float(match.group(3))
                
                loss_match = re.search(r'(\d+)% packet loss', output)
                if loss_match:
                    result["packet_loss"] = int(loss_match.group(1))
                    result["packets_received"] = count - int(count * result["packet_loss"] / 100)
                else:
                    result["packet_loss"] = 0
                    result["packets_received"] = count
        except Exception as e:
            result["output"] = f"Error: {str(e)}"
        
        return result
    
    # ========================================================================
    # Port Scanning
    # ========================================================================
    def scan_port(self, target: str, port: int, timeout: float = 1.0) -> Tuple[int, bool, str]:
        """Scan a single port"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            result = sock.connect_ex((target, port))
            
            if result == 0:
                # Try to grab banner
                banner = ""
                try:
                    sock.settimeout(2)
                    sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
                    banner = sock.recv(1024).decode('utf-8', errors='ignore')[:100]
                except:
                    pass
                
                sock.close()
                return port, True, banner
            
            sock.close()
            return port, False, ""
        except Exception:
            return port, False, ""
    
    def scan_ports(
        self,
        target: str,
        port_range: Tuple[int, int] = (1, 1024),
        threads: int = 100,
        scan_type: str = "quick"
    ) -> Dict[str, Any]:
        """Scan ports on target IP"""
        result = {
            "success": False,
            "output": "",
            "open_ports": [],
            "scan_type": scan_type,
            "ports_scanned": 0
        }
        
        try:
            # Determine ports to scan
            if scan_type == "quick":
                ports_to_scan = list(self.COMMON_PORTS.keys())
            elif scan_type == "full":
                ports_to_scan = list(range(1, 65536))
            else:
                ports_to_scan = list(range(port_range[0], port_range[1] + 1))
            
            result["ports_scanned"] = len(ports_to_scan)
            open_ports = []
            
            # Use ThreadPoolExecutor for parallel scanning
            with ThreadPoolExecutor(max_workers=min(threads, len(ports_to_scan))) as executor:
                futures = {
                    executor.submit(self.scan_port, target, port): port
                    for port in ports_to_scan
                }
                
                for future in as_completed(futures):
                    try:
                        port, is_open, banner = future.result(timeout=5)
                        if is_open:
                            service = self.COMMON_PORTS.get(port, socket.getservbyport(port) if port < 1024 else "unknown")
                            risk_level = "low"
                            risk_description = ""
                            
                            if port in self.SENSITIVE_PORTS:
                                risk_level, risk_description = self.SENSITIVE_PORTS[port]
                            
                            port_info = {
                                "port": port,
                                "protocol": "tcp",
                                "state": "open",
                                "service": service,
                                "version": "",
                                "banner": banner[:200] if banner else "",
                                "risk_level": risk_level,
                                "risk_description": risk_description,
                                "vulnerabilities": []
                            }
                            open_ports.append(port_info)
                    except Exception:
                        pass
            
            result["open_ports"] = open_ports
            result["success"] = True
            result["output"] = f"Found {len(open_ports)} open ports out of {len(ports_to_scan)} scanned"
            
            logger.info(f"Port scan completed: {len(open_ports)} open ports")
        
        except Exception as e:
            result["output"] = f"Error: {str(e)}"
            logger.error(f"Port scan error: {e}")
        
        return result
    
    # ========================================================================
    # Geolocation
    # ========================================================================
    def get_geolocation(self, target: str) -> Dict[str, Any]:
        """Get IP geolocation"""
        result = {
            "success": False,
            "country": "Unknown",
            "region": "Unknown",
            "city": "Unknown",
            "isp": "Unknown",
            "lat": "Unknown",
            "lon": "Unknown",
            "org": "Unknown",
            "timezone": "Unknown",
            "currency": "Unknown"
        }
        
        try:
            response = requests.get(
                f"http://ip-api.com/json/{target}",
                timeout=10,
                params={"fields": "status,country,regionName,city,isp,lat,lon,org,timezone,currency"}
            )
            if response.status_code == 200:
                data = response.json()
                if data.get('status') == 'success':
                    result["success"] = True
                    result["country"] = data.get('country', 'Unknown')
                    result["region"] = data.get('regionName', 'Unknown')
                    result["city"] = data.get('city', 'Unknown')
                    result["isp"] = data.get('isp', 'Unknown')
                    result["lat"] = data.get('lat', 'Unknown')
                    result["lon"] = data.get('lon', 'Unknown')
                    result["org"] = data.get('org', 'Unknown')
                    result["timezone"] = data.get('timezone', 'Unknown')
                    result["currency"] = data.get('currency', 'Unknown')
        except Exception as e:
            logger.error(f"Geolocation error: {e}")
        
        return result
    
    # ========================================================================
    # Traffic Monitoring
    # ========================================================================
    def monitor_traffic(self, target: str, duration: int = 30) -> Dict[str, Any]:
        """Monitor traffic to/from target IP"""
        result = {
            "success": False,
            "output": "",
            "connections": [],
            "connection_count": 0,
            "threat_level": "low",
            "duration": duration
        }
        
        try:
            start_time = time.time()
            connections_seen = {}
            
            result["output"] = f"Monitoring traffic for {duration}s..."
            
            # Monitor network connections
            while time.time() - start_time < min(duration, 5):
                try:
                    # Get active connections
                    if platform.system().lower() == 'windows':
                        cmd = ['netstat', '-an']
                    else:
                        cmd = ['netstat', '-tun']
                    
                    success, output = self.execute_command(cmd, timeout=5)
                    if success:
                        for line in output.split('\n'):
                            if target in line:
                                # Parse connection info
                                parts = line.split()
                                if len(parts) >= 4:
                                    protocol = "TCP" if 'tcp' in parts[0].lower() else "UDP"
                                    state = parts[-1] if len(parts) > 4 else "UNKNOWN"
                                    conn_key = f"{protocol}_{parts[1] if len(parts) > 1 else 'unknown'}"
                                    
                                    if conn_key not in connections_seen:
                                        connections_seen[conn_key] = {
                                            "protocol": protocol,
                                            "state": state,
                                            "timestamp": datetime.datetime.now().isoformat()
                                        }
                except Exception:
                    pass
                
                time.sleep(0.5)
            
            result["connections"] = list(connections_seen.values())
            result["connection_count"] = len(connections_seen)
            result["success"] = True
            
            # Determine threat level
            if len(connections_seen) > 10:
                result["threat_level"] = "high"
            elif len(connections_seen) > 5:
                result["threat_level"] = "medium"
            else:
                result["threat_level"] = "low"
            
        except Exception as e:
            result["output"] = f"Error: {str(e)}"
            logger.error(f"Traffic monitor error: {e}")
        
        return result
    
    # ========================================================================
    # Vulnerability Assessment
    # ========================================================================
    def detect_vulnerabilities(self, target: str, port_scan: Dict) -> List[Dict]:
        """Detect vulnerabilities based on port scan results"""
        vulnerabilities = []
        
        open_ports = port_scan.get("open_ports", [])
        
        for port_info in open_ports:
            port = port_info.get("port", 0)
            service = port_info.get("service", "unknown")
            banner = port_info.get("banner", "")
            
            # Check for known vulnerabilities based on port/service
            if port == 23:  # Telnet
                vulnerabilities.append({
                    "id": "PENBOX-001",
                    "name": "Telnet Service Exposed",
                    "description": "Telnet is an insecure protocol that transmits data in plaintext. "
                                  "It should be disabled in favor of SSH.",
                    "severity": "critical",
                    "category": "network",
                    "cve_id": None,
                    "cvss_score": 9.0,
                    "port": port,
                    "service": "Telnet",
                    "remediation": "Disable Telnet and use SSH for remote administration."
                })
            
            elif port == 21:  # FTP
                vulnerabilities.append({
                    "id": "PENBOX-002",
                    "name": "FTP Service Exposed",
                    "description": "FTP transmits credentials and data in plaintext. "
                                  "Consider using SFTP or FTPS instead.",
                    "severity": "high",
                    "category": "network",
                    "cve_id": None,
                    "cvss_score": 7.5,
                    "port": port,
                    "service": "FTP",
                    "remediation": "Disable FTP and implement SFTP/FTPS."
                })
            
            elif port == 445:  # SMB
                vulnerabilities.append({
                    "id": "PENBOX-003",
                    "name": "SMB Service Exposed",
                    "description": "SMB is exposed. Ensure it is patched against EternalBlue (MS17-010) "
                                  "and other SMB vulnerabilities.",
                    "severity": "critical",
                    "category": "network",
                    "cve_id": "CVE-2017-0144",
                    "cvss_score": 9.3,
                    "port": port,
                    "service": "SMB",
                    "remediation": "Apply MS17-010 patch, restrict SMB access, disable SMBv1."
                })
            
            elif port == 3389:  # RDP
                vulnerabilities.append({
                    "id": "PENBOX-004",
                    "name": "RDP Service Exposed",
                    "description": "Remote Desktop Protocol is exposed to the internet. "
                                  "This is a common attack vector for ransomware.",
                    "severity": "critical",
                    "category": "network",
                    "cve_id": "CVE-2019-0708",
                    "cvss_score": 9.8,
                    "port": port,
                    "service": "RDP",
                    "remediation": "Restrict RDP access via VPN, enable NLA, use strong passwords."
                })
            
            elif port == 3306:  # MySQL
                vulnerabilities.append({
                    "id": "PENBOX-005",
                    "name": "MySQL Service Exposed",
                    "description": "MySQL database is exposed to the internet. "
                                  "This could lead to unauthorized data access.",
                    "severity": "high",
                    "category": "data",
                    "cve_id": None,
                    "cvss_score": 8.0,
                    "port": port,
                    "service": "MySQL",
                    "remediation": "Restrict MySQL access to localhost or specific IPs, use strong passwords."
                })
            
            elif port == 5432:  # PostgreSQL
                vulnerabilities.append({
                    "id": "PENBOX-006",
                    "name": "PostgreSQL Service Exposed",
                    "description": "PostgreSQL database is exposed to the internet.",
                    "severity": "high",
                    "category": "data",
                    "cve_id": None,
                    "cvss_score": 8.0,
                    "port": port,
                    "service": "PostgreSQL",
                    "remediation": "Restrict PostgreSQL access, use strong authentication."
                })
            
            elif port == 6379:  # Redis
                vulnerabilities.append({
                    "id": "PENBOX-007",
                    "name": "Redis Service Exposed",
                    "description": "Redis is exposed without authentication. "
                                  "This can lead to unauthorized data access or remote code execution.",
                    "severity": "critical",
                    "category": "data",
                    "cve_id": None,
                    "cvss_score": 9.0,
                    "port": port,
                    "service": "Redis",
                    "remediation": "Enable Redis authentication, bind to localhost, use firewall rules."
                })
            
            elif port == 27017:  # MongoDB
                vulnerabilities.append({
                    "id": "PENBOX-008",
                    "name": "MongoDB Service Exposed",
                    "description": "MongoDB is exposed to the internet. "
                                  "This can lead to data breaches.",
                    "severity": "high",
                    "category": "data",
                    "cve_id": None,
                    "cvss_score": 8.5,
                    "port": port,
                    "service": "MongoDB",
                    "remediation": "Enable authentication, bind to localhost, use firewall."
                })
            
            elif port == 5900:  # VNC
                vulnerabilities.append({
                    "id": "PENBOX-009",
                    "name": "VNC Service Exposed",
                    "description": "VNC remote desktop is exposed. "
                                  "VNC often has weak or no authentication.",
                    "severity": "high",
                    "category": "network",
                    "cve_id": None,
                    "cvss_score": 8.0,
                    "port": port,
                    "service": "VNC",
                    "remediation": "Use VNC over SSH tunnel, enable strong authentication."
                })
            
            elif port == 1433:  # MSSQL
                vulnerabilities.append({
                    "id": "PENBOX-010",
                    "name": "MSSQL Service Exposed",
                    "description": "Microsoft SQL Server is exposed to the internet.",
                    "severity": "high",
                    "category": "data",
                    "cve_id": None,
                    "cvss_score": 8.0,
                    "port": port,
                    "service": "MSSQL",
                    "remediation": "Restrict MSSQL access, use Windows authentication, enable encryption."
                })
            
            # Check for outdated HTTP server versions in banner
            if port in [80, 8080, 8000, 443, 8443] and banner:
                # Check for old Apache versions
                apache_match = re.search(r'Apache/(\d+\.\d+\.\d+)', banner)
                if apache_match:
                    version = apache_match.group(1)
                    try:
                        major, minor, patch = map(int, version.split('.'))
                        if major == 2 and minor < 4:
                            vulnerabilities.append({
                                "id": f"PENBOX-APACHE-{version}",
                                "name": f"Outdated Apache Version ({version})",
                                "description": f"Apache {version} is outdated and may have known vulnerabilities.",
                                "severity": "medium",
                                "category": "application",
                                "cve_id": None,
                                "cvss_score": 5.0,
                                "port": port,
                                "service": "Apache",
                                "remediation": "Upgrade to the latest Apache version."
                            })
                    except:
                        pass
                
                # Check for old nginx versions
                nginx_match = re.search(r'nginx/(\d+\.\d+\.\d+)', banner)
                if nginx_match:
                    version = nginx_match.group(1)
                    try:
                        major, minor, patch = map(int, version.split('.'))
                        if major == 1 and minor < 14:
                            vulnerabilities.append({
                                "id": f"PENBOX-NGINX-{version}",
                                "name": f"Outdated Nginx Version ({version})",
                                "description": f"Nginx {version} is outdated and may have known vulnerabilities.",
                                "severity": "medium",
                                "category": "application",
                                "cve_id": None,
                                "cvss_score": 5.0,
                                "port": port,
                                "service": "Nginx",
                                "remediation": "Upgrade to the latest Nginx version."
                            })
                    except:
                        pass
        
        return vulnerabilities
    
    # ========================================================================
    # Security Analysis
    # ========================================================================
    def analyze_security(
        self,
        target: str,
        port_scan: Dict,
        traffic_monitor: Dict,
        vulnerabilities: List[Dict],
        threat_intel: ThreatIntel
    ) -> Dict[str, Any]:
        """Analyze security status of target IP"""
        result = {
            "is_blocked": self.db.is_ip_blocked(target),
            "risk_score": 0,
            "risk_level": "low",
            "threats_detected": [],
            "open_ports": [p.get('port') for p in port_scan.get('open_ports', [])],
            "vulnerability_count": len(vulnerabilities),
            "traffic_level": traffic_monitor.get('threat_level', 'low')
        }
        
        risk_score = 0
        
        # Port-based risk
        open_ports = port_scan.get("open_ports", [])
        open_ports_count = len(open_ports)
        
        if open_ports_count > 15:
            risk_score += 30
            result["threats_detected"].append(f"Excessive open ports detected ({open_ports_count})")
        elif open_ports_count > 8:
            risk_score += 20
            result["threats_detected"].append(f"Multiple open ports detected ({open_ports_count})")
        elif open_ports_count > 3:
            risk_score += 10
        
        # Sensitive port risk
        for port_info in open_ports:
            port = port_info.get("port", 0)
            risk_level = port_info.get("risk_level", "low")
            
            if risk_level == "critical":
                risk_score += 20
                result["threats_detected"].append(
                    f"Critical service exposed on port {port} ({port_info.get('service', 'unknown')})"
                )
            elif risk_level == "high":
                risk_score += 12
                result["threats_detected"].append(
                    f"High-risk service exposed on port {port} ({port_info.get('service', 'unknown')})"
                )
            elif risk_level == "medium":
                risk_score += 6
        
        # Vulnerability-based risk
        for vuln in vulnerabilities:
            severity = vuln.get("severity", "low")
            cvss = vuln.get("cvss_score", 0)
            
            if severity == "critical":
                risk_score += 25
                result["threats_detected"].append(f"Critical vulnerability: {vuln.get('name')}")
            elif severity == "high":
                risk_score += 15
                result["threats_detected"].append(f"High vulnerability: {vuln.get('name')}")
            elif severity == "medium":
                risk_score += 8
            elif severity == "low":
                risk_score += 3
        
        # Traffic-based risk
        traffic_level = traffic_monitor.get("threat_level", "low")
        if traffic_level == "high":
            risk_score += 20
            result["threats_detected"].append("High traffic volume - possible scanning or attack")
        elif traffic_level == "medium":
            risk_score += 10
        
        # Threat intel risk
        if threat_intel.is_malicious:
            risk_score += 30
            result["threats_detected"].append("IP is marked as malicious in threat intelligence")
        
        if threat_intel.is_tor_exit:
            risk_score += 15
            result["threats_detected"].append("IP is a TOR exit node")
        
        if threat_intel.blacklists:
            risk_score += 10
            result["threats_detected"].append(f"IP found in blacklists: {', '.join(threat_intel.blacklists)}")
        
        # Previously blocked
        if result["is_blocked"]:
            risk_score += 40
            result["threats_detected"].append("IP is currently blocked")
        
        # Cap risk score at 100
        result["risk_score"] = min(risk_score, 100)
        
        # Determine risk level
        if result["risk_score"] >= 70:
            result["risk_level"] = "critical"
        elif result["risk_score"] >= 45:
            result["risk_level"] = "high"
        elif result["risk_score"] >= 20:
            result["risk_level"] = "medium"
        else:
            result["risk_level"] = "low"
        
        return result
    
    # ========================================================================
    # Recommendations
    # ========================================================================
    def generate_recommendations(self, analysis: Dict) -> List[str]:
        """Generate security recommendations based on analysis"""
        recommendations = []
        
        ping = analysis.get("ping_result", {})
        if not ping.get("success"):
            recommendations.append("Target is not responding to ping - may be down, blocking ICMP, or behind a firewall.")
        elif ping.get("packet_loss", 0) > 20:
            recommendations.append(f"High packet loss ({ping.get('packet_loss', 0)}%) detected - investigate network stability.")
        
        ports = analysis.get("port_scan_result", {}).get("open_ports", [])
        if len(ports) > 10:
            recommendations.append("Multiple open ports detected - review and close unnecessary services.")
        
        for port_info in ports:
            port = port_info.get("port", 0)
            service = port_info.get("service", "unknown")
            
            if port == 23:
                recommendations.append("Disable Telnet (port 23) immediately - use SSH instead.")
            elif port == 21:
                recommendations.append("Replace FTP (port 21) with SFTP or FTPS.")
            elif port == 3389:
                recommendations.append("Restrict RDP (port 3389) access via VPN and enable Network Level Authentication.")
            elif port == 445:
                recommendations.append("Apply MS17-010 patch for SMB and disable SMBv1.")
            elif port in [3306, 5432, 1433, 1521, 27017, 6379]:
                recommendations.append(f"Restrict database service ({service} on port {port}) access to trusted IPs only.")
        
        vulnerabilities = analysis.get("vulnerabilities", [])
        critical_vulns = [v for v in vulnerabilities if v.get("severity") == "critical"]
        high_vulns = [v for v in vulnerabilities if v.get("severity") == "high"]
        
        if critical_vulns:
            recommendations.append(f"Address {len(critical_vulns)} critical vulnerabilities immediately.")
        if high_vulns:
            recommendations.append(f"Prioritize remediation of {len(high_vulns)} high-severity vulnerabilities.")
        
        security = analysis.get("security_status", {})
        if security.get("risk_level") in ["critical", "high"]:
            recommendations.append("Consider blocking this IP address due to high risk profile.")
        
        traffic = analysis.get("traffic_monitor_result", {})
        if traffic.get("threat_level") == "high":
            recommendations.append("Investigate high traffic volume - possible scanning or attack activity.")
        
        intel = analysis.get("threat_intel", {})
        if intel.get("is_malicious"):
            recommendations.append("IP is flagged as malicious - block and monitor for related activity.")
        if intel.get("is_tor_exit"):
            recommendations.append("IP is a TOR exit node - consider blocking if not required.")
        
        if not recommendations:
            recommendations.append("No immediate security concerns detected. Continue regular monitoring.")
        
        return recommendations
    
    # ========================================================================
    # Complete IP Analysis
    # ========================================================================
    def analyze_ip(
        self,
        target: str,
        scan_type: str = "quick",
        generate_report: bool = True,
        report_format: str = "both"
    ) -> Tuple[IPAnalysisResult, Dict[str, str]]:
        """Complete IP analysis with report generation"""
        start_time = time.time()
        reports = {}
        
        try:
            # Validate and resolve target
            original_target = target
            try:
                ipaddress.ip_address(target)
            except ValueError:
                try:
                    target = socket.gethostbyname(target)
                    logger.info(f"Resolved {original_target} to {target}")
                except:
                    result = IPAnalysisResult(
                        target_ip=original_target,
                        scan_type=scan_type,
                        success=False,
                        error="Invalid IP address or hostname"
                    )
                    return result, reports
            
            logger.info(f"Starting {scan_type} analysis for IP: {target}")
            
            # 1. Ping analysis
            ping_result = self.ping_target(target)
            
            # 2. Port scan
            if scan_type == "quick":
                port_scan_result = self.scan_ports(target, scan_type="quick")
            elif scan_type == "full":
                port_scan_result = self.scan_ports(target, scan_type="full")
            else:
                port_scan_result = self.scan_ports(target, port_range=(1, 1024), scan_type="standard")
            
            # 3. Geolocation
            geolocation_result = self.get_geolocation(target)
            
            # 4. Traffic monitoring
            traffic_monitor_result = self.monitor_traffic(target, duration=min(self.config.monitoring_duration, 5))
            
            # 5. Vulnerability detection
            vulnerabilities = self.detect_vulnerabilities(target, port_scan_result)
            
            # 6. Threat intelligence
            threat_intel = self.threat_intel.analyze_ip(target)
            
            # 7. Security analysis
            security_status = self.analyze_security(
                target, port_scan_result, traffic_monitor_result, vulnerabilities, threat_intel
            )
            
            # 8. Generate recommendations
            analysis_dict = {
                "ping_result": ping_result,
                "port_scan_result": port_scan_result,
                "traffic_monitor_result": traffic_monitor_result,
                "geolocation_result": geolocation_result,
                "vulnerabilities": vulnerabilities,
                "security_status": security_status,
                "threat_intel": threat_intel.to_dict()
            }
            recommendations = self.generate_recommendations(analysis_dict)
            
            # 9. Create result object
            duration = time.time() - start_time
            
            result = IPAnalysisResult(
                target_ip=target,
                scan_type=scan_type,
                ping_result=ping_result,
                port_scan_result=port_scan_result,
                open_ports=port_scan_result.get("open_ports", []),
                geolocation_result=geolocation_result,
                traffic_monitor_result=traffic_monitor_result,
                security_status=security_status,
                vulnerabilities=[v for v in vulnerabilities],
                threat_intel=threat_intel.to_dict(),
                risk_score=security_status.get("risk_score", 0),
                risk_level=security_status.get("risk_level", "low"),
                recommendations=recommendations,
                success=True,
                duration=duration
            )
            
            # 10. Generate report
            if generate_report:
                reports = self.report_gen.generate_report(result, report_format)
                result.report_paths = reports
            
            # 11. Save to database
            report_path = reports.get('pdf', reports.get('html', ''))
            graphics_path = GRAPHICS_DIR if result.graphics_files else ""
            
            self.db.save_analysis(
                target,
                result.to_dict(),
                report_path,
                graphics_path,
                source="local",
                scan_type=scan_type,
                duration=duration
            )
            
            # Save vulnerabilities
            for vuln in vulnerabilities:
                self.db.save_vulnerability(target, vuln)
            
            # Create alert if critical
            if result.risk_level == "critical":
                self.db.create_alert(
                    alert_type="critical_threat",
                    severity="critical",
                    title=f"Critical threat detected: {target}",
                    description=f"Risk score: {result.risk_score}/100. "
                               f"Found {len(vulnerabilities)} vulnerabilities.",
                    target_ip=target
                )
            
            logger.info(f"Analysis completed for {target} in {duration:.2f}s "
                       f"(Risk: {result.risk_level.upper()}, Score: {result.risk_score})")
            
            return result, reports
            
        except Exception as e:
            logger.error(f"Analysis failed for {target}: {e}")
            traceback.print_exc()
            
            result = IPAnalysisResult(
                target_ip=target,
                scan_type=scan_type,
                success=False,
                error=str(e),
                duration=time.time() - start_time
            )
            return result, reports

# ============================================================================
# PLATFORM INTEGRATION BASE
# ============================================================================
class PlatformIntegration:
    """Base class for platform integrations"""
    
    def __init__(self, config: Config, engine: IPAnalysisEngine):
        self.config = config
        self.engine = engine
        self.running = False
        self.platform_name = "unknown"
    
    def start(self) -> bool:
        """Start the platform integration"""
        raise NotImplementedError
    
    def stop(self):
        """Stop the platform integration"""
        self.running = False
    
    def send_alert(self, message: str, severity: str = "info") -> bool:
        """Send an alert to the platform"""
        raise NotImplementedError
    
    def log_command(self, user_id: str, user_name: str, target_ip: str, command: str, success: bool = True):
        """Log command usage"""
        self.engine.db.log_platform_command(
            self.platform_name, user_id, user_name, target_ip, command, success
        )

# ============================================================================
# DISCORD BOT
# ============================================================================
class DiscordBot(PlatformIntegration):
    """Discord bot for pen-Box-v1"""
    
    def __init__(self, config: Config, engine: IPAnalysisEngine):
        super().__init__(config, engine)
        self.platform_name = "discord"
        self.bot = None
        self.loop = None
    
    async def start(self) -> bool:
        """Start Discord bot"""
        if not DISCORD_AVAILABLE:
            logger.error("discord.py not installed")
            return False
        
        if not self.config.discord_token:
            logger.error("Discord token not configured")
            return False
        
        try:
            intents = discord.Intents.default()
            intents.message_content = True
            
            self.bot = commands.Bot(
                command_prefix='!',
                intents=intents,
                help_command=None
            )
            
            @self.bot.event
            async def on_ready():
                logger.info(f'Discord bot connected as {self.bot.user}')
                await self.bot.change_presence(
                    activity=discord.Activity(
                        type=discord.ActivityType.watching,
                        name="!analyze <ip> | !stats <ip> | !help"
                    )
                )
            
            @self.bot.command(name='help')
            async def help_command(ctx):
                embed = discord.Embed(
                    title="pen-Box-v1 - Help",
                    description="Advanced Cybersecurity Threat Detection Tool",
                    color=discord.Color.from_rgb(26, 95, 180)
                )
                
                embed.add_field(
                    name="🔍 Analysis Commands",
                    value="`!analyze <ip>` - Complete IP analysis with report\n"
                          "`!quick <ip>` - Quick port scan\n"
                          "`!stats <ip>` - Statistics graphics\n"
                          "`!vulns <ip>` - Vulnerability scan",
                    inline=False
                )
                
                embed.add_field(
                    name="📊 Report Commands",
                    value="`!report <ip>` - Get latest report\n"
                          "`!list` - List recent analyses",
                    inline=False
                )
                
                embed.add_field(
                    name="🛡️ Blocking Commands",
                    value="`!block <ip> [reason]` - Block IP (Admin)\n"
                          "`!unblock <ip>` - Unblock IP (Admin)\n"
                          "`!blocked` - List blocked IPs",
                    inline=False
                )
                
                embed.add_field(
                    name="📈 Status Commands",
                    value="`!status` - System status\n"
                          "`!alerts` - Recent alerts",
                    inline=False
                )
                
                await ctx.send(embed=embed)
            
            @self.bot.command(name='analyze')
            async def analyze_command(ctx, target: str):
                await ctx.send(f"🔍 Analyzing `{target}`... This may take a moment.")
                
                result, reports = self.engine.analyze_ip(target, generate_report=True)
                
                self.log_command(str(ctx.author.id), ctx.author.name, target, "analyze", result.success)
                
                if result.success:
                    embed = discord.Embed(
                        title=f"Analysis: {result.target_ip}",
                        color=discord.Color.from_rgb(
                            231, 76, 60) if result.risk_level in ["critical", "high"] else discord.Color.from_rgb(26, 95, 180),
                        timestamp=datetime.datetime.now()
                    )
                    
                    embed.add_field(
                        name="Ping",
                        value=f"{'Online' if result.ping_result.get('success') else 'Offline'}\n"
                              f"Avg: {result.ping_result.get('avg_rtt', 'N/A')}ms",
                        inline=True
                    )
                    
                    geo = result.geolocation_result
                    embed.add_field(
                        name="Location",
                        value=f"{geo.get('country', 'Unknown')}\n{geo.get('city', 'Unknown')}",
                        inline=True
                    )
                    
                    embed.add_field(
                        name="Ports",
                        value=f"Open: {len(result.open_ports)}",
                        inline=True
                    )
                    
                    embed.add_field(
                        name="Risk Level",
                        value=f"**{result.risk_level.upper()}**\nScore: {result.risk_score}/100",
                        inline=True
                    )
                    
                    embed.add_field(
                        name="Vulnerabilities",
                        value=str(len(result.vulnerabilities)),
                        inline=True
                    )
                    
                    if result.recommendations:
                        rec_text = "\n".join(f"• {r[:80]}" for r in result.recommendations[:5])
                        embed.add_field(
                            name="Recommendations",
                            value=rec_text,
                            inline=False
                        )
                    
                    await ctx.send(embed=embed)
                    
                    if reports:
                        for report_type, report_path in reports.items():
                            if os.path.exists(report_path):
                                await ctx.send(file=File(report_path))
                else:
                    await ctx.send(f"❌ Analysis failed: {result.error}")
            
            @self.bot.command(name='quick')
            async def quick_command(ctx, target: str):
                await ctx.send(f"⚡ Quick scanning `{target}`...")
                
                port_scan = self.engine.scan_ports(target, scan_type="quick")
                
                self.log_command(str(ctx.author.id), ctx.author.name, target, "quick", port_scan.get("success", False))
                
                if port_scan.get("success"):
                    open_ports = port_scan.get("open_ports", [])
                    
                    embed = discord.Embed(
                        title=f"Quick Scan: {target}",
                        color=discord.Color.from_rgb(26, 95, 180)
                    )
                    
                    embed.add_field(name="Open Ports", value=str(len(open_ports)), inline=True)
                    
                    if open_ports:
                        port_list = ", ".join(f"`{p.get('port')}`" for p in open_ports[:15])
                        embed.add_field(name="Ports", value=port_list, inline=False)
                    
                    await ctx.send(embed=embed)
                else:
                    await ctx.send("❌ Scan failed")
            
            @self.bot.command(name='stats')
            async def stats_command(ctx, target: str):
                await ctx.send(f"📊 Generating statistics for `{target}`...")
                
                analyses = self.engine.db.get_analysis_by_ip(target)
                if not analyses:
                    await ctx.send(f"❌ No analysis found for `{target}`. Run `!analyze {target}` first.")
                    return
                
                latest = analyses[0]
                try:
                    analysis_data = json.loads(latest['analysis_result'])
                    result = IPAnalysisResult(**analysis_data)
                    graphics = self.engine.report_gen.graphics_gen.generate_comprehensive_statistics(result)
                    
                    if graphics:
                        for graphic_path in graphics.values():
                            if os.path.exists(graphic_path):
                                await ctx.send(file=File(graphic_path))
                    else:
                        await ctx.send("❌ Could not generate statistics")
                except Exception as e:
                    await ctx.send(f"❌ Error: {str(e)}")
            
            @self.bot.command(name='block')
            @commands.has_permissions(administrator=True)
            async def block_command(ctx, ip: str, *, reason: str = "High risk detected"):
                try:
                    ipaddress.ip_address(ip)
                except:
                    await ctx.send(f"❌ Invalid IP address: {ip}")
                    return
                
                success = self.engine.db.block_ip(ip, reason, f"discord:{ctx.author}")
                
                if success:
                    embed = discord.Embed(
                        title="IP Blocked",
                        description=f"**IP:** `{ip}`\n**Reason:** {reason}\n**By:** {ctx.author.mention}",
                        color=discord.Color.red()
                    )
                    await ctx.send(embed=embed)
                else:
                    await ctx.send(f"❌ Failed to block {ip}")
            
            @self.bot.command(name='unblock')
            @commands.has_permissions(administrator=True)
            async def unblock_command(ctx, ip: str):
                success = self.engine.db.unblock_ip(ip)
                
                if success:
                    embed = discord.Embed(
                        title="IP Unblocked",
                        description=f"**IP:** `{ip}`\n**By:** {ctx.author.mention}",
                        color=discord.Color.green()
                    )
                    await ctx.send(embed=embed)
                else:
                    await ctx.send(f"❌ Failed to unblock {ip}")
            
            @self.bot.command(name='blocked')
            async def blocked_command(ctx):
                blocked = self.engine.db.get_blocked_ips(active_only=True)
                
                if not blocked:
                    await ctx.send("✅ No IPs are currently blocked.")
                    return
                
                embed = discord.Embed(
                    title=f"Blocked IPs ({len(blocked)})",
                    color=discord.Color.red()
                )
                
                for ip_data in blocked[:15]:
                    embed.add_field(
                        name=f"`{ip_data['ip_address']}`",
                        value=f"Reason: {ip_data.get('reason', 'N/A')[:50]}",
                        inline=False
                    )
                
                await ctx.send(embed=embed)
            
            @self.bot.command(name='list')
            async def list_command(ctx):
                analyses = self.engine.db.get_recent_analyses(10)
                
                if not analyses:
                    await ctx.send("No analyses available")
                    return
                
                embed = discord.Embed(
                    title="Recent Analyses",
                    color=discord.Color.from_rgb(26, 95, 180)
                )
                
                for analysis in analyses:
                    embed.add_field(
                        name=analysis['target_ip'],
                        value=f"{analysis['timestamp'][:16]}\nRisk: {analysis.get('risk_level', 'unknown')}",
                        inline=True
                    )
                
                await ctx.send(embed=embed)
            
            @self.bot.command(name='report')
            async def report_command(ctx, target: str):
                analyses = self.engine.db.get_analysis_by_ip(target)
                
                if not analyses:
                    await ctx.send(f"❌ No reports found for `{target}`")
                    return
                
                latest = analyses[0]
                if latest.get('report_path') and os.path.exists(latest['report_path']):
                    await ctx.send(file=File(latest['report_path']))
                else:
                    await ctx.send(f"❌ No report file found for `{target}`")
            
            @self.bot.command(name='status')
            async def status_command(ctx):
                stats = self.engine.db.get_analysis_statistics()
                blocked = len(self.engine.db.get_blocked_ips(active_only=True))
                
                embed = discord.Embed(
                    title="pen-Box-v1 Status",
                    color=discord.Color.from_rgb(26, 95, 180)
                )
                
                embed.add_field(name="Version", value=APP_VERSION, inline=True)
                embed.add_field(name="Total Analyses", value=str(stats.get('total_analyses', 0)), inline=True)
                embed.add_field(name="Blocked IPs", value=str(blocked), inline=True)
                embed.add_field(name="Analyses Today", value=str(stats.get('analyses_today', 0)), inline=True)
                
                await ctx.send(embed=embed)
            
            @self.bot.command(name='alerts')
            async def alerts_command(ctx):
                alerts = self.engine.db.get_alerts(unacknowledged_only=True, limit=10)
                
                if not alerts:
                    await ctx.send("✅ No unacknowledged alerts.")
                    return
                
                embed = discord.Embed(
                    title=f"Unacknowledged Alerts ({len(alerts)})",
                    color=discord.Color.orange()
                )
                
                for alert in alerts[:10]:
                    embed.add_field(
                        name=f"⚠️ {alert.get('title', 'Alert')[:50]}",
                        value=f"Severity: {alert.get('severity', 'unknown')}\n"
                              f"Time: {alert.get('timestamp', '')[:16]}",
                        inline=False
                    )
                
                await ctx.send(embed=embed)
            
            @self.bot.command(name='vulns')
            async def vulns_command(ctx, target: str):
                analyses = self.engine.db.get_analysis_by_ip(target)
                
                if not analyses:
                    await ctx.send(f"❌ No analysis found for `{target}`. Run `!analyze {target}` first.")
                    return
                
                latest = analyses[0]
                try:
                    analysis_data = json.loads(latest['analysis_result'])
                    vulns = analysis_data.get('vulnerabilities', [])
                    
                    if not vulns:
                        await ctx.send(f"✅ No vulnerabilities found for `{target}`")
                        return
                    
                    embed = discord.Embed(
                        title=f"Vulnerabilities: {target}",
                        description=f"Found {len(vulns)} vulnerabilities",
                        color=discord.Color.red()
                    )
                    
                    for vuln in vulns[:10]:
                        embed.add_field(
                            name=f"[{vuln.get('severity', 'unknown').upper()}] {vuln.get('name', 'Unknown')[:40]}",
                            value=f"Port: {vuln.get('port', 'N/A')} | CVSS: {vuln.get('cvss_score', 0)}\n"
                                  f"{vuln.get('description', '')[:100]}",
                            inline=False
                        )
                    
                    await ctx.send(embed=embed)
                except Exception as e:
                    await ctx.send(f"❌ Error: {str(e)}")
            
            self.running = True
            await self.bot.start(self.config.discord_token)
            return True
            
        except Exception as e:
            logger.error(f"Discord bot error: {e}")
            return False
    
    def start_thread(self):
        """Start Discord bot in a thread"""
        if not self.config.discord_enabled or not self.config.discord_token:
            return False
        
        def run():
            import asyncio
            try:
                asyncio.run(self.start())
            except Exception as e:
                logger.error(f"Discord thread error: {e}")
        
        thread = threading.Thread(target=run, daemon=True)
        thread.start()
        logger.info("Discord bot started in background thread")
        return True
    
    def send_alert(self, message: str, severity: str = "info") -> bool:
        """Send alert to Discord channel"""
        if not DISCORD_AVAILABLE or not self.config.discord_token or not self.config.discord_channel_id:
            return False
        
        try:
            import asyncio
            
            async def send():
                intents = discord.Intents.default()
                client = discord.Client(intents=intents)
                
                @client.event
                async def on_ready():
                    channel = client.get_channel(int(self.config.discord_channel_id))
                    if channel:
                        color = discord.Color.red() if severity == "critical" else \
                               discord.Color.orange() if severity == "high" else \
                               discord.Color.from_rgb(26, 95, 180)
                        
                        embed = discord.Embed(
                            title=f"⚠️ pen-Box-v1 Alert [{severity.upper()}]",
                            description=message,
                            color=color,
                            timestamp=datetime.datetime.now()
                        )
                        await channel.send(embed=embed)
                    await client.close()
                
                await client.start(self.config.discord_token)
            
            asyncio.run(send())
            return True
        except Exception as e:
            logger.error(f"Discord alert error: {e}")
            return False

# ============================================================================
# TELEGRAM BOT
# ============================================================================
class TelegramBot(PlatformIntegration):
    """Telegram bot for pen-Box-v1"""
    
    def __init__(self, config: Config, engine: IPAnalysisEngine):
        super().__init__(config, engine)
        self.platform_name = "telegram"
        self.application = None
    
    async def start(self) -> bool:
        """Start Telegram bot"""
        if not TELEGRAM_AVAILABLE:
            logger.error("python-telegram-bot not installed")
            return False
        
        if not self.config.telegram_token:
            logger.error("Telegram token not configured")
            return False
        
        try:
            self.application = Application.builder().token(self.config.telegram_token).build()
            
            async def start_command(update, context):
                await update.message.reply_text(
                    "🛡️ *pen-Box-v1* - Cybersecurity Threat Detection\n\n"
                    "Available commands:\n"
                    "/analyze <ip> - Complete IP analysis\n"
                    "/quick <ip> - Quick port scan\n"
                    "/stats <ip> - Statistics\n"
                    "/vulns <ip> - Vulnerabilities\n"
                    "/block <ip> [reason] - Block IP (Admin)\n"
                    "/unblock <ip> - Unblock IP (Admin)\n"
                    "/blocked - List blocked IPs\n"
                    "/status - System status\n"
                    "/alerts - Recent alerts",
                    parse_mode='Markdown'
                )
            
            async def analyze_command(update, context):
                if not context.args:
                    await update.message.reply_text("Usage: /analyze <ip>")
                    return
                
                target = context.args[0]
                msg = await update.message.reply_text(f"🔍 Analyzing `{target}`...", parse_mode='Markdown')
                
                result, reports = self.engine.analyze_ip(target, generate_report=True)
                
                self.log_command(
                    str(update.effective_user.id),
                    update.effective_user.username or "unknown",
                    target, "analyze", result.success
                )
                
                if result.success:
                    text = (
                        f"🛡️ *pen-Box-v1 Analysis: {result.target_ip}*\n\n"
                        f"*Ping:* {'Online' if result.ping_result.get('success') else 'Offline'}\n"
                        f"*Location:* {result.geolocation_result.get('country', 'Unknown')}, "
                        f"{result.geolocation_result.get('city', 'Unknown')}\n"
                        f"*Open Ports:* {len(result.open_ports)}\n"
                        f"*Vulnerabilities:* {len(result.vulnerabilities)}\n"
                        f"*Risk Level:* {result.risk_level.upper()}\n"
                        f"*Risk Score:* {result.risk_score}/100\n\n"
                    )
                    
                    if result.recommendations:
                        text += "*Recommendations:*\n"
                        for rec in result.recommendations[:5]:
                            text += f"• {rec[:80]}\n"
                    
                    await msg.edit_text(text, parse_mode='Markdown')
                    
                    # Send reports
                    for report_type, report_path in reports.items():
                        if os.path.exists(report_path):
                            with open(report_path, 'rb') as f:
                                await update.message.reply_document(document=f)
                else:
                    await msg.edit_text(f"❌ Analysis failed: {result.error}")
            
            async def quick_command(update, context):
                if not context.args:
                    await update.message.reply_text("Usage: /quick <ip>")
                    return
                
                target = context.args[0]
                port_scan = self.engine.scan_ports(target, scan_type="quick")
                
                if port_scan.get("success"):
                    open_ports = port_scan.get("open_ports", [])
                    text = f"⚡ *Quick Scan: {target}*\n\nOpen Ports: {len(open_ports)}\n"
                    if open_ports:
                        text += "\n" + ", ".join(f"`{p.get('port')}`" for p in open_ports[:20])
                    await update.message.reply_text(text, parse_mode='Markdown')
                else:
                    await update.message.reply_text("❌ Scan failed")
            
            async def block_command(update, context):
                if not context.args:
                    await update.message.reply_text("Usage: /block <ip> [reason]")
                    return
                
                ip = context.args[0]
                reason = " ".join(context.args[1:]) if len(context.args) > 1 else "High risk detected"
                
                try:
                    ipaddress.ip_address(ip)
                except:
                    await update.message.reply_text(f"❌ Invalid IP: {ip}")
                    return
                
                success = self.engine.db.block_ip(ip, reason, f"telegram:{update.effective_user.username}")
                
                if success:
                    await update.message.reply_text(f"✅ IP `{ip}` blocked\nReason: {reason}", parse_mode='Markdown')
                else:
                    await update.message.reply_text(f"❌ Failed to block {ip}")
            
            async def blocked_command(update, context):
                blocked = self.engine.db.get_blocked_ips(active_only=True)
                
                if not blocked:
                    await update.message.reply_text("✅ No IPs are currently blocked.")
                    return
                
                text = f"🛡️ *Blocked IPs ({len(blocked)})*\n\n"
                for ip_data in blocked[:20]:
                    text += f"`{ip_data['ip_address']}` - {ip_data.get('reason', 'N/A')[:50]}\n"
                
                await update.message.reply_text(text, parse_mode='Markdown')
            
            async def status_command(update, context):
                stats = self.engine.db.get_analysis_statistics()
                blocked = len(self.engine.db.get_blocked_ips(active_only=True))
                
                text = (
                    f"📊 *pen-Box-v1 Status*\n\n"
                    f"Version: {APP_VERSION}\n"
                    f"Total Analyses: {stats.get('total_analyses', 0)}\n"
                    f"Blocked IPs: {blocked}\n"
                    f"Analyses Today: {stats.get('analyses_today', 0)}"
                )
                await update.message.reply_text(text, parse_mode='Markdown')
            
            self.application.add_handler(CommandHandler("start", start_command))
            self.application.add_handler(CommandHandler("help", start_command))
            self.application.add_handler(CommandHandler("analyze", analyze_command))
            self.application.add_handler(CommandHandler("quick", quick_command))
            self.application.add_handler(CommandHandler("block", block_command))
            self.application.add_handler(CommandHandler("blocked", blocked_command))
            self.application.add_handler(CommandHandler("status", status_command))
            
            self.running = True
            await self.application.initialize()
            await self.application.start()
            await self.application.updater.start_polling()
            
            logger.info("Telegram bot started")
            return True
            
        except Exception as e:
            logger.error(f"Telegram bot error: {e}")
            return False
    
    def start_thread(self):
        """Start Telegram bot in a thread"""
        if not self.config.telegram_enabled or not self.config.telegram_token:
            return False
        
        def run():
            import asyncio
            try:
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                loop.run_until_complete(self.start())
            except Exception as e:
                logger.error(f"Telegram thread error: {e}")
        
        thread = threading.Thread(target=run, daemon=True)
        thread.start()
        logger.info("Telegram bot started in background thread")
        return True
    
    def send_alert(self, message: str, severity: str = "info") -> bool:
        """Send alert to Telegram chat"""
        if not TELEGRAM_AVAILABLE or not self.config.telegram_token or not self.config.telegram_chat_id:
            return False
        
        try:
            bot = Bot(token=self.config.telegram_token)
            emoji = "🔴" if severity == "critical" else "🟠" if severity == "high" else "🔵"
            text = f"{emoji} *pen-Box-v1 Alert [{severity.upper()}]*\n\n{message}"
            
            import asyncio
            asyncio.run(bot.send_message(
                chat_id=self.config.telegram_chat_id,
                text=text,
                parse_mode='Markdown'
            ))
            return True
        except Exception as e:
            logger.error(f"Telegram alert error: {e}")
            return False

# ============================================================================
# SLACK BOT
# ============================================================================
class SlackBot(PlatformIntegration):
    """Slack bot for pen-Box-v1"""
    
    def __init__(self, config: Config, engine: IPAnalysisEngine):
        super().__init__(config, engine)
        self.platform_name = "slack"
        self.client = None
    
    def start(self) -> bool:
        """Start Slack integration"""
        if not SLACK_AVAILABLE:
            logger.error("slack-sdk not installed")
            return False
        
        if not self.config.slack_token:
            logger.error("Slack token not configured")
            return False
        
        try:
            self.client = WebClient(token=self.config.slack_token)
            
            # Test connection
            response = self.client.auth_test()
            if response["ok"]:
                logger.info(f"Slack connected as {response['user']}")
                self.running = True
                return True
            else:
                logger.error(f"Slack auth failed: {response}")
                return False
                
        except Exception as e:
            logger.error(f"Slack start error: {e}")
            return False
    
    def send_alert(self, message: str, severity: str = "info") -> bool:
        """Send alert to Slack channel"""
        if not self.client or not self.running:
            return False
        
        try:
            color = "#e74c3c" if severity == "critical" else \
                    "#f39c12" if severity == "high" else "#1a5fb4"
            
            blocks = [
                {
                    "type": "header",
                    "text": {
                        "type": "plain_text",
                        "text": f"🛡️ pen-Box-v1 Alert [{severity.upper()}]"
                    }
                },
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": message
                    }
                },
                {
                    "type": "context",
                    "elements": [
                        {
                            "type": "mrkdwn",
                            "text": f"Generated at {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
                        }
                    ]
                }
            ]
            
            response = self.client.chat_postMessage(
                channel=self.config.slack_channel,
                blocks=blocks,
                text=f"pen-Box-v1 Alert [{severity.upper()}]: {message[:200]}"
            )
            
            return response["ok"]
        except Exception as e:
            logger.error(f"Slack alert error: {e}")
            return False
    
    def send_report(self, target_ip: str, summary: str, report_paths: Dict[str, str]) -> bool:
        """Send report to Slack"""
        if not self.client or not self.running:
            return False
        
        try:
            blocks = [
                {
                    "type": "header",
                    "text": {
                        "type": "plain_text",
                        "text": f"📊 Security Report: {target_ip}"
                    }
                },
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": summary
                    }
                }
            ]
            
            self.client.chat_postMessage(
                channel=self.config.slack_channel,
                blocks=blocks,
                text=f"Security Report for {target_ip}"
            )
            
            # Upload reports
            for report_type, report_path in report_paths.items():
                if os.path.exists(report_path):
                    with open(report_path, 'rb') as f:
                        self.client.files_upload(
                            channels=self.config.slack_channel,
                            file=f,
                            filename=os.path.basename(report_path),
                            title=f"pen-Box-v1 Report ({report_type.upper()})"
                        )
            
            return True
        except Exception as e:
            logger.error(f"Slack report error: {e}")
            return False

# ============================================================================
# GOOGLE CHAT BOT
# ============================================================================
class GoogleChatBot(PlatformIntegration):
    """Google Chat bot for pen-Box-v1"""
    
    def __init__(self, config: Config, engine: IPAnalysisEngine):
        super().__init__(config, engine)
        self.platform_name = "google_chat"
        self.service = None
    
    def start(self) -> bool:
        """Start Google Chat integration"""
        if not GOOGLE_CHAT_AVAILABLE:
            logger.error("Google Chat SDK not installed")
            return False
        
        if not self.config.google_chat_credentials:
            logger.error("Google Chat credentials not configured")
            return False
        
        try:
            credentials = service_account.Credentials.from_service_account_file(
                self.config.google_chat_credentials,
                scopes=['https://www.googleapis.com/auth/chat.bot']
            )
            
            self.service = build('chat', 'v1', credentials=credentials)
            self.running = True
            logger.info("Google Chat connected")
            return True
            
        except Exception as e:
            logger.error(f"Google Chat start error: {e}")
            return False
    
    def send_alert(self, message: str, severity: str = "info") -> bool:
        """Send alert to Google Chat space"""
        if not self.service or not self.running:
            return False
        
        if not self.config.google_chat_space_id:
            return False
        
        try:
            emoji = "🔴" if severity == "critical" else "🟠" if severity == "high" else "🔵"
            
            body = {
                "text": f"{emoji} *pen-Box-v1 Alert [{severity.upper()}]*\n\n{message}"
            }
            
            self.service.spaces().messages().create(
                parent=f"spaces/{self.config.google_chat_space_id}",
                body=body
            ).execute()
            
            return True
        except Exception as e:
            logger.error(f"Google Chat alert error: {e}")
            return False

# ============================================================================
# WEB APP (FLASK)
# ============================================================================
class WebApp:
    """Flask web application for pen-Box-v1"""
    
    def __init__(self, config: Config, engine: IPAnalysisEngine):
        self.config = config
        self.engine = engine
        self.app = None
    
    def create_app(self):
        """Create Flask application"""
        if not FLASK_AVAILABLE:
            logger.error("Flask not installed")
            return None
        
        self.app = Flask(__name__)
        CORS(self.app)
        
        @self.app.route('/')
        def index():
            return render_template_string(self.get_dashboard_html())
        
        @self.app.route('/api/analyze', methods=['POST'])
        def api_analyze():
            data = request.json
            target = data.get('target', '')
            
            if not target:
                return jsonify({'error': 'No target provided'}), 400
            
            result, reports = self.engine.analyze_ip(target, generate_report=False)
            
            return jsonify({
                'success': result.success,
                'target': result.target_ip,
                'risk_score': result.risk_score,
                'risk_level': result.risk_level,
                'open_ports': len(result.open_ports),
                'vulnerabilities': len(result.vulnerabilities),
                'recommendations': result.recommendations,
                'error': result.error
            })
        
        @self.app.route('/api/analyze/full', methods=['POST'])
        def api_analyze_full():
            data = request.json
            target = data.get('target', '')
            
            if not target:
                return jsonify({'error': 'No target provided'}), 400
            
            result, reports = self.engine.analyze_ip(target, generate_report=True)
            
            return jsonify({
                'success': result.success,
                'target': result.target_ip,
                'analysis': result.to_dict(),
                'reports': reports
            })
        
        @self.app.route('/api/stats', methods=['GET'])
        def api_stats():
            stats = self.engine.db.get_analysis_statistics()
            return jsonify(stats)
        
        @self.app.route('/api/blocked', methods=['GET'])
        def api_blocked():
            blocked = self.engine.db.get_blocked_ips(active_only=True)
            return jsonify(blocked)
        
        @self.app.route('/api/block', methods=['POST'])
        def api_block():
            data = request.json
            ip = data.get('ip', '')
            reason = data.get('reason', 'Manual block via web')
            
            if not ip:
                return jsonify({'error': 'No IP provided'}), 400
            
            success = self.engine.db.block_ip(ip, reason, "webapp")
            return jsonify({'success': success})
        
        @self.app.route('/api/unblock', methods=['POST'])
        def api_unblock():
            data = request.json
            ip = data.get('ip', '')
            
            if not ip:
                return jsonify({'error': 'No IP provided'}), 400
            
            success = self.engine.db.unblock_ip(ip)
            return jsonify({'success': success})
        
        @self.app.route('/api/alerts', methods=['GET'])
        def api_alerts():
            alerts = self.engine.db.get_alerts(unacknowledged_only=True)
            return jsonify(alerts)
        
        @self.app.route('/api/recent', methods=['GET'])
        def api_recent():
            analyses = self.engine.db.get_recent_analyses(20)
            results = []
            for a in analyses:
                results.append({
                    'target_ip': a['target_ip'],
                    'timestamp': a['timestamp'],
                    'risk_level': a.get('risk_level', 'unknown'),
                    'risk_score': a.get('risk_score', 0)
                })
            return jsonify(results)
        
        return self.app
    
    def get_dashboard_html(self) -> str:
        """Get dashboard HTML with blue theme"""
        return """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>pen-Box-v1 - Cybersecurity Dashboard</title>
    <style>
        :root {
            --primary: #1a5fb4;
            --secondary: #3584e4;
            --tertiary: #62a0ea;
            --light: #99c1f1;
            --lighter: #c6d9f5;
            --dark: #0d3b66;
            --accent: #00b4d8;
            --success: #2ecc71;
            --warning: #f39c12;
            --danger: #e74c3c;
            --critical: #c0392b;
            --gray: #6c757d;
        }
        
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #0d3b66 0%, #1a5fb4 100%);
            min-height: 100vh;
            color: #fff;
            padding: 20px;
        }
        
        .container { max-width: 1400px; margin: 0 auto; }
        
        .header {
            text-align: center;
            padding: 30px 0;
        }
        
        .header h1 {
            font-size: 2.5em;
            letter-spacing: 3px;
            text-shadow: 0 2px 10px rgba(0,0,0,0.3);
        }
        
        .header p { opacity: 0.8; margin-top: 5px; }
        
        .dashboard-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin: 30px 0;
        }
        
        .card {
            background: rgba(255,255,255,0.1);
            backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 25px;
            border: 1px solid rgba(255,255,255,0.2);
        }
        
        .card h2 {
            font-size: 1.2em;
            margin-bottom: 15px;
            color: var(--light);
        }
        
        .stat-value {
            font-size: 2.5em;
            font-weight: bold;
        }
        
        .stat-label {
            font-size: 0.9em;
            opacity: 0.7;
            margin-top: 5px;
        }
        
        .analyze-form {
            background: rgba(255,255,255,0.1);
            backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 25px;
            margin: 20px 0;
        }
        
        .analyze-form h2 { color: var(--light); margin-bottom: 15px; }
        
        .input-group {
            display: flex;
            gap: 10px;
        }
        
        .input-group input {
            flex: 1;
            padding: 15px 20px;
            border: 1px solid rgba(255,255,255,0.3);
            border-radius: 10px;
            background: rgba(255,255,255,0.1);
            color: #fff;
            font-size: 1em;
        }
        
        .input-group input::placeholder { color: rgba(255,255,255,0.5); }
        
        .btn {
            padding: 15px 30px;
            border: none;
            border-radius: 10px;
            background: var(--accent);
            color: var(--dark);
            font-weight: bold;
            font-size: 1em;
            cursor: pointer;
            transition: all 0.3s;
        }
        
        .btn:hover {
            background: var(--light);
            transform: translateY(-2px);
        }
        
        .btn:disabled {
            opacity: 0.5;
            cursor: not-allowed;
        }
        
        .result-area {
            background: rgba(255,255,255,0.1);
            backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 25px;
            margin: 20px 0;
            display: none;
        }
        
        .result-area.active { display: block; }
        
        .risk-badge {
            display: inline-block;
            padding: 8px 20px;
            border-radius: 20px;
            font-weight: bold;
            margin: 5px;
        }
        
        .risk-critical { background: var(--critical); }
        .risk-high { background: var(--danger); }
        .risk-medium { background: var(--warning); color: #000; }
        .risk-low { background: var(--success); }
        
        .loading {
            text-align: center;
            padding: 40px;
        }
        
        .loading::after {
            content: '';
            display: inline-block;
            width: 40px;
            height: 40px;
            border: 4px solid var(--light);
            border-top-color: var(--accent);
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin-top: 20px;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
        
        .recent-list {
            list-style: none;
        }
        
        .recent-list li {
            padding: 12px;
            border-bottom: 1px solid rgba(255,255,255,0.1);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .recent-list li:last-child { border-bottom: none; }
        
        @media (max-width: 768px) {
            .input-group { flex-direction: column; }
            .header h1 { font-size: 1.8em; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🛡️ pen-Box-v1</h1>
            <p>Advanced Cybersecurity Threat Detection Dashboard</p>
        </div>
        
        <div class="analyze-form">
            <h2>🔍 Analyze Target IP</h2>
            <div class="input-group">
                <input type="text" id="targetInput" placeholder="Enter IP address or hostname (e.g., 8.8.8.8)">
                <button class="btn" id="analyzeBtn" onclick="startAnalysis()">Analyze</button>
            </div>
        </div>
        
        <div class="result-area" id="resultArea">
            <div id="resultContent"></div>
        </div>
        
        <div class="dashboard-grid">
            <div class="card">
                <h2>📊 Total Analyses</h2>
                <div class="stat-value" id="totalAnalyses">-</div>
                <div class="stat-label">All time analyses</div>
            </div>
            <div class="card">
                <h2>🚫 Blocked IPs</h2>
                <div class="stat-value" id="blockedCount">-</div>
                <div class="stat-label">Currently blocked</div>
            </div>
            <div class="card">
                <h2>⚠️ Active Alerts</h2>
                <div class="stat-value" id="alertCount">-</div>
                <div class="stat-label">Unacknowledged alerts</div>
            </div>
            <div class="card">
                <h2>📈 Today's Analyses</h2>
                <div class="stat-value" id="todayAnalyses">-</div>
                <div class="stat-label">Last 24 hours</div>
            </div>
        </div>
        
        <div class="card">
            <h2>🕐 Recent Analyses</h2>
            <ul class="recent-list" id="recentList">
                <li>Loading...</li>
            </ul>
        </div>
    </div>
    
    <script>
        async function loadStats() {
            try {
                const [statsRes, blockedRes, alertsRes, recentRes] = await Promise.all([
                    fetch('/api/stats'),
                    fetch('/api/blocked'),
                    fetch('/api/alerts'),
                    fetch('/api/recent')
                ]);
                
                const stats = await statsRes.json();
                const blocked = await blockedRes.json();
                const alerts = await alertsRes.json();
                const recent = await recentRes.json();
                
                document.getElementById('totalAnalyses').textContent = stats.total_analyses || 0;
                document.getElementById('blockedCount').textContent = blocked.length || 0;
                document.getElementById('alertCount').textContent = alerts.length || 0;
                document.getElementById('todayAnalyses').textContent = stats.analyses_today || 0;
                
                const list = document.getElementById('recentList');
                if (recent.length > 0) {
                    list.innerHTML = recent.map(r => `
                        <li>
                            <span><strong>${r.target_ip}</strong></span>
                            <span class="risk-badge risk-${r.risk_level}">${r.risk_level.toUpperCase()} ${r.risk_score}</span>
                        </li>
                    `).join('');
                } else {
                    list.innerHTML = '<li>No analyses yet</li>';
                }
            } catch (e) {
                console.error('Stats error:', e);
            }
        }
        
        async function startAnalysis() {
            const target = document.getElementById('targetInput').value.trim();
            if (!target) { alert('Please enter an IP address'); return; }
            
            const btn = document.getElementById('analyzeBtn');
            const resultArea = document.getElementById('resultArea');
            const resultContent = document.getElementById('resultContent');
            
            btn.disabled = true;
            btn.textContent = 'Analyzing...';
            resultArea.classList.add('active');
            resultContent.innerHTML = '<div class="loading">Analyzing target... Please wait</div>';
            
            try {
                const response = await fetch('/api/analyze', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({target})
                });
                
                const data = await response.json();
                
                if (data.success) {
                    resultContent.innerHTML = `
                        <h3 style="margin-bottom:15px;">📋 Analysis Results for ${data.target}</h3>
                        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:15px;">
                            <div style="background:rgba(255,255,255,0.1);padding:15px;border-radius:10px;">
                                <div style="font-size:1.5em;font-weight:bold;">${data.open_ports}</div>
                                <div style="opacity:0.7;">Open Ports</div>
                            </div>
                            <div style="background:rgba(255,255,255,0.1);padding:15px;border-radius:10px;">
                                <div style="font-size:1.5em;font-weight:bold;">${data.vulnerabilities}</div>
                                <div style="opacity:0.7;">Vulnerabilities</div>
                            </div>
                            <div style="background:rgba(255,255,255,0.1);padding:15px;border-radius:10px;">
                                <div class="risk-badge risk-${data.risk_level}" style="font-size:1.2em;">
                                    ${data.risk_level.toUpperCase()}
                                </div>
                                <div style="opacity:0.7;margin-top:5px;">Risk Score: ${data.risk_score}/100</div>
                            </div>
                        </div>
                        <h4 style="margin-top:20px;margin-bottom:10px;">💡 Recommendations</h4>
                        <ul style="list-style:disc;padding-left:20px;">
                            ${data.recommendations.map(r => `<li style="margin:5px 0;">${r}</li>`).join('')}
                        </ul>
                    `;
                } else {
                    resultContent.innerHTML = `<p style="color:#e74c3c;">❌ Analysis failed: ${data.error}</p>`;
                }
            } catch (e) {
                resultContent.innerHTML = `<p style="color:#e74c3c;">❌ Error: ${e.message}</p>`;
            } finally {
                btn.disabled = false;
                btn.textContent = 'Analyze';
            }
        }
        
        document.getElementById('targetInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') startAnalysis();
        });
        
        loadStats();
        setInterval(loadStats, 30000);
    </script>
</body>
</html>"""
    
    def start_thread(self):
        """Start web app in a thread"""
        if not self.config.webapp_enabled:
            return False
        
        app = self.create_app()
        if not app:
            return False
        
        def run():
            try:
                app.run(
                    host=self.config.webapp_host,
                    port=self.config.webapp_port,
                    debug=False,
                    use_reloader=False
                )
            except Exception as e:
                logger.error(f"Web app error: {e}")
        
        thread = threading.Thread(target=run, daemon=True)
        thread.start()
        logger.info(f"Web app started on http://{self.config.webapp_host}:{self.config.webapp_port}")
        return True

# ============================================================================
# ALERT MANAGER
# ============================================================================
class AlertManager:
    """Manages alerts across all platforms"""
    
    def __init__(self, config: Config, db: DatabaseManager):
        self.config = config
        self.db = db
        self.platforms = []
    
    def register_platform(self, platform: PlatformIntegration):
        """Register a platform for alerts"""
        self.platforms.append(platform)
    
    def broadcast_alert(self, message: str, severity: str = "info", target_ip: str = None):
        """Broadcast alert to all registered platforms"""
        # Create database alert
        if target_ip:
            self.db.create_alert(
                alert_type="broadcast",
                severity=severity,
                title=f"Alert: {target_ip}",
                description=message,
                target_ip=target_ip
            )
        
        # Send to all platforms
        results = {}
        for platform in self.platforms:
            if platform.running:
                try:
                    success = platform.send_alert(message, severity)
                    results[platform.platform_name] = success
                except Exception as e:
                    logger.error(f"Alert broadcast error on {platform.platform_name}: {e}")
                    results[platform.platform_name] = False
        
        return results

# ============================================================================
# CONFIGURATION MANAGER
# ============================================================================
class ConfigManager:
    """Manage configuration settings"""
    
    @staticmethod
    def load_config() -> Config:
        """Load configuration from file"""
        config = Config()
        
        try:
            if os.path.exists(CONFIG_FILE):
                with open(CONFIG_FILE, 'r') as f:
                    data = json.load(f)
                    
                    # Discord
                    discord_data = data.get('discord', {})
                    config.discord_enabled = discord_data.get('enabled', False)
                    config.discord_token = discord_data.get('token', '')
                    config.discord_channel_id = discord_data.get('channel_id', '')
                    config.discord_admin_role = discord_data.get('admin_role', 'Admin')
                    
                    # Telegram
                    telegram_data = data.get('telegram', {})
                    config.telegram_enabled = telegram_data.get('enabled', False)
                    config.telegram_token = telegram_data.get('token', '')
                    config.telegram_chat_id = telegram_data.get('chat_id', '')
                    
                    # Slack
                    slack_data = data.get('slack', {})
                    config.slack_enabled = slack_data.get('enabled', False)
                    config.slack_token = slack_data.get('token', '')
                    config.slack_channel = slack_data.get('channel', '#security-alerts')
                    
                    # Google Chat
                    google_data = data.get('google_chat', {})
                    config.google_chat_enabled = google_data.get('enabled', False)
                    config.google_chat_credentials = google_data.get('credentials', '')
                    config.google_chat_space_id = google_data.get('space_id', '')
                    
                    # Web App
                    webapp_data = data.get('webapp', {})
                    config.webapp_enabled = webapp_data.get('enabled', False)
                    config.webapp_port = webapp_data.get('port', 8080)
                    config.webapp_host = webapp_data.get('host', '0.0.0.0')
                    
                    # Analysis settings
                    config.scan_timeout = data.get('scan_timeout', 30)
                    config.max_threads = data.get('max_threads', 100)
                    config.auto_block_threshold = data.get('auto_block_threshold', 70)
                    config.monitoring_duration = data.get('monitoring_duration', 60)
                    config.report_format = data.get('report_format', 'both')
                    config.generate_graphics = data.get('generate_graphics', True)
                    
                    # API Keys
                    api_keys = data.get('api_keys', {})
                    config.abuseipdb_api_key = api_keys.get('abuseipdb', '')
                    config.virustotal_api_key = api_keys.get('virustotal', '')
                    config.shodan_api_key = api_keys.get('shodan', '')
                    
                    logger.info("Configuration loaded")
        except Exception as e:
            logger.error(f"Failed to load config: {e}")
        
        return config
    
    @staticmethod
    def save_config(config: Config) -> bool:
        """Save configuration to file"""
        try:
            data = {
                "discord": {
                    "enabled": config.discord_enabled,
                    "token": config.discord_token,
                    "channel_id": config.discord_channel_id,
                    "admin_role": config.discord_admin_role
                },
                "telegram": {
                    "enabled": config.telegram_enabled,
                    "token": config.telegram_token,
                    "chat_id": config.telegram_chat_id
                },
                "slack": {
                    "enabled": config.slack_enabled,
                    "token": config.slack_token,
                    "channel": config.slack_channel
                },
                "google_chat": {
                    "enabled": config.google_chat_enabled,
                    "credentials": config.google_chat_credentials,
                    "space_id": config.google_chat_space_id
                },
                "webapp": {
                    "enabled": config.webapp_enabled,
                    "port": config.webapp_port,
                    "host": config.webapp_host
                },
                "scan_timeout": config.scan_timeout,
                "max_threads": config.max_threads,
                "auto_block_threshold": config.auto_block_threshold,
                "monitoring_duration": config.monitoring_duration,
                "report_format": config.report_format,
                "generate_graphics": config.generate_graphics,
                "api_keys": {
                    "abuseipdb": config.abuseipdb_api_key,
                    "virustotal": config.virustotal_api_key,
                    "shodan": config.shodan_api_key
                }
            }
            
            with open(CONFIG_FILE, 'w') as f:
                json.dump(data, f, indent=4)
            
            logger.info("Configuration saved")
            return True
        except Exception as e:
            logger.error(f"Failed to save config: {e}")
            return False

# ============================================================================
# MAIN APPLICATION
# ============================================================================
class PenBoxApp:
    """Main application for pen-Box-v1"""
    
    def __init__(self):
        self.config = ConfigManager.load_config()
        self.engine = IPAnalysisEngine(self.config)
        self.alert_manager = AlertManager(self.config, self.engine.db)
        
        # Initialize platform integrations
        self.discord_bot = DiscordBot(self.config, self.engine)
        self.telegram_bot = TelegramBot(self.config, self.engine)
        self.slack_bot = SlackBot(self.config, self.engine)
        self.google_chat_bot = GoogleChatBot(self.config, self.engine)
        self.web_app = WebApp(self.config, self.engine)
        
        # Register platforms with alert manager
        self.alert_manager.register_platform(self.discord_bot)
        self.alert_manager.register_platform(self.telegram_bot)
        self.alert_manager.register_platform(self.slack_bot)
        self.alert_manager.register_platform(self.google_chat_bot)
        
        self.running = True
    
    def print_banner(self):
        """Print application banner"""
        banner = f"""
{Colors.DARK_BLUE}╔══════════════════════════════════════════════════════════════════════════╗
║{Colors.SKY_BLUE}                                                                          {Colors.DARK_BLUE}║
║{Colors.LIGHT_BLUE}  ██████╗ ███████╗███╗   ██╗   ██████╗  ██████╗ ██╗  ██╗    ██╗          {Colors.DARK_BLUE}║
║{Colors.LIGHT_BLUE}  ██╔══██╗██╔════╝████╗  ██║   ██╔══██╗██╔═══██╗╚██╗██╔╝   ███║          {Colors.DARK_BLUE}║
║{Colors.LIGHT_BLUE}  ██████╔╝█████╗  ██╔██╗ ██║   ██████╔╝██║   ██║ ╚███╔╝    ╚██║          {Colors.DARK_BLUE}║
║{Colors.LIGHT_BLUE}  ██╔═══╝ ██╔══╝  ██║╚██╗██║   ██╔══██╗██║   ██║ ██╔██╗     ██║          {Colors.DARK_BLUE}║
║{Colors.LIGHT_BLUE}  ██║     ███████╗██║ ╚████║   ██████╔╝╚██████╔╝██╔╝ ██╗   ██║          {Colors.DARK_BLUE}║
║{Colors.LIGHT_BLUE}  ╚═╝     ╚══════╝╚═╝  ╚═══╝   ╚═════╝  ╚═════╝ ╚═╝  ╚═╝   ╚═╝          {Colors.DARK_BLUE}║
║{Colors.SKY_BLUE}                                                                          {Colors.DARK_BLUE}║
║{Colors.CYAN}           Advanced Cybersecurity Threat Detection & Analysis Tool        {Colors.DARK_BLUE}║
║{Colors.CYAN}           Version: {APP_VERSION} | Blue Theme Edition                              {Colors.DARK_BLUE}║
║{Colors.SKY_BLUE}                                                                          {Colors.DARK_BLUE}║
╠══════════════════════════════════════════════════════════════════════════╣
║{Colors.GREEN}  🔍 ANALYSIS COMMANDS                                                    {Colors.DARK_BLUE}║
║{Colors.WHITE}  analyze <ip>        - Complete IP analysis with report generation       {Colors.DARK_BLUE}║
║{Colors.WHITE}  quick <ip>          - Quick port scan                                   {Colors.DARK_BLUE}║
║{Colors.WHITE}  full <ip>           - Full port scan (1-65535)                          {Colors.DARK_BLUE}║
║{Colors.WHITE}  vulns <ip>          - Vulnerability assessment                          {Colors.DARK_BLUE}║
║{Colors.WHITE}  stats <ip>          - Generate statistical graphics                     {Colors.DARK_BLUE}║
╠══════════════════════════════════════════════════════════════════════════╣
║{Colors.YELLOW}  🛡️ MANAGEMENT COMMANDS                                                  {Colors.DARK_BLUE}║
║{Colors.WHITE}  block <ip> [reason] - Block an IP address                               {Colors.DARK_BLUE}║
║{Colors.WHITE}  unblock <ip>        - Unblock an IP address                             {Colors.DARK_BLUE}║
║{Colors.WHITE}  blocked             - List blocked IPs                                  {Colors.DARK_BLUE}║
║{Colors.WHITE}  alerts              - View recent alerts                                {Colors.DARK_BLUE}║
║{Colors.WHITE}  list                - List recent analyses                             {Colors.DARK_BLUE}║
║{Colors.WHITE}  status              - System status                                     {Colors.DARK_BLUE}║
║{Colors.WHITE}  config              - Configure platforms and settings                  {Colors.DARK_BLUE}║
║{Colors.WHITE}  help                - Show this help                                    {Colors.DARK_BLUE}║
║{Colors.WHITE}  exit                - Exit application                                  {Colors.DARK_BLUE}║
╚══════════════════════════════════════════════════════════════════════════╝{Colors.RESET}
        """
        print(banner)
    
    def setup_configuration(self):
        """Interactive configuration setup"""
        print(f"\n{Colors.CYAN}{'='*60}{Colors.RESET}")
        print(f"{Colors.CYAN}pen-Box-v1 Configuration{Colors.RESET}")
        print(f"{Colors.CYAN}{'='*60}{Colors.RESET}")
        
        # Discord
        print(f"\n{Colors.LIGHT_BLUE}📱 Discord Configuration:{Colors.RESET}")
        setup_discord = input(f"{Colors.YELLOW}Enable Discord bot? (y/n): {Colors.RESET}").strip().lower()
        if setup_discord == 'y':
            self.config.discord_enabled = True
            self.config.discord_token = input(f"{Colors.YELLOW}Discord bot token: {Colors.RESET}").strip()
            self.config.discord_channel_id = input(f"{Colors.YELLOW}Channel ID (optional): {Colors.RESET}").strip()
        
        # Telegram
        print(f"\n{Colors.LIGHT_BLUE}📱 Telegram Configuration:{Colors.RESET}")
        setup_telegram = input(f"{Colors.YELLOW}Enable Telegram bot? (y/n): {Colors.RESET}").strip().lower()
        if setup_telegram == 'y':
            self.config.telegram_enabled = True
            self.config.telegram_token = input(f"{Colors.YELLOW}Telegram bot token: {Colors.RESET}").strip()
            self.config.telegram_chat_id = input(f"{Colors.YELLOW}Chat ID: {Colors.RESET}").strip()
        
        # Slack
        print(f"\n{Colors.LIGHT_BLUE}📱 Slack Configuration:{Colors.RESET}")
        setup_slack = input(f"{Colors.YELLOW}Enable Slack bot? (y/n): {Colors.RESET}").strip().lower()
        if setup_slack == 'y':
            self.config.slack_enabled = True
            self.config.slack_token = input(f"{Colors.YELLOW}Slack bot token: {Colors.RESET}").strip()
            self.config.slack_channel = input(f"{Colors.YELLOW}Channel (default: #security-alerts): {Colors.RESET}").strip() or "#security-alerts"
        
        # Google Chat
        print(f"\n{Colors.LIGHT_BLUE}📱 Google Chat Configuration:{Colors.RESET}")
        setup_google = input(f"{Colors.YELLOW}Enable Google Chat? (y/n): {Colors.RESET}").strip().lower()
        if setup_google == 'y':
            self.config.google_chat_enabled = True
            self.config.google_chat_credentials = input(f"{Colors.YELLOW}Service account JSON path: {Colors.RESET}").strip()
            self.config.google_chat_space_id = input(f"{Colors.YELLOW}Space ID: {Colors.RESET}").strip()
        
        # Web App
        print(f"\n{Colors.LIGHT_BLUE}🌐 Web App Configuration:{Colors.RESET}")
        setup_webapp = input(f"{Colors.YELLOW}Enable Web App? (y/n): {Colors.RESET}").strip().lower()
        if setup_webapp == 'y':
            self.config.webapp_enabled = True
            port = input(f"{Colors.YELLOW}Port (default: 8080): {Colors.RESET}").strip()
            self.config.webapp_port = int(port) if port.isdigit() else 8080
        
        # API Keys
        print(f"\n{Colors.LIGHT_BLUE}🔑 Threat Intelligence API Keys (optional):{Colors.RESET}")
        self.config.abuseipdb_api_key = input(f"{Colors.YELLOW}AbuseIPDB API key (Enter to skip): {Colors.RESET}").strip()
        self.config.virustotal_api_key = input(f"{Colors.YELLOW}VirusTotal API key (Enter to skip): {Colors.RESET}").strip()
        
        # Report settings
        print(f"\n{Colors.LIGHT_BLUE}📊 Report Configuration:{Colors.RESET}")
        print("1. PDF only")
        print("2. HTML only")
        print("3. Both PDF and HTML")
        
        choice = input(f"{Colors.YELLOW}Choose report format (1-3) [3]: {Colors.RESET}").strip() or "3"
        if choice == "1":
            self.config.report_format = "pdf"
        elif choice == "2":
            self.config.report_format = "html"
        else:
            self.config.report_format = "both"
        
        ConfigManager.save_config(self.config)
        print(f"{Colors.GREEN}✅ Configuration saved!{Colors.RESET}")
    
    def start_platforms(self):
        """Start all enabled platforms"""
        print(f"\n{Colors.CYAN}Starting platform integrations...{Colors.RESET}")
        
        if self.config.discord_enabled and self.config.discord_token:
            if DISCORD_AVAILABLE:
                if self.discord_bot.start_thread():
                    print(f"  {Colors.GREEN}✅ Discord bot started{Colors.RESET}")
                else:
                    print(f"  {Colors.RED}❌ Discord bot failed to start{Colors.RESET}")
            else:
                print(f"  {Colors.YELLOW}⚠️ Discord.py not installed{Colors.RESET}")
        
        if self.config.telegram_enabled and self.config.telegram_token:
            if TELEGRAM_AVAILABLE:
                if self.telegram_bot.start_thread():
                    print(f"  {Colors.GREEN}✅ Telegram bot started{Colors.RESET}")
                else:
                    print(f"  {Colors.RED}❌ Telegram bot failed to start{Colors.RESET}")
            else:
                print(f"  {Colors.YELLOW}⚠️ python-telegram-bot not installed{Colors.RESET}")
        
        if self.config.slack_enabled and self.config.slack_token:
            if SLACK_AVAILABLE:
                if self.slack_bot.start():
                    print(f"  {Colors.GREEN}✅ Slack bot started{Colors.RESET}")
                else:
                    print(f"  {Colors.RED}❌ Slack bot failed to start{Colors.RESET}")
            else:
                print(f"  {Colors.YELLOW}⚠️ slack-sdk not installed{Colors.RESET}")
        
        if self.config.google_chat_enabled and self.config.google_chat_credentials:
            if GOOGLE_CHAT_AVAILABLE:
                if self.google_chat_bot.start():
                    print(f"  {Colors.GREEN}✅ Google Chat started{Colors.RESET}")
                else:
                    print(f"  {Colors.RED}❌ Google Chat failed to start{Colors.RESET}")
            else:
                print(f"  {Colors.YELLOW}⚠️ Google Chat SDK not installed{Colors.RESET}")
        
        if self.config.webapp_enabled:
            if FLASK_AVAILABLE:
                if self.web_app.start_thread():
                    print(f"  {Colors.GREEN}✅ Web App started on http://{self.config.webapp_host}:{self.config.webapp_port}{Colors.RESET}")
                else:
                    print(f"  {Colors.RED}❌ Web App failed to start{Colors.RESET}")
            else:
                print(f"  {Colors.YELLOW}⚠️ Flask not installed{Colors.RESET}")
    
    def process_command(self, command: str):
        """Process CLI command"""
        if not command.strip():
            return
        
        parts = command.strip().split()
        cmd = parts[0].lower()
        args = parts[1:]
        
        if cmd == 'help':
            self.print_banner()
        
        elif cmd == 'analyze' and len(args) >= 1:
            target = args[0]
            print(f"\n{Colors.LIGHT_BLUE}🔍 Analyzing {Colors.WHITE}{target}{Colors.LIGHT_BLUE}...{Colors.RESET}")
            
            result, reports = self.engine.analyze_ip(target, generate_report=True)
            
            if result.success:
                self.print_analysis_result(result)
                
                if reports:
                    print(f"\n{Colors.GREEN}📄 Reports generated:{Colors.RESET}")
                    for report_type, report_path in reports.items():
                        print(f"  • {report_type.upper()}: {report_path}")
                
                # Broadcast alert if critical
                if result.risk_level in ["critical", "high"]:
                    self.alert_manager.broadcast_alert(
                        f"Target: {target}\nRisk: {result.risk_level.upper()} ({result.risk_score}/100)\n"
                        f"Open Ports: {len(result.open_ports)}\nVulnerabilities: {len(result.vulnerabilities)}",
                        severity=result.risk_level,
                        target_ip=target
                    )
            else:
                print(f"{Colors.RED}❌ Analysis failed: {result.error}{Colors.RESET}")
        
        elif cmd == 'quick' and len(args) >= 1:
            target = args[0]
            print(f"\n{Colors.LIGHT_BLUE}⚡ Quick scanning {Colors.WHITE}{target}{Colors.LIGHT_BLUE}...{Colors.RESET}")
            
            result, _ = self.engine.analyze_ip(target, scan_type="quick", generate_report=False)
            
            if result.success:
                self.print_analysis_result(result)
            else:
                print(f"{Colors.RED}❌ Scan failed: {result.error}{Colors.RESET}")
        
        elif cmd == 'full' and len(args) >= 1:
            target = args[0]
            print(f"\n{Colors.LIGHT_BLUE}🔍 Full scanning {Colors.WHITE}{target}{Colors.LIGHT_BLUE}... This may take a while.{Colors.RESET}")
            
            result, reports = self.engine.analyze_ip(target, scan_type="full", generate_report=True)
            
            if result.success:
                self.print_analysis_result(result)
                if reports:
                    print(f"\n{Colors.GREEN}📄 Reports generated:{Colors.RESET}")
                    for report_type, report_path in reports.items():
                        print(f"  • {report_type.upper()}: {report_path}")
            else:
                print(f"{Colors.RED}❌ Scan failed: {result.error}{Colors.RESET}")
        
        elif cmd == 'vulns' and len(args) >= 1:
            target = args[0]
            print(f"\n{Colors.LIGHT_BLUE}🔍 Scanning vulnerabilities on {Colors.WHITE}{target}{Colors.LIGHT_BLUE}...{Colors.RESET}")
            
            result, _ = self.engine.analyze_ip(target, scan_type="quick", generate_report=False)
            
            if result.success:
                if result.vulnerabilities:
                    print(f"\n{Colors.RED}⚠️ Found {len(result.vulnerabilities)} vulnerabilities:{Colors.RESET}")
                    for vuln in result.vulnerabilities:
                        severity = vuln.get('severity', 'unknown')
                        color = Colors.RED if severity == 'critical' else Colors.YELLOW if severity == 'high' else Colors.CYAN
                        print(f"  {color}[{severity.upper()}]{Colors.RESET} {vuln.get('name', 'Unknown')}")
                        print(f"    Port: {vuln.get('port', 'N/A')} | CVSS: {vuln.get('cvss_score', 0)}")
                        print(f"    {vuln.get('description', '')[:100]}")
                else:
                    print(f"{Colors.GREEN}✅ No vulnerabilities found{Colors.RESET}")
            else:
                print(f"{Colors.RED}❌ Scan failed: {result.error}{Colors.RESET}")
        
        elif cmd == 'stats' and len(args) >= 1:
            target = args[0]
            print(f"\n{Colors.LIGHT_BLUE}📊 Generating statistics for {Colors.WHITE}{target}{Colors.LIGHT_BLUE}...{Colors.RESET}")
            
            analyses = self.engine.db.get_analysis_by_ip(target)
            if not analyses:
                print(f"{Colors.RED}❌ No analysis found for {target}. Run 'analyze {target}' first.{Colors.RESET}")
                return
            
            latest = analyses[0]
            try:
                analysis_data = json.loads(latest['analysis_result'])
                result = IPAnalysisResult(**analysis_data)
                graphics = self.engine.report_gen.graphics_gen.generate_comprehensive_statistics(result)
                
                if graphics:
                    print(f"{Colors.GREEN}✅ Statistics generated:{Colors.RESET}")
                    for graphic_type, graphic_path in graphics.items():
                        print(f"  • {graphic_type}: {graphic_path}")
                else:
                    print(f"{Colors.RED}❌ Could not generate statistics{Colors.RESET}")
            except Exception as e:
                print(f"{Colors.RED}❌ Error: {str(e)}{Colors.RESET}")
        
        elif cmd == 'block' and len(args) >= 1:
            ip = args[0]
            reason = ' '.join(args[1:]) if len(args) > 1 else "Manual block"
            
            try:
                ipaddress.ip_address(ip)
                success = self.engine.db.block_ip(ip, reason, "cli")
                if success:
                    print(f"{Colors.GREEN}✅ IP {ip} blocked successfully{Colors.RESET}")
                else:
                    print(f"{Colors.RED}❌ Failed to block IP {ip}{Colors.RESET}")
            except ValueError:
                print(f"{Colors.RED}❌ Invalid IP address: {ip}{Colors.RESET}")
        
        elif cmd == 'unblock' and len(args) >= 1:
            ip = args[0]
            success = self.engine.db.unblock_ip(ip)
            if success:
                print(f"{Colors.GREEN}✅ IP {ip} unblocked successfully{Colors.RESET}")
            else:
                print(f"{Colors.RED}❌ Failed to unblock IP {ip}{Colors.RESET}")
        
        elif cmd == 'blocked':
            blocked = self.engine.db.get_blocked_ips(active_only=True)
            if not blocked:
                print(f"{Colors.GREEN}✅ No IPs are currently blocked.{Colors.RESET}")
            else:
                print(f"\n{Colors.RED}🚫 Blocked IPs ({len(blocked)}):{Colors.RESET}")
                print(f"{Colors.CYAN}{'='*60}{Colors.RESET}")
                for ip_data in blocked:
                    print(f"{Colors.WHITE}{ip_data['ip_address']}{Colors.RESET} - {ip_data.get('reason', 'N/A')}")
        
        elif cmd == 'alerts':
            alerts = self.engine.db.get_alerts(unacknowledged_only=True, limit=20)
            if not alerts:
                print(f"{Colors.GREEN}✅ No unacknowledged alerts.{Colors.RESET}")
            else:
                print(f"\n{Colors.YELLOW}⚠️ Unacknowledged Alerts ({len(alerts)}):{Colors.RESET}")
                print(f"{Colors.CYAN}{'='*60}{Colors.RESET}")
                for alert in alerts:
                    severity = alert.get('severity', 'info')
                    color = Colors.RED if severity == 'critical' else Colors.YELLOW if severity == 'high' else Colors.CYAN
                    print(f"{color}[{severity.upper()}]{Colors.RESET} {alert.get('title', 'Alert')}")
                    print(f"  {alert.get('description', '')[:100]}")
        
        elif cmd == 'list':
            analyses = self.engine.db.get_recent_analyses(10)
            if not analyses:
                print(f"{Colors.YELLOW}No analyses available{Colors.RESET}")
                return
            
            print(f"\n{Colors.CYAN}📋 Recent Analyses:{Colors.RESET}")
            print(f"{Colors.CYAN}{'='*60}{Colors.RESET}")
            
            for analysis in analyses:
                risk_color = Colors.RED if analysis.get('risk_level') in ['critical', 'high'] else Colors.GREEN
                print(f"{Colors.WHITE}{analysis['target_ip']}{Colors.RESET} - {analysis['timestamp'][:16]} "
                      f"| {risk_color}{analysis.get('risk_level', 'unknown').upper()}{Colors.RESET} "
                      f"({analysis.get('risk_score', 0)}/100)")
        
        elif cmd == 'status':
            stats = self.engine.db.get_analysis_statistics()
            blocked = len(self.engine.db.get_blocked_ips(active_only=True))
            
            print(f"\n{Colors.CYAN}🛡️ pen-Box-v1 Status:{Colors.RESET}")
            print(f"{Colors.CYAN}{'='*60}{Colors.RESET}")
            print(f"Version: {APP_VERSION}")
            print(f"System: Online")
            print(f"Database: {DATABASE_FILE}")
            print(f"Reports Directory: {REPORT_DIR}")
            print(f"\nTotal Analyses: {stats.get('total_analyses', 0)}")
            print(f"Blocked IPs: {blocked}")
            print(f"Analyses Today: {stats.get('analyses_today', 0)}")
            print(f"\nPlatforms:")
            print(f"  Discord: {'Enabled' if self.config.discord_enabled else 'Disabled'}")
            print(f"  Telegram: {'Enabled' if self.config.telegram_enabled else 'Disabled'}")
            print(f"  Slack: {'Enabled' if self.config.slack_enabled else 'Disabled'}")
            print(f"  Google Chat: {'Enabled' if self.config.google_chat_enabled else 'Disabled'}")
            print(f"  Web App: {'Enabled' if self.config.webapp_enabled else 'Disabled'}")
        
        elif cmd == 'config':
            self.setup_configuration()
        
        elif cmd == 'exit':
            self.running = False
            print(f"\n{Colors.YELLOW}Thank you for using pen-Box-v1!{Colors.RESET}")
        
        else:
            print(f"{Colors.RED}Unknown command: {cmd}{Colors.RESET}")
            print(f"{Colors.YELLOW}Type 'help' for available commands{Colors.RESET}")
    
    def print_analysis_result(self, result: IPAnalysisResult):
        """Print analysis result to terminal"""
        print(f"\n{Colors.CYAN}{'='*60}{Colors.RESET}")
        print(f"{Colors.LIGHT_BLUE}🛡️ pen-Box-v1 Analysis: {Colors.WHITE}{result.target_ip}{Colors.RESET}")
        print(f"{Colors.CYAN}{'='*60}{Colors.RESET}")
        print(f"Time: {result.timestamp[:19]}")
        print(f"Duration: {result.duration:.2f}s")
        
        # Ping
        ping = result.ping_result
        ping_status = "Online" if ping.get('success') else "Offline"
        ping_color = Colors.GREEN if ping.get('success') else Colors.RED
        print(f"\n📡 PING: {ping_color}{ping_status}{Colors.RESET}")
        if ping.get('avg_rtt'):
            print(f"  • Avg RTT: {ping.get('avg_rtt')}ms")
            print(f"  • Packet Loss: {ping.get('packet_loss', 0)}%")
        
        # Location
        geo = result.geolocation_result
        if geo.get('success'):
            print(f"\n🌍 LOCATION:")
            print(f"  • Country: {geo.get('country', 'Unknown')}")
            print(f"  • City: {geo.get('city', 'Unknown')}")
            print(f"  • ISP: {geo.get('isp', 'Unknown')}")
        
        # Ports
        ports = result.open_ports
        print(f"\n🔌 OPEN PORTS: {len(ports)}")
        if ports:
            for port_info in ports[:15]:
                port = port_info.get('port', '')
                service = port_info.get('service', 'unknown')
                risk = port_info.get('risk_level', 'low')
                risk_color = Colors.RED if risk == 'critical' else Colors.YELLOW if risk == 'high' else Colors.GREEN
                print(f"  • Port {port} - {service} [{risk_color}{risk.upper()}{Colors.RESET}]")
        
        # Vulnerabilities
        vulns = result.vulnerabilities
        if vulns:
            print(f"\n⚠️ VULNERABILITIES: {len(vulns)}")
            for vuln in vulns[:10]:
                severity = vuln.get('severity', 'unknown')
                color = Colors.RED if severity == 'critical' else Colors.YELLOW if severity == 'high' else Colors.CYAN
                print(f"  {color}[{severity.upper()}]{Colors.RESET} {vuln.get('name', 'Unknown')}")
        
        # Security
        security = result.security_status
        print(f"\n🔒 SECURITY ASSESSMENT:")
        risk_color = Colors.RED if result.risk_level in ['critical', 'high'] else Colors.GREEN
        print(f"  • Risk Level: {risk_color}{result.risk_level.upper()}{Colors.RESET}")
        print(f"  • Risk Score: {result.risk_score}/100")
        
        # Threat Intel
        intel = result.threat_intel
        if intel:
            print(f"\n🕵️ THREAT INTELLIGENCE:")
            print(f"  • Reputation: {intel.get('reputation_score', 50)}/100")
            print(f"  • Malicious: {'Yes' if intel.get('is_malicious') else 'No'}")
            print(f"  • TOR Exit: {'Yes' if intel.get('is_tor_exit') else 'No'}")
        
        # Recommendations
        if result.recommendations:
            print(f"\n💡 RECOMMENDATIONS:")
            for rec in result.recommendations:
                print(f"  • {rec}")
        
        print(f"\n{Colors.GREEN}✅ Analysis completed successfully{Colors.RESET}")
    
    def run(self):
        """Main application loop"""
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_banner()
        
        if not os.path.exists(CONFIG_FILE):
            print(f"{Colors.YELLOW}First time setup...{Colors.RESET}")
            self.setup_configuration()
        
        self.start_platforms()
        
        print(f"\n{Colors.CYAN}Type 'help' for available commands{Colors.RESET}\n")
        
        while self.running:
            try:
                prompt = f"{Colors.SKY_BLUE}[pen-box]{Colors.RESET} "
                command = input(prompt).strip()
                self.process_command(command)
            
            except KeyboardInterrupt:
                print(f"\n{Colors.YELLOW}Exiting...{Colors.RESET}")
                self.running = False
            
            except Exception as e:
                print(f"{Colors.RED}Error: {str(e)}{Colors.RESET}")
                logger.error(f"Command error: {e}")
        
        # Cleanup
        self.discord_bot.stop()
        self.telegram_bot.stop()
        self.slack_bot.stop()
        self.google_chat_bot.stop()
        self.engine.db.close()
        print(f"\n{Colors.GREEN}pen-Box-v1 shutdown complete.{Colors.RESET}")

# ============================================================================
# MAIN ENTRY POINT
# ============================================================================
def main():
    """Main entry point for pen-Box-v1"""
    try:
        print(f"{Colors.LIGHT_BLUE}Starting pen-Box-v1 v{APP_VERSION}...{Colors.RESET}")
        
        if sys.version_info < (3, 7):
            print("Python 3.7 or higher is required")
            sys.exit(1)
        
        app = PenBoxApp()
        app.run()
    
    except KeyboardInterrupt:
        print("\nGoodbye!")
    except Exception as e:
        print(f"\nFatal error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
