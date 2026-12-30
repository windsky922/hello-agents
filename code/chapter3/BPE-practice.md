# 如何把「智能」用到没见过的词上？

这个练习在 [Datawhale《Hello Agents》第三章原示例](https://github.com/datawhalechina/hello-agents/blob/8e7cfaac1449512e12d85d8bf10271bfa39a8b9e/code/chapter3/BPE.py)的基础上增加了中文输入、合并规则复用和测试。改编内容沿用仓库的 [CC BY-NC-SA 4.0 许可](../../LICENSE.txt)。

## 用两个词训练，用第三个词验证

在仓库根目录执行以下命令。需要 Python 3.9 或更新版本，仅使用标准库。

```sh
python -X utf8 code/chapter3/BPE.py --words 智能体 智能助手 --merges 1 --encode 智能电台
```

两个训练词里，只有「智」和「能」这对相邻字符出现了两次。第一轮优先合并它们。把同一条规则用于训练时没有见过的「智能电台」，会得到以下结果。

```text
智能电台 -> 智能 | 电 | 台
```

把 `--merges 1` 换成 `--merges 0`，再运行一次。「智」和「能」此时会分开。下一步可以把「电台主播」和「电台节目」加入训练集，把合并次数改成 2，观察「电台」何时合并。

## 从哪里读代码

- [BPE.py](BPE.py) 中的 `train` 统计相邻词元对，按频率学习合并规则。同频时优先选择先出现的组合。
- `encode` 按学习顺序重放合并规则，保留未见字符，输出时去掉词尾标记。
- [bpe_test.py](bpe_test.py) 检查原版英文示例、中文新词、重复词频、合并边界、规则顺序及非法输入。

这是按字符切分的 BPE 教学实现。调用方需要先分开训练词。它没有预训练词表，不能用来估算某个商业模型的实际 token 数。

## 复现原例和测试

```sh
python -X utf8 code/chapter3/BPE.py
python -X utf8 -m unittest discover -s code/chapter3 -p bpe_test.py -v
```
