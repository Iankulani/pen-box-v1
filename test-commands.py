#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║  pen-Box-v1 Test Commands Suite                                              ║
║  Comprehensive test script for all pen-Box-v1 functionality                  ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import os
import sys
import json
import time
import subprocess
import unittest
from datetime import datetime
from unittest.mock import Mock, patch, MagicMock

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import pen-Box modules (with error handling)
try:
    from pen_box_v1 import (
        DatabaseManager, ThreatIntelEngine, GraphicsGenerator,
        ReportGenerator, IPAnalysisEngine, Config, ThreatIntel,
        IPAnalysisResult, ScanConfiguration, ScanType, ThreatLevel,
        RiskCategory, APP_NAME, APP_VERSION
    )
    PENBOX_AVAILABLE = True
except ImportError as e:
    PENBOX_AVAILABLE = False
    print(f"⚠️ Could not import pen_box_v1: {e}")
    print("⚠️ Run this script from the same directory as pen_box_v1.py")


class TestDatabaseManager(unittest.TestCase):
    """Test DatabaseManager functionality"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test database"""
        cls.test_db_path = "test_penbox.db"
        if os.path.exists(cls.test_db_path):
            os.remove(cls.test_db_path)
        cls.db = DatabaseManager(cls.test_db_path)
    
    @classmethod
    def tearDownClass(cls):
        """Clean up test database"""
        cls.db.close()
        if os.path.exists(cls.test_db_path):
            os.remove(cls.test_db_path)
    
    def test_database_initialization(self):
        """Test database tables are created"""
        self.assertIsNotNone(self.db.conn)
        self.assertIsNotNone(self.db.cursor)
        
        # Check tables exist
        self.db.cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        )
        tables = [row[0] for row in self.db.cursor.fetchall()]
        
        expected_tables = [
            'ip_analysis', 'blocked_ips', 'vulnerabilities',
            'threat_intel', 'platform_commands', 'alerts',
            'scan_schedules', 'user_preferences'
        ]
        for table in expected_tables:
            self.assertIn(table, tables, f"Table {table} not created")
    
    def test_save_and_get_analysis(self):
        """Test saving and retrieving IP analysis"""
        test_ip = "192.168.1.100"
        test_result = {
            "risk_score": 45,
            "risk_level": "medium",
            "open_ports": [22, 80, 443],
            "success": True
        }
        
        success = self.db.save_analysis(
            target_ip=test_ip,
            analysis_result=test_result,
            report_path="/tmp/report.pdf",
            graphics_path="/tmp/graphics.png",
            source="test",
            scan_type="quick",
            duration=12.5
        )
        self.assertTrue(success)
        
        # Retrieve
        analyses = self.db.get_analysis_by_ip(test_ip)
        self.assertGreater(len(analyses), 0)
        
        # Verify content
        saved = analyses[0]
        self.assertEqual(saved['target_ip'], test_ip)
        saved_result = json.loads(saved['analysis_result'])
        self.assertEqual(saved_result['risk_score'], 45)
    
    def test_block_and_unblock_ip(self):
        """Test IP blocking functionality"""
        test_ip = "10.0.0.50"
        
        # Block
        success = self.db.block_ip(
            ip=test_ip,
            reason="Test blocking",
            blocked_by="test_user",
            analysis={"risk_score": 85}
        )
        self.assertTrue(success)
        
        # Verify blocked
        self.assertTrue(self.db.is_ip_blocked(test_ip))
        
        # Get blocked list
        blocked = self.db.get_blocked_ips()
        self.assertGreater(len(blocked), 0)
        
        # Unblock
        success = self.db.unblock_ip(test_ip)
        self.assertTrue(success)
        
        # Verify unblocked
        self.assertFalse(self.db.is_ip_blocked(test_ip))
    
    def test_save_and_get_vulnerability(self):
        """Test vulnerability storage"""
        test_ip = "192.168.1.200"
        test_vuln = {
            "id": "TEST-001",
            "name": "Test Vulnerability",
            "description": "A test vulnerability",
            "severity": "high",
            "category": "network",
            "cve_id": "CVE-2024-0001",
            "cvss_score": 8.5,
            "port": 445,
            "service": "SMB",
            "remediation": "Apply patch"
        }
        
        success = self.db.save_vulnerability(test_ip, test_vuln)
        self.assertTrue(success)
        
        vulns = self.db.get_vulnerabilities(target_ip=test_ip)
        self.assertGreater(len(vulns), 0)
        self.assertEqual(vulns[0]['name'], "Test Vulnerability")
        self.assertEqual(vulns[0]['cve_id'], "CVE-2024-0001")
    
    def test_save_and_get_threat_intel(self):
        """Test threat intelligence storage"""
        intel = ThreatIntel(
            ip="1.2.3.4",
            reputation_score=25,
            is_malicious=True,
            is_tor_exit=False,
            is_vpn=False,
            is_proxy=False,
            is_datacenter=False,
            blacklists=["test_list"],
            malware_families=["test_malware"]
        )
        
        success = self.db.save_threat_intel(intel)
        self.assertTrue(success)
        
        retrieved = self.db.get_threat_intel("1.2.3.4")
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved['reputation_score'], 25)
        self.assertTrue(retrieved['is_malicious'])
    
    def test_alerts(self):
        """Test alert creation and acknowledgment"""
        success = self.db.create_alert(
            alert_type="test_alert",
            severity="high",
            title="Test Alert",
            description="This is a test alert",
            target_ip="192.168.1.1"
        )
        self.assertTrue(success)
        
        alerts = self.db.get_alerts()
        self.assertGreater(len(alerts), 0)
        
        # Find our alert
        test_alert = None
        for alert in alerts:
            if alert['title'] == "Test Alert":
                test_alert = alert
                break
        
        self.assertIsNotNone(test_alert)
        
        # Acknowledge
        success = self.db.acknowledge_alert(test_alert['id'], "test_user")
        self.assertTrue(success)
    
    def test_statistics(self):
        """Test getting analysis statistics"""
        stats = self.db.get_analysis_statistics()
        self.assertIsInstance(stats, dict)
        self.assertIn("total_analyses", stats)


