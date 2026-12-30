"""Summarize two reversed, blinded votes without conflating the kinds of ties."""
import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from contextlib import nullcontext


def diagnose(stream, expected):
    reader = csv.reader(stream, strict=True)
    head = next(reader, [])
    if not head or [head[0].lstrip('\ufeff'), *head[1:]] != ['id', 'metric', 'first', 'second', 'pick']:
        raise ValueError('表头应为 id,metric,first,second,pick')
    groups = defaultdict(dict)
    for row in reader:
        if len(row) != 5:
            raise ValueError(f'第 {reader.line_num} 行列数不符')
        key, metric, first, second, pick = map(str.strip, row)
        if not key or not metric or {first, second} != {'a', 'b'} or pick not in ('1', '2', 'tie'):
            raise ValueError(f'第 {reader.line_num} 行缺少题号、指标或位置无效')
        votes = groups[key, metric]
        if first in votes:
            raise ValueError(f'第 {reader.line_num} 行重复投票或未换序')
        votes[first] = pick
    if not groups or expected != len(groups):
        raise ValueError(f'收到 {len(groups)} 组题号与指标，预期 {expected} 组')
    counts = defaultdict(Counter)
    review = defaultdict(list)
    cases = []
    for (key, metric), votes in sorted(groups.items()):
        if len(votes) != 2:
            raise ValueError(f'{key} / {metric} 缺一票，不能记平')
        p, q = votes['a'], votes['b']
        result = 'tie'
        if p == q == 'tie':
            kind = 'neutral'
        elif 'tie' in (p, q):
            kind = 'mixed'
        elif p == q:
            kind = 'first' if p == '1' else 'second'
            review[metric].append(key)
        else:
            kind = 'agree'
            result = 'a' if p == '1' else 'b'
        counts[metric][kind] += 1
        cases.append(dict(id=key, metric=metric, result=result, kind=kind))
    return dict(pairs=len(groups), counts=counts, review=review, cases=cases)


def main():
    parser = argparse.ArgumentParser(description='核对两版换序原票，保留原判分并标出应回看的平局。')
    parser.add_argument('csv_path', help='UTF-8 CSV 或 - 读标准输入。每项两行，first,second 为 a,b 或 b,a，pick 为 1、2 或 tie。')
    parser.add_argument('--expect', type=int, required=True, help='原分配的题号与指标组合数，不是票数')
    args = parser.parse_args()
    try:
        source = nullcontext(sys.stdin) if args.csv_path == '-' else open(args.csv_path, encoding='utf-8-sig', newline='')
        with source as stream:
            report = diagnose(stream, args.expect)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(report, ensure_ascii=False))


if __name__ == '__main__':
    main()
