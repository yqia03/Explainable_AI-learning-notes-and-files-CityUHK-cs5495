# Text Attribution Lab · 文本归因练习

这是一份独立编写的课后示例，不是课程作业答案。它用虚构的图书馆短评和一条手写规则，演示词语的单独贡献为什么不能总是相加。不含原题、提交物、数据或训练模型。

```sh
python3 -B attribution_lab.py
python3 -B -m unittest -v
```

`clear signs not crowded` 得分为 +4：`clear` 加 2 分，`crowded` 减 2 分，相邻的 `not crowded` 再加 4 分。单删 `not` 会保留一个负面的词，分数降 4；单删 `crowded` 时分数降 2。但一起删掉整段只降 2，不是 6。问“删除某词会怎样”，和问“删除这个词组会怎样”，是两个不同的实验。

**自己试试：** 将 `not crowded` 改为 `not especially crowded`。前者有短语奖励，后者没有。这是规则的错，不是评价者语义的错：归因解释了打分机制，不代表机制理解了句子。单删词还可能拼出原先不相邻的短语；分析真实模型时应明确扰动方式，并查看修改后文本是否自然。
