"""Summarize paired evidence. No weights, model calls or deployment decisions."""
import argparse
import csv
import json
import sys

COLUMNS = ['id', 'goal', 'local', 'guard']
OUTCOMES = ('win', 'tie', 'loss', 'unknown')
ALLOWED = {'goal': OUTCOMES, 'local': OUTCOMES + ('na',),
           'guard': ('pass', 'fail', 'unknown', 'na')}


def summarize(stream, expected=None):
    rows = csv.reader(stream, strict=True)
    header = next(rows, [])
    if sorted(header) != sorted(COLUMNS):
        raise ValueError('表头需要 id,goal,local,guard 四列，各一次')
    groups = {col: {v: [] for v in choices} for col, choices in ALLOWED.items()}
    seen = set()
    flagged = []
    for cells in rows:
        if len(cells) != len(header):
            raise ValueError(f'第 {rows.line_num} 行列数不符')
        entry = dict(zip(header, map(str.strip, cells)))
        key = entry['id']
        if not key or key in seen:
            raise ValueError(f'第 {rows.line_num} 行 ID 为空或重复')
        seen.add(key)
        for col, choices in ALLOWED.items():
            if entry[col] not in choices:
                raise ValueError(f'第 {rows.line_num} 行 {col} 应为 {", ".join(choices)}')
            groups[col][entry[col]].append(key)
        if entry['local'] == 'win' and entry['goal'] in ('loss', 'tie'):
            flagged.append(key)
    if not seen or (expected is not None and len(seen) != expected):
        raise ValueError(f'检查分配数，读到 {len(seen)} 组，预期 {expected if expected is not None else "非空"}')
    pending = sorted({key for buckets in groups.values() for key in buckets['unknown']})
    return {'pairs': len(seen), 'counts': {col: {v: len(ids) for v, ids in buckets.items()}
             for col, buckets in groups.items()}, 'by_id': groups,
            'local_win_without_goal_win': flagged, 'pending': pending,
            'guard_failures': groups['guard']['fail']}


def main():
    parser = argparse.ArgumentParser(description='对照同题新旧结果。只报告证据，不判断上线。')
    parser.add_argument('csv_path', help='UTF-8 CSV，或 - 读取标准输入。表头 id,goal,local,guard')
    parser.add_argument('--expect', type=int, help='已分配的独立配对数，包括未完成项')
    parser.add_argument('--ids', help='可选的原分配名单，每行一个题号，核对全集')
    args = parser.parse_args()
    try:
        if args.csv_path == '-':
            sys.stdin.reconfigure(encoding='utf-8-sig', errors='strict', newline='')
            result = summarize(sys.stdin, args.expect)
        else:
            with open(args.csv_path, encoding='utf-8-sig', newline='') as stream:
                result = summarize(stream, args.expect)
        if args.ids:
            with open(args.ids, encoding='utf-8-sig') as stream:
                planned = [line.strip() for line in stream]
            if not all(planned) or len(set(planned)) != len(planned):
                raise ValueError('原分配名单含空行或重复题号')
            actual = {k for ids in result['by_id']['goal'].values() for k in ids}
            if actual != set(planned):
                raise ValueError(f'缺少 {sorted(set(planned) - actual)}，多出 {sorted(actual - set(planned))}')
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result))
    return int(bool(result['guard_failures'] or result['pending']))


if __name__ == '__main__':
    sys.exit(main())