class TestThreatIntelEngine(unittest.TestCase):
    """Test ThreatIntelEngine functionality"""
    
    def setUp(self):
        """Set up test environment"""
        self.test_db_path = "test_threat_intel.db"
        if os.path.exists(self.test_db_path):
            os.remove(self.test_db_path)
        self.db = DatabaseManager(self.test_db_path)
        self.config = Config()
        self.engine = ThreatIntelEngine(self.config, self.db)
    
    def tearDown(self):
        """Clean up"""
        self.db.close()
        if os.path.exists(self.test_db_path):
            os.remove(self.test_db_path)
    
    def test_local_malicious_check(self):
        """Test local malicious IP detection"""
        # Add a known malicious IP
        self.engine.known_malicious.add("10.0.0.99")
        
        intel = self.engine.analyze_ip("10.0.0.99")
        self.assertTrue(intel.is_malicious)
        self.assertIn("penbox_local", intel.blacklists)
    
    def test_tor_exit_node_check(self):
        """Test TOR exit node detection"""
        self.engine.tor_exit_nodes.add("10.0.0.100")
        
        intel = self.engine.analyze_ip("10.0.0.100")
        self.assertTrue(intel.is_tor_exit)
    
    def test_private_ip_reputation(self):
        """Test private IP gets good reputation"""
        intel = self.engine.analyze_ip("192.168.1.1")
        self.assertGreater(intel.reputation_score, 50)
    
    def test_blacklist_status(self):
        """Test blacklist status check"""
        self.engine.known_malicious.add("10.0.0.98")
        
        status = self.engine.get_blacklist_status("10.0.0.98")
        self.assertTrue(status["blacklisted"])
        self.assertGreater(status["total_sources"], 0)


class TestGraphicsGenerator(unittest.TestCase):
    """Test GraphicsGenerator functionality"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test graphics directory"""
        cls.test_graphics_dir = "test_graphics"
        os.makedirs(cls.test_graphics_dir, exist_ok=True)
        cls.gen = GraphicsGenerator(cls.test_graphics_dir)
    
    @classmethod
    def tearDownClass(cls):
        """Clean up"""
        import shutil
        if os.path.exists(cls.test_graphics_dir):
            shutil.rmtree(cls.test_graphics_dir)
    
    def test_port_statistics_generation(self):
        """Test port statistics graphic generation"""
        port_data = [
            {"port": 22, "state": "open", "service": "SSH", "risk_level": "medium"},
            {"port": 80, "state": "open", "service": "HTTP", "risk_level": "low"},
            {"port": 443, "state": "open", "service": "HTTPS", "risk_level": "low"},
            {"port": 3389, "state": "open", "service": "RDP", "risk_level": "critical"},
        ]
        
        graphics = self.gen.generate_port_statistics(
            port_data, "192.168.1.1", "2024-01-01_12-00-00"
        )
        
        self.assertIsInstance(graphics, dict)
        if "port_statistics" in graphics:
            self.assertTrue(os.path.exists(graphics["port_statistics"]))
    
    def test_traffic_statistics_generation(self):
        """Test traffic statistics graphic generation"""
        traffic_data = {
            "threat_level": "medium",
            "connection_count": 15,
            "connections": [
                {"protocol": "TCP", "state": "ESTABLISHED"},
                {"protocol": "TCP", "state": "ESTABLISHED"},
                {"protocol": "UDP", "state": "OPEN"},
            ]
        }
        
        graphics = self.gen.generate_traffic_statistics(
            traffic_data, "192.168.1.1", "2024-01-01_12-00-00"
        )
        
        self.assertIsInstance(graphics, dict)
        if "traffic_statistics" in graphics:
            self.assertTrue(os.path.exists(graphics["traffic_statistics"]))


