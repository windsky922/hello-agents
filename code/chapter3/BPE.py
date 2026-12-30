import argparse
import collections
import re

def get_stats(vocab):
    """统计词元对频率"""
    pairs = collections.defaultdict(int)
    for word, freq in vocab.items():
        symbols = word.split()
        for i in range(len(symbols)-1):
            pairs[symbols[i],symbols[i+1]] += freq
    return pairs

def merge_vocab(pair, v_in):
    """合并词元对"""
    v_out = {}
    bigram = re.escape(' '.join(pair))
    p = re.compile(r'(?<!\S)' + bigram + r'(?!\S)')
    for word in v_in:
        w_out = p.sub(''.join(pair), word)
        v_out[w_out] = v_in[word]
    return v_out

def split_word(word):
    """本例输入单个词，空格和 </w> 用于标记词元和词尾。"""
    if not word or any(c.isspace() for c in word) or "</w>" in word:
        raise ValueError("请输入不含空白和 </w> 的非空词")
    return ' '.join(word) + ' </w>'


def train(words, num_merges, *, verbose=False):
    """学习有序的合并规则。同频时沿用原示例中最先出现的组合。"""
    if num_merges < 0:
        raise ValueError("合并次数不能为负数")
    vocab = collections.Counter(split_word(word) for word in words)
    rules = []
    for i in range(num_merges):
        pairs = get_stats(vocab)
        if not pairs:
            break
        best = max(pairs, key=pairs.get)
        rules.append(best)
        vocab = merge_vocab(best, vocab)
        if verbose:
            print(f"第{i+1}次合并: {best} -> {''.join(best)}")
            print(f"新词表（部分）: {list(vocab.keys())}")
            print("-" * 20)
    return rules


def encode(word, rules):
    """按训练顺序重放规则，输出时去掉内部词尾标记。"""
    vocab = {split_word(word): 1}
    for pair in rules:
        vocab = merge_vocab(pair, vocab)
    return next(iter(vocab)).removesuffix("</w>").split()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="字符级 BPE 合并与分词演示")
    parser.add_argument("--words", nargs="+", default=["hug", "pug", "pun", "bun"],
                        help="已按词切开的训练语料，允许重复")
    parser.add_argument("--merges", type=int, default=4, help="最多合并多少次")
    parser.add_argument("--encode", nargs="+", help="要用已学规则切分的新词")
    args = parser.parse_args()
    try:
        rules = train(args.words, args.merges, verbose=True)
        for word in args.encode or []:
            print(f"{word} -> {' | '.join(encode(word, rules))}")
    except ValueError as exc:
        parser.error(str(exc))
