# 11｜把模型文本变成可拒绝的工单草稿

**独写入口**　[从原始 JSON 拒绝同名字段和伪空值](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

模型可能交来合法 JSON，却把 intent 写成 refund_now 或多出 approved。把缺字段、错误类型、非法取值拦在工单系统之外，合法但信息不足的请求交给下一课澄清。

**进场短任务**　先把 {"intent":"refund_now"} 写入本地测试。能解释为什么 loads 成功仍不能用，就检查自己是否也能拒绝额外字段。先按 [07](../lesson-07/README.md) 安装依赖。

按[运行指南](../README.md)进入 `courses/02-model-api`。下方每步先预测再运行，遇到陌生机制才做对应变式。

### 先写一个会漏检的检查

not in 是不属于。这里先查字典，再查键，再查取值。JSON true 解码成 True，null 变成 None。第二个结果暴露漏查额外字段。新字段增加后还要手写类型、错误位置和取值判断。保留这个小函数当对照。

[lesson-11/manual.py](../lesson-11/manual.py)　`python lesson-11/manual.py`

```text
False
True
None
```

### 注解不会自动拦截

冒号后的 int 描述参数期望类型，箭头右侧是期望返回类型。普通 Python 函数仍然能接收文本。编辑器可以提醒，运行时需要执行检查。

[lesson-11/hint.py](../lesson-11/hint.py)　`python lesson-11/hint.py`

```text
蓝
```

### 先认识类、实例和继承

class 定义一类对象。SmallCard(Card) 表示从 Card 继承。调用类名创建实例 item，点号读取属性。这里 color 和 size 是类上的共享属性，不在这里存每个工单自己的列表。下一步 BaseModel 提供根据字段定义创建和校验实例的能力。

[lesson-11/classes.py](../lesson-11/classes.py)　`python lesson-11/classes.py`

```text
蓝 3
True
```

### 再让库读懂字段

布尔值 True 和 False 的类型名是 bool，第三题会用它表示是否需要回电。Pydantic 依据类属性的注解检查输入。Literal 列举允许值，竖线允许两种类型。note 可以为 None，但没有默认值，键必须出现。ConfigDict 设置严格模式与禁止多余键。model_validate 是通过类调用的校验方法，成功返回实例。model_dump 把实例转回字典。失败取 errors 中每个 loc 路径的第一个位置，避免输出原始输入。

[lesson-11/fields.py](../lesson-11/fields.py)　`python lesson-11/fields.py`

```text
{'tag': '蓝', 'note': None}
tag
note
```

### 把手工约定交给数据模型

输入来自 09 的 text。loads 拆语法，model_validate 查键、类型和值域。订单号若为文本，还要拒绝纯空白。最后返回普通字典，让下一课只关心路由。试把 order_id 删除，再改为 null。前者抛 ValidationError，后者保留缺失事实，后续要问用户。

[support/schema.py](../support/schema.py)　`python -m support.schema`

```text
{'order_id': 'A7', 'intent': 'shipment'}
```

## 交给坐席之前

Pydantic 的 ValidationError 也是 ValueError，若要细分，先捕获具体异常。字段合法仍可能写错单号。只有与系统可信范围匹配才可进入下一步，模型无法给自己授权。这里使用无重复键的教学样本，默认 json.loads 会保留最后出现的同名键，生产边界还要拒绝重复键。参见 [Pydantic 官方模型文档](https://github.com/pydantic/pydantic/blob/v2.13.4/docs/concepts/models.md)。

## 合上示例做五个任务

**基础**　注解写 int 为何还能传文本？

**模仿**　在 Label 去掉 note，记录错误位置。

**独立**　实现 callback(data)，在 Draft 上新增必填布尔字段 needs_callback。合法返回三字段字典，坏字段、额外键、空白单号或缺字段返回 None。允许订单号为 None，字符串 true 和数字 1 都不能充当布尔值。

**排错**　拿第一步的 approved 样本补上订单号，用严格版复测。

**拓展**　说明草稿结构正确但引用另一张订单时的处置。

**验收**　第三题写到 `answers/11.py`，运行 `python check.py 11 answers/11.py`。除通过用例外，交一组自选反例，解释修复前后第一处差异。

[参考与追问](../../../solutions/lesson-11/README.md) · [本课审查](../../../reviews/lesson-11.md)

12 把网络失败、格式错误、缺字段和业务澄清分成不同出口。

## V2 · 把失败定位到解码之前还是之后

从 09 的回复文本进入校验。10 的提示只约定了希望收到的内容，服务仍须核查。模型判断回电错误可能完全符合类型，留到语义评测。

[打开分步程序](independent/steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　空值与长得像空值的文本

`python courses/02-model-api/lesson-11/independent/steps.py null`

打印时引号已经消失，类型名能区分 JSON 的 null 和字符串。若把字符串当作只要非空就有效，后续查单会得到错误参数。

```text
None NoneType
null str
True bool
1 int
```

### 2　同名字段在哪一步丢失

`python courses/02-model-api/lesson-11/independent/steps.py pairs`

默认字典只保留最后一次赋值。object_pairs_hook 把仍有重复项的键值对交给指定函数。把 list 换成自己写的函数，就能在覆盖前决定是否拒绝。

```text
{'color': '红'}
[('color', '蓝'), ('color', '红')]
```

### 3　为什么数字看起来正确却不合格

`python courses/02-model-api/lesson-11/independent/steps.py match`

正则表达式描述字符形状。方括号给出允许范围，花括号规定前一项出现次数。fullmatch 要求整个字符串匹配，尾空格不能混进来。

```text
True
False
False
False
```

### 4　拒绝非标准数值

`python courses/02-model-api/lesson-11/independent/steps.py special`

parse_constant 会把 NaN 一类特殊词传给函数。只捕获语法错误不一定拦得住它。对外只留约定的类别，原值不进日志。

```text
非标准
```

对照[本机实测](../../../reviews/evidence/v2/local-baseline.txt)中三条字符串 null。普通 json.loads 接受它们，业务校验必须拒绝。取到重复键列表后，可先试 `for key, value in [("x", 1)]` 并在循环体打印两个名字，这叫解包。

[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-11/README.md#v2)