class TestReportGenerator(unittest.TestCase):
    """Test ReportGenerator functionality"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test reports directory"""
        cls.test_reports_dir = "test_reports"
        os.makedirs(cls.test_reports_dir, exist_ok=True)
        cls.gen = ReportGenerator(cls.test_reports_dir)
    
    @classmethod
    def tearDownClass(cls):
        """Clean up"""
        import shutil
        if os.path.exists(cls.test_reports_dir):
            shutil.rmtree(cls.test_reports_dir)
    
    def test_html_report_generation(self):
        """Test HTML report generation"""
        analysis = IPAnalysisResult(
            target_ip="192.168.1.1",
            timestamp=datetime.now().isoformat(),
            scan_type="quick",
            ping_result={"success": True, "avg_rtt": 5.2, "packet_loss": 0},
            open_ports=[
                {"port": 22, "protocol": "tcp", "service": "SSH", "risk_level": "medium"},
                {"port": 80, "protocol": "tcp", "service": "HTTP", "risk_level": "low"},
            ],
            vulnerabilities=[],
            geolocation_result={
                "country": "United States",
                "city": "Test City",
                "isp": "Test ISP"
            },
            threat_intel={"reputation_score": 80, "is_malicious": False},
            risk_score=25,
            risk_level="medium",
            recommendations=["Test recommendation 1", "Test recommendation 2"]
        )
        
        html_path = self.gen.generate_html_report(analysis)
        self.assertTrue(os.path.exists(html_path))
        
        # Verify content
        with open(html_path, 'r', encoding='utf-8') as f:
            content = f.read()
            self.assertIn("192.168.1.1", content)
            self.assertIn("pen-Box-v1", content)
            self.assertIn("Test recommendation", content)
    
    def test_pdf_report_generation(self):
        """Test PDF report generation"""
        try:
            from reportlab.lib.pagesizes import A4
            REPORTLAB_AVAILABLE = True
        except ImportError:
            REPORTLAB_AVAILABLE = False
        
        if not REPORTLAB_AVAILABLE:
            self.skipTest("reportlab not available")
        
        analysis = IPAnalysisResult(
            target_ip="192.168.1.1",
            timestamp=datetime.now().isoformat(),
            scan_type="quick",
            ping_result={"success": True},
            open_ports=[],
            vulnerabilities=[],
            geolocation_result={"country": "Test"},
            threat_intel={},
            risk_score=10,
            risk_level="low",
            recommendations=["Test"]
        )
        
        pdf_path = self.gen.generate_pdf_report(analysis)
        self.assertTrue(os.path.exists(pdf_path))


class TestIPAnalysisEngine(unittest.TestCase):
    """Test IPAnalysisEngine functionality"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test environment"""
        cls.test_db_path = "test_analysis.db"
        if os.path.exists(cls.test_db_path):
            os.remove(cls.test_db_path)
        cls.config = Config()
        cls.engine = IPAnalysisEngine(cls.config)
        cls.engine.db = DatabaseManager(cls.test_db_path)
    
    @classmethod
    def tearDownClass(cls):
        """Clean up"""
        cls.engine.db.close()
        if os.path.exists(cls.test_db_path):
            os.remove(cls.test_db_path)
    
    def test_ping_target(self):
        """Test ping functionality"""
        result = self.engine.ping_target("127.0.0.1", count=2)
        self.assertIn("success", result)
        self.assertIn("avg_rtt", result)
    
    def test_scan_port(self):
        """Test single port scan"""
        port, is_open, banner = self.engine.scan_port("127.0.0.1", 80, timeout=1.0)
        self.assertEqual(port, 80)
        self.assertIsInstance(is_open, bool)
        self.assertIsInstance(banner, str)
    
    def test_geolocation(self):
        """Test geolocation lookup"""
        result = self.engine.get_geolocation("8.8.8.8")
        self.assertIn("country", result)
        self.assertIn("isp", result)
    
    def test_vulnerability_detection(self):
        """Test vulnerability detection"""
        port_scan = {
            "open_ports": [
                {"port": 23, "service": "Telnet", "risk_level": "critical", "banner": ""},
                {"port": 445, "service": "SMB", "risk_level": "critical", "banner": ""},
                {"port": 3389, "service": "RDP", "risk_level": "critical", "banner": ""},
            ]
        }
        
        vulns = self.engine.detect_vulnerabilities("192.168.1.1", port_scan)
        self.assertGreater(len(vulns), 0)
        
        # Should detect Telnet, SMB, RDP
        vuln_names = [v["name"] for v in vulns]
        self.assertIn("Telnet Service Exposed", vuln_names)
        self.assertIn("SMB Service Exposed", vuln_names)
        self.assertIn("RDP Service Exposed", vuln_names)


