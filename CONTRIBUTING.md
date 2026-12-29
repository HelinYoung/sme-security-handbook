# 一起维护这本公益手册

优先补充小团队能验证的经验。欢迎直接提 Issue 或 Pull Request，不用填写长问卷。报告敏感问题请走 [安全反馈](SECURITY.md)。

## 增加一课

用一个业务问题开头，写明读者、前提、时间、给 AI 的开场话、一项最小练习、正确和失败的判断、回退办法、资料来源与核对日期。使用虚构数据。注明哪些是演练、哪些已经实测。同步首页入口、相邻章节和 CHANGELOG。只改自己要修订的内容。

## 增加一个工具

先查 [目录](catalog/README.md) 是否已有同类方案。给出上游链接、开源部分与商业边界、许可证位置、维护信号、解决的具体问题、使用成本、试点验收与退出方法。停更、改许可或迁移时注明核对日期，优先提供替代方案。不接受未披露的推广或生产目标探测脚本。

## 维护节奏

每月查看勘误和上游安全公告，每季度抽查链接、产品版本及恢复步骤。以上是维护建议，不代表已配置定时任务。新增或迁移条目同步更新目录统计。写作方式参考 [Learn Claude Code](https://github.com/shareAI-lab/learn-claude-code) 的渐进练习和 [Awesome Selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) 的分类索引。

合并前在根目录运行以下离线检查，包含脚本行为、课程内部链接和目录重复项。镜像实验单独执行，见 [第三课](docs/opensource.md)。

```sh
python3 -m unittest discover -s tests
git diff --check
```

不要在本仓库存放自查输出。提交前检查暂存区中的每个文件。应用程序图标、代码和文档的授权由各上游项目分别决定。
