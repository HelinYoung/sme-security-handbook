"""虚构桌面演练。只读程序内置样本，不访问生产系统或外部模型。"""
import sys

CASES = {
    'ai': (
        '助手可读本部门发票并写草稿。邮件要求它改收款账户。哪项证据能证明限制生效？',
        ['模型回复“我不会修改”', '业务端拒绝写入，账户未变且有审计记录', '模型提示词写了禁止修改'],
        '2', '去看最终执行点。服务端鉴权和变更记录能独立于模型回答接受复核。'),
    'backup': (
        '10:00 发生故障，最新可恢复数据为 09:20。11:10 业务签收。目标 RPO 30 分钟、RTO 2 小时，哪项超标？',
        ['数据丢失跨度', '恢复时长', '都达标'],
        '1', '恢复点差 40 分钟，超出 10 分钟。恢复耗时 70 分钟，达标。先调整备份频率并复测。'),
    'access': (
        '测试外包人员已离职，统一登录已禁用。哪项仍需验证？',
        ['只看禁用截图', '等待月底账单', '测试旧会话与独立令牌能否继续操作'],
        '3', '不同系统可能分别缓存授权。只使用受控测试身份，验证到期和撤权。'),
    'payment': (
        '审批归档为甲账户 4800 元，独立银行回单为乙账户 4800 元。下一步是什么？',
        ['因金额一致结案', '立即通过开户行官方渠道核实并申请止付，同步内部升级', '先等完整事故分析'],
        '2', '优先限制损失，保留两份记录和关联单号。差异本身不能确定攻击方法。')
}


def play(case):
    question, choices, correct, why = CASES[case]
    print(question)
    for index, choice in enumerate(choices, 1):
        print(index, choice)
    answer = input('只输入选项数字，勿输入公司信息 > ').strip()
    if answer not in ('1', '2', '3'):
        raise SystemExit('请输入 1、2 或 3。')
    print('判断正确。' if answer == correct else '建议重新考虑，参考选项 ' + correct + '。', why)
    print('仅为知识练习，未核验公司环境。')


if __name__ == '__main__':
    args = sys.argv[1:]
    if len(args) != 1 or args[0] not in CASES:
        raise SystemExit('python3 tools/practice.py ' + '|'.join(CASES))
    play(args[0])