class TestConfig(unittest.TestCase):
    """Test Config functionality"""
    
    def test_default_config(self):
        """Test default configuration values"""
        config = Config()
        
        self.assertFalse(config.discord_enabled)
        self.assertFalse(config.telegram_enabled)
        self.assertEqual(config.scan_timeout, 30)
        self.assertEqual(config.max_threads, 100)
        self.assertEqual(config.auto_block_threshold, 70)
    
    def test_config_to_dict(self):
        """Test config serialization"""
        config = Config()
        config_dict = config.to_dict()
        
        self.assertIsInstance(config_dict, dict)
        self.assertIn("scan_timeout", config_dict)


class TestEnums(unittest.TestCase):
    """Test enum values"""
    
    def test_threat_levels(self):
        """Test threat level enum"""
        self.assertEqual(ThreatLevel.CRITICAL.value, "critical")
        self.assertEqual(ThreatLevel.HIGH.value, "high")
        self.assertEqual(ThreatLevel.MEDIUM.value, "medium")
        self.assertEqual(ThreatLevel.LOW.value, "low")
        self.assertEqual(ThreatLevel.INFO.value, "info")
    
    def test_scan_types(self):
        """Test scan type enum"""
        self.assertEqual(ScanType.QUICK.value, "quick")
        self.assertEqual(ScanType.FULL.value, "full")
        self.assertEqual(ScanType.STEALTH.value, "stealth")


def run_all_tests():
    """Run all tests"""
    print(f"\n{'='*70}")
    print(f"  pen-Box-v1 Test Suite")
    print(f"{'='*70}\n")
    
    if not PENBOX_AVAILABLE:
        print("⚠️ pen-Box-v1 module not available. Testing standalone components.")
        print("⚠️ Make sure pen_box_v1.py is in the same directory or installed.\n")
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    test_classes = [
        TestDatabaseManager,
        TestThreatIntelEngine,
        TestGraphicsGenerator,
        TestReportGenerator,
        TestIPAnalysisEngine,
        TestConfig,
        TestEnums,
    ]
    
    for test_class in test_classes:
        print(f"  Loading tests from {test_class.__name__}...")
        suite.addTests(loader.loadTestsFromTestCase(test_class))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print(f"\n{'='*70}")
    print(f"  Test Summary")
    print(f"{'='*70}")
    print(f"  Total tests:    {result.testsRun}")
    print(f"  Failures:       {len(result.failures)}")
    print(f"  Errors:         {len(result.errors)}")
    print(f"  Skipped:        {len(result.skipped)}")
    print(f"  Success:        {result.wasSuccessful()}")
    print(f"{'='*70}\n")
    
    return 0 if result.wasSuccessful() else 1


def run_command_demo():
    """Demo mode showing example commands"""
    print(f"\n{'='*70}")
    print(f"  pen-Box-v1 Command Demo")
    print(f"{'='*70}\n")
    
    print("  Example usage from command line:")
    print(f"    python pen_box_v1.py --analyze 8.8.8.8")
    print(f"    python pen_box_v1.py --analyze 192.168.1.1 --scan-type quick")
    print(f"    python pen_box_v1.py --blocked-list")
    print(f"    python pen_box_v1.py --stats")
    print(f"    python pen_box_v1.py --interactive")
    print()
    
    print("  Example usage from Discord:")
    print(f"    !analyze 8.8.8.8")
    print(f"    !block 192.168.1.1 --reason 'malicious traffic'")
    print(f"    !unblock 192.168.1.1")
    print(f"    !status")
    print(f"    !history --ip 8.8.8.8")
    print(f"    !report 8.8.8.8 --format pdf")
    print()
    
    print("  Example usage from Telegram:")
    print(f"    /analyze 8.8.8.8")
    print(f"    /block 192.168.1.1")
    print(f"    /unblock 192.168.1.1")
    print(f"    /status")
    print(f"    /report 8.8.8.8")
    print()


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="pen-Box-v1 Test Commands")
    parser.add_argument("--test", action="store_true", help="Run unit tests")
    parser.add_argument("--demo", action="store_true", help="Show command demo")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    
    args = parser.parse_args()
    
    if args.demo:
        run_command_demo()
    elif args.test:
        sys.exit(run_all_tests())
    else:
        # Default: run tests
        sys.exit(run_all_tests())
