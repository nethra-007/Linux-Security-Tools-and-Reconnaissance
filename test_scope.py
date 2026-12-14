import unittest
from reconlab.scope import validate_ip_or_network, ScopeError

class ScopeTests(unittest.TestCase):
    def test_private_host_allowed(self):
        self.assertEqual(str(validate_ip_or_network("192.168.56.10")), "192.168.56.10")

    def test_private_24_allowed(self):
        self.assertEqual(str(validate_ip_or_network("192.168.56.0/24")), "192.168.56.0/24")

    def test_public_host_rejected(self):
        with self.assertRaises(ScopeError):
            validate_ip_or_network("8.8.8.8")

    def test_large_network_rejected(self):
        with self.assertRaises(ScopeError):
            validate_ip_or_network("192.168.0.0/16")

    def test_ipv6_rejected(self):
        with self.assertRaises(ScopeError):
            validate_ip_or_network("2001:db8::1")

if __name__ == "__main__":
    unittest.main()
