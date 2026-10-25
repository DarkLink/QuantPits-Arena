# 周度增量推进

仅在收到用户更新通知并核对指定截止、决策截面和实际调仓安排后执行。行情入库、名义周频日期、报告拆分或月末结算不会自动授权推进或补交易。目前周一休市不补调仓；未来假期例外须按用户通知先实现并验证。

使用已准备的 `qlib_cupy` 环境；常规维护不写外挂更新脚本、不全量重跑历史，不使用固定历史截止的旧推理脚本。

```bash
conda activate qlib_cupy
TARGET_DATE=YYYY-MM-DD  # 替换为用户授权截止日
for universe in csirun300 csi300 csi500 csi800 csi1000; do
    python cli.py infer-update --universe "$universe" --end-date "$TARGET_DATE" || exit 1
done
python cli.py rollforward --end-date "$TARGET_DATE"
```

`rollforward` 恢复各池的 `latest_state.pkl`，在独立staging generation内顺序执行全部缺失周期；同周延长仅补新增估值日，不重复撮合或费用。先完成实际截止、完整猴群、统计、网页和战报，最后才更新可见日期。重复同截止会检查已完成状态并返回，不重复成交。

猴群保持11个规格入口，只有10个随机规格；每规格固定100000条路径，五池共5000000条随机路径，另有5条确定性全池参考。只匹配TopK/DropN，不增加延迟、暖冷启动等种类。兼容版本的紧凑状态按新增日期续算，旧行情或规则修订会拒绝静默拼接。统计族为全部840动物比较，k/N和p全精度落盘；确定性参考没有随机检验p。

猴群按周随机调仓，现金与持仓跨周延续。紧凑批次保存 float64 每日净值及周结净值，网页按真实日净值生成每日分位曲线，覆盖所有估值日和初始 NAV=1 锚点。日频输出版本需在新评估目录重建旧周频缓存；兼容版本的增量推进保留全部旧日净值前缀。每日截止统计是描述性监测，不自动对所有查看日期形成联合确认性结论。

命令应在前台或设定明确超时运行，监控 `[controls]` 进度与实际快照/NAV/null截止。中断后重用同generation恢复；源输入变化应开新版本。不要因看到显著性过线就停止或扩大N。仅本地隔离诊断可使用 `step --no-monkeys`；共享发布要求五池同截止且随机对照完整。

## 资源与中断恢复

10-23 更新已按串行、受限资源方式完成。后续继续一次只运行一个池的推理，全部完成后再启动一个 `rollforward`，不同时启动全量检查或浏览器。先检查可用内存、磁盘、残留进程、预测末日和 generation 阶段；操作系统重启或终端断连本身不能证明任务成功或失败。

在支持用户级 systemd scope 的 Linux 主机上，可在原生命令外使用资源限制。下面是单池推理示例，截止日沿用上面的授权值；根据主机余量调整上限，不能把它当作通用容量保证：

```bash
systemd-run --user --scope \
  -p CPUQuota=800% -p MemoryHigh=23G -p MemoryMax=24G \
  -p MemorySwapMax=0 -p TasksMax=128 \
  env CUDA_VISIBLE_DEVICES=-1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
    MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
  timeout --signal=TERM --kill-after=30s 7200s \
  python cli.py infer-update --universe csirun300 --end-date "$TARGET_DATE"
```

同样可给 `rollforward` 加外层限制；保持原生命令及正式研究预算不变。进程/线程上限必须给依赖库留出空间；过低会导致创建工作进程失败。软内存限额触发的持续回收可能使任务长时间停顿，不能只看 CPU 空闲判断挂死。超时后先确认进程已退出，再检查阶段记录与可复用中间产物，使用同一原生命令恢复；不要删除缓存、强制重建或从零重跑历史。磁盘余量不足时先停止推进并审查归档，不能盲删正在使用的快照、权重或对照批次。

## 文稿与发布终验

全量历史修复必须得到明确授权，并使用原生 `refresh` 命令。它冻结旧信号与旧运行、分别生成修复回放和固定20000工程pilot，然后执行固定100000正式预算及整体发布；不能用当前预测缓存静默替换旧信号。详见 [EVALUATION_V2.md](EVALUATION_V2.md)。

现有回放仍为日线研究。报价有效性、最后有效估值、确定排序、事件台账接口和恢复机制已实现；没有完整核验的企业行为、开盘方向限制或容量数据时，严格执行profile预检失败。不要将此版写成完整实盘可执行总回报复现。

战报采用归一化净值和百分比，中文开头保留5–8条数值TL;DR。重算文稿明确事后回放性质；累计p与区间收益分开，月度及重复周度监测不自动成为联合确认性结论。公开文件只出现匿名模型身份，不出现真实证券、私有绝对路径或账户状态。

自动文稿是基础稿。人工编辑后同步主 README、总战报索引、英文索引、中文本地索引、五池最新中英文稿、季配置中的标题/摘要/正文、网页英文副本及完整 bundle。索引链接必须指向各语言实际文件名；中文稿仍保留在忽略区。最新周报明确本周收益锚点与实际交易日、单周与累计冠军、全季与观察路径数量；G 同时比较本周及分叉以来，使用相同动物与相同起止日期。历史报告保留原窗口，不因当前截止变化而整体替换日期。

仅修订文稿时，保持净值、成交、统计与对照数据逐值不变，保留原运行完成回执；另记文稿修订摘要与修订后 bundle 哈希，并更新网页缓存版本。不能为了刷新文章而再次结算或重新生成猴群。

完成前运行：

```bash
PYTHONPATH=. pytest tests/test_rollforward_automation.py tests/test_holiday_rebalance.py tests/test_incremental_inference.py tests/test_execution_repair.py tests/test_statistics_precision.py tests/test_web_deploy_assets.py tests/test_web_release.py
python3 scripts/audit_privacy.py
```

需同时核验五池NAV实际末日、快照和null截止一致、随机路径数量完整、全部战报源与网页副本一致、active bundle包含同一evaluation generation。隐私扫描FAIL时先修正再汇报。

网页验收应从 Git 跟踪文件及待提交的非忽略新增文件构造发布目录，不能直接依赖工作区里的忽略资源。检查本地 JS/CSS、Markdown 解析器及战报文件都能随 Pages 发布。用 `localhost` 验证评论嵌入；现有 `giscus.json` 允许生产域名和该本地来源，`127.0.0.1` 不在其白名单内，不应为测试擅自放宽来源配置。
