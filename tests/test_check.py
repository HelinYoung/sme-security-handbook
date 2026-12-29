import unittest
from tools.local_check import collect, run


class Checks(unittest.TestCase):
    def test_no_evidence(self):
        for os in ['Linux', 'Darwin', 'Windows']:
            result = collect(os, lambda cmd: 'not a real result')['observations']
            self.assertTrue(result)
            self.assertEqual(set(result.values()), {'未知'})

    def test_macos(self):
        result = collect('Darwin', lambda cmd: 'FileVault is On.')['observations']
        self.assertEqual(result['FileVault'], '开启')
        self.assertEqual(result['Gatekeeper'], '未知')

    def test_linux(self):
        result = collect('Linux', lambda cmd: 'loaded' if 'LoadState' in str(cmd)
                         else 'inactive')['observations']
        self.assertEqual(result['ufw 单元'], 'inactive')

    def test_windows(self):
        result = collect('Windows', lambda cmd: 'False' if 'Firewall' in cmd[-1]
                         else 'On')['observations']
        self.assertEqual(result['Public 防火墙策略'], '关闭')
        self.assertEqual(result['系统盘 BitLocker 保护'], '开启')

    def test_unavailable(self):
        self.assertEqual(run(['/nonexistent-command-for-sme-test']), '')
        self.assertEqual(collect('Other', run)['observations'], {})
