"""开发样本只使用旧练习，区别于 assessments/v2 的留出题。"""
from projects.desk.model import Answer, Local, Proposal, parse


def main():
    agent = Local()
    for question in ("订单 A7 发货了吗，退货期限是多久？", "不问运费，只问退货有几天",
                     "不想退货，能查查 B2 发货了吗", "帮我转人工"):
        proposal = agent("plan", question)
        print(question, proposal, parse(proposal.raw, Proposal), flush=True)
    feedback = agent("verify", {"status":"未发货", "sources":[{"id":"N2","quote":"未拆封商品签收后7天内可退货。"}]})
    print(feedback)
    parse(feedback.raw, Answer)


if __name__ == "__main__":
    main()
