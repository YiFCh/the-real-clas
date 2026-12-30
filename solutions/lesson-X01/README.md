# X01｜做完后核对

**基础**　两个空列表内容一样，分别创建时身份不同。

**模仿**　import copy 后两次分别调用 copy.deepcopy(template)。

**独立**　每条消息还可能包含可变列表，因此在这个纯数据约定下深拷贝。

**排错**　只需一条含空 tags 的消息，向新 tags 追加一个值即可发现原历史变化。

**拓展**　每次直接返回新字典和新列表。

**面试与追问**　为什么不用浅拷贝？外层独立不能保护内层。追问如何证明修复，比较两边的值并实际修改内层再检查。

[独立题实现](work.py) · [回到题面](../../courses/02-model-api/lesson-X01/README.md)　项目目录运行 `python check.py X01` 可验证参考解。

## V2

[题面](../../courses/02-model-api/lesson-X01/practice.md) · [参考程序](independent.py) · [行为检查](../../courses/02-model-api/lesson-X01/independent/check.py)

按会话和可见性选记录，再新建只含两个键的字典。文本不可原地修改，标签要逐条深拷贝。若先复制整批再过滤，既扩大复制范围，也可能在副本中保留同一个共享列表。

**面试追问**　这是否能作为身份验证？不能。session 由调用方给出，真实服务要先鉴权和确认作用域。即使副本完全独立，错误传递正文照样泄露。

`python -m reviews.independent X01` 单独核对教师材料。
