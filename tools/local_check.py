"""本机状态摘要。Python 3.9+，标准库，不联网，不提权，不输出原始命令结果。"""
import datetime
import json
import os
import platform
import subprocess
from pathlib import Path


def run(argv):
    try:
        result = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True,
                                text=True, errors='replace', timeout=12,
                                env=dict(os.environ, LC_ALL='C', LANG='C'))
        if result.returncode == 0:
            return result.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        pass
    return ''


def state(text, on, off):
    if text in on:
        return '开启'
    if text in off:
        return '关闭'
    return '未知'


def mac(call):
    fw = call(['/usr/libexec/ApplicationFirewall/socketfilterfw', '--getglobalstate'])
    return {
        '应用防火墙': state(fw, ['Firewall is enabled. (State = 1)',
                                  'Firewall is enabled. (State = 2)'],
                             ['Firewall is disabled. (State = 0)']),
        'FileVault': state(call(['/usr/bin/fdesetup', 'status']),
                           ['FileVault is On.'], ['FileVault is Off.']),
        '系统完整性保护': state(call(['/usr/bin/csrutil', 'status']),
                               ['System Integrity Protection status: enabled.'],
                               ['System Integrity Protection status: disabled.']),
        'Gatekeeper': state(call(['/usr/sbin/spctl', '--status']),
                            ['assessments enabled'], ['assessments disabled'])
    }


def windows(call):
    shell = Path(os.environ.get('SystemRoot', r'C:\Windows')) / 'System32/WindowsPowerShell/v1.0/powershell.exe'
    def check(command):
        out = call([str(shell), '-NoProfile', '-NonInteractive', '-Command',
                    "$ErrorActionPreference = 'Stop'; " + command])
        return state(out, ['True'], ['False'])
    rows = {name + ' 防火墙策略': check(
        '(Get-NetFirewallProfile -PolicyStore ActiveStore -Name ' + name + ').Enabled')
        for name in ['Domain', 'Private', 'Public']}
    rows['Defender 实时防护'] = check('(Get-MpComputerStatus).RealTimeProtectionEnabled')
    rows['系统盘 BitLocker 保护'] = state(
        call([str(shell), '-NoProfile', '-NonInteractive', '-Command',
              "(Get-BitLockerVolume -MountPoint $env:SystemDrive).ProtectionStatus.ToString()"]),
        ['On'], ['Off'])
    return rows


def linux(call):
    rows = {}
    for unit in ['firewalld', 'ufw', 'auditd']:
        status = call(['/usr/bin/systemctl', 'show', unit + '.service',
                       '--property=ActiveState', '--value'])
        loaded = call(['/usr/bin/systemctl', 'show', unit + '.service',
                       '--property=LoadState', '--value'])
        rows[unit + ' 单元'] = status if loaded == 'loaded' and status in (
            'active', 'inactive', 'failed') else '未知'
    return rows


def collect(system, call):
    checker = {'Windows': windows, 'Darwin': mac, 'Linux': linux}.get(system)
    return {'scope': '仅脚本所在环境，可能是容器或虚拟机', 'system': system,
            'time_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
            'observations': checker(call) if checker else {},
            'limits': '未核验实际流量、补丁、第三方防护、公司资产、备份或入侵。未知不等于关闭。'}


if __name__ == '__main__':
    print(json.dumps(collect(platform.system(), run), ensure_ascii=False, indent=2))
