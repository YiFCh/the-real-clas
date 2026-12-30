# S08｜让进度逐段到达，断开时关闭上游

坐席希望先看已受理，再看核验结束。SSE 是服务端沿一条 HTTP 响应推送事件的方式。

**先试写**　写 frame(text)，只接受无回车、无换行的文本，生成一条标准 SSE data 帧，非法输入抛 ValueError。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

yield 产生一项后暂停，next 取下一项。async def 中含 yield 就是异步生成器，async for 每次等待一项。aclose 使上游有机会执行清理。

[打开实验](experiment.py)　`python courses/05-backend/lesson-S08/experiment.py`

```text
开始
['结束']
```

## 从业务要求推到程序

先看 demo 的两次 yield。events 用 data 行加空行标出边界，结束发 done，内容错误发 failed。finally 确保退出时释放上游。运行脚本看完整帧。再运行 `python -m uvicorn workbench.stream:app --host 127.0.0.1 --port 8081`，浏览器访问 http://127.0.0.1:8081/ 看页面接收。

[本课实现](../../../workbench/stream.py)　`python -m workbench.stream`

**故障实验**　把第二条 yield 改为 raise ValueError，必须看到 failed 而非 done。断开回调为真时不再转发帧。

**交付边界**　只发固定的单行状态，不传客户内容。完整缓冲响应无法测首字延迟。真实网络断开还依赖服务器取消和上游超时。

## 独立交付

1. 基础　为什么不用 return 返回列表？
2. 模仿　增加一个状态。
3. 独立　写 frame(text)，只接受无回车、无换行的文本，生成一条标准 SSE data 帧，非法输入抛 ValueError。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　记录第一帧的时间。

把第 3 题写入 `answers/S08.py`，运行 `python -m reviews.workshop S08 answers/S08.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-S08/README.md) · [技术复核](../../../reviews/lesson-S08.md)

S09 对昂贵的重复读取做短期缓存。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-05.md) · [下一课 S09](../lesson-S09/README.md)
