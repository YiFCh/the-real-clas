# 06｜用同一份文件重放交班故障

仅在需要补这个机制时做。**独写入口**　[接收一份文件，交付可重放的班次报告](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

同事只说总时长少了两分钟。用合成 JSON 文件保留故障输入，区分整批读不了与只有几行无效。目标是复用 05，不复制它的循环。

**进场短任务**　能从文件读出列表、导入函数并用 Git 看差异就做独立题。不了解入口判断先看 [05 的 entry](../lesson-05/entry.py)。

按[运行指南](../README.md)进入 `courses/02-model-api`。下方每步先预测再运行，遇到陌生机制才做对应变式。

### 读一份只有一个数字的文件

open 按当前工作目录寻找文件，默认读取。encoding 是按名字传入的编码选项。read 得到文本，close 释放资源。strip 返回去掉两端空白的文本。换成不存在的路径看 FileNotFoundError。若 read 报错，最后的 close 就可能被跳过。

[lesson-06/manual.py](../lesson-06/manual.py)　`python lesson-06/manual.py`

```text
{"n":2}
```

### 让文件在退出时自动关闭

with 管理资源，as 把打开的文件交给 file。退出缩进块，即使抛错也会尝试关闭。closed 是状态属性。JSON 是约定的文本格式，loads 解码对象为字典、数组为列表，dumps 把数据编码回文本。把 text 改为单个左花括号，观察 JSONDecodeError。

[lesson-06/auto.py](../lesson-06/auto.py)　`python lesson-06/auto.py`

```text
True
3
{"n": 2}
```

### 从模块取一个函数

模块是能被导入的代码单元。from 指明来源，import 后的名字可以直接调用。先解码列表再取第零项。下一步 support.totals 对应项目里的 support/totals.py。包目录有 __init__.py，入口判断让导入时不跑样例。

[lesson-06/module.py](../lesson-06/module.py)　`python lesson-06/module.py`

```text
3
```

### 把读入边界和统计分开

先看 [shift.json](shift.json)。第一行计 4，第二行缺字段，第三行有坏数字，第四行撤销不计，第五行计 2。from_file 负责文件和结构，遇到错误外形整批停。只有字典列表才交给 summarize，调用方获得统计结果。

[support/batch.py](../support/batch.py)　`python -m support.batch`

```text
{'total': 6, 'errors': [[2, '缺键'], [3, '坏数字']]}
```

## 交给坐席之前

**在个人副本记录一次修复**　先用 `git status --short` 确认在干净的个人克隆中，`git switch -c exercise-shift` 新建练习分支。用 `Copy-Item lesson-06/shift.json lesson-06/sandbox.json` 复制出一份合成样本，若同名文件已存在请换名。用 `git add lesson-06/sandbox.json` 暂存初始样本。只把 sandbox.json 最后一条分钟改成 8，`git diff -- lesson-06/sandbox.json` 比较工作区与暂存内容。用 `python -c "from support.batch import from_file; print(from_file('lesson-06/sandbox.json'))"` 直接执行引号里的两条语句，分号用于同一行分隔。应得到 12。再次 add，`git diff --cached` 核对将要提交的内容，确认仅包含合成样本才用 `git commit -m "补充交班样本"` 保存。保留原 shift.json，回归仍应得到 6。ZIP 无历史，练习 Git 用克隆副本。不要提交 answers、密钥和客户文件。

## 合上示例做五个任务

**基础**　read 的结果能直接当列表吗？

**模仿**　换另一份文件，保留原样本。

**独立**　实现 replay(text)，输入 JSON 文本。仅接受字典列表，错误结构或坏 JSON 返回 None。正常时复用 support.totals.summarize 返回完整结果。

**排错**　将输入改成对象而非数组，解释不查类型时循环会取到什么。

**拓展**　加入撤销和全部跳过样本，证明统计仍稳定。

**验收**　第三题写到 `answers/06.py`，运行 `python check.py 06 answers/06.py`。除通过用例外，交一组自选反例，解释修复前后第一处差异。

[参考与追问](../../../solutions/lesson-06/README.md) · [本课审查](../../../reviews/lesson-06.md)

桥接完成。下一步 07 隔离项目配置，让没有凭据的同事也能安全演示。

## V2 · 文件边界、回调与防覆盖

沿用 05 的 audit 并让调用者决定使用哪套统计规则。先校验文件结构，再让行内错误留在报告，下一阶段照此区分网络、格式和字段错误。

[打开分步程序](independent/steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　参数为什么可以是另一个函数

`python courses/02-model-api/lesson-06/independent/steps.py passfn`

传入 count 时没有括号，函数本身被交给形参 check。进入 accept 之后才用括号执行，整数 2 先回到 accept 再传给 print。替换统计办法时不必改读文件流程。

```text
2
```

### 2　把文本变成可检查的值

`python courses/02-model-api/lesson-06/independent/steps.py json`

同样能解析不代表同样能逐行处理。第二个值是字典，直接遍历会读到键。第三个文本连合法值都没有。JSONDecodeError 属于 ValueError。

```text
True
False
解码失败
```

### 3　怎样避免第二次交接抹掉第一份证据

`python courses/02-model-api/lesson-06/independent/steps.py create`

TemporaryDirectory 创建独立练习目录，退出时回收。Path 用斜杠拼文件名。x 表示只创建新文件，第二次打开会失败。dump 和 load 接受文件对象，带 s 的 dumps 和 loads 对应字符串。文件存在检查和写入若分成两次，别的进程可能抢先创建文件。

```text
已有记录
{'n': 8}
```



[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-06/README.md#v2)
