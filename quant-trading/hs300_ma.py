#!/usr/bin/env python3
"""沪深 300 日线观察与双均线教学回测。"""

import argparse
from datetime import date, datetime
from pathlib import Path

import pandas as pd


def parse_args():
    parser = argparse.ArgumentParser(description="沪深 300 指数观察与双均线回测")
    parser.add_argument("--start", default="20200101", help="开始日期，格式 YYYYMMDD")
    parser.add_argument("--end", default=date.today().strftime("%Y%m%d"), help="结束日期，格式 YYYYMMDD")
    parser.add_argument("--short", type=int, default=20, help="短期均线天数，默认 20")
    parser.add_argument("--long", type=int, default=60, help="长期均线天数，默认 60")
    parser.add_argument("--fee", type=float, default=0.001, help="每次单边调仓成本比例，默认 0.001")
    parser.add_argument("--csv", type=Path, help="读取本地日线 CSV，需包含 日期、开盘、收盘 三列")
    parser.add_argument("--output", type=Path, help="将每日回测结果保存为 CSV")
    args = parser.parse_args()
    try:
        start = datetime.strptime(args.start, "%Y%m%d")
        end = datetime.strptime(args.end, "%Y%m%d")
    except ValueError:
        parser.error("日期必须为 YYYYMMDD 格式")
    if start > end:
        parser.error("开始日期不能晚于结束日期")
    if not 1 <= args.short < args.long:
        parser.error("均线参数需要满足 1 <= short < long")
    if not 0 <= args.fee < 1:
        parser.error("fee 必须在 [0, 1) 范围内")
    return args


def load_prices(args):
    if args.csv:
        data = pd.read_csv(args.csv, dtype={"日期": str})
    else:
        try:
            import akshare as ak
        except ImportError as exc:
            raise RuntimeError("请先安装依赖：python -m pip install pandas akshare") from exc
        data = ak.index_zh_a_hist(symbol="000300", period="daily", start_date=args.start, end_date=args.end)

    required = {"日期", "开盘", "收盘"}
    if not required.issubset(data.columns):
        raise ValueError("行情数据必须包含 日期、开盘、收盘 三列")
    data = data.loc[:, ["日期", "开盘", "收盘"]].copy()
    data["日期"] = pd.to_datetime(data["日期"], errors="raise")
    data = data[(data["日期"] >= pd.Timestamp(args.start)) & (data["日期"] <= pd.Timestamp(args.end))]
    data = data.sort_values("日期").reset_index(drop=True)
    if len(data) <= args.long:
        raise ValueError(f"有效交易日必须多于长期均线天数 {args.long}，请扩大日期范围")
    if data["日期"].duplicated().any():
        raise ValueError("行情数据中存在重复交易日期")
    for column in ["开盘", "收盘"]:
        data[column] = pd.to_numeric(data[column], errors="raise")
        if data[column].isna().any() or (data[column] <= 0).any():
            raise ValueError(f"{column}包含缺失或非正价格")
    return data


def backtest(data, short, long, fee):
    result = data.copy()
    result["短均线"] = result["收盘"].rolling(short).mean()
    result["长均线"] = result["收盘"].rolling(long).mean()
    # 收盘后生成目标仓位，下一交易日开盘执行。
    result["收盘信号"] = (result["短均线"] > result["长均线"]).astype(int)
    result["开盘后仓位"] = result["收盘信号"].shift(1, fill_value=0).astype(int)
    previous_position = result["开盘后仓位"].shift(1, fill_value=0)
    result["调仓"] = result["开盘后仓位"] - previous_position

    # 隔夜收益归原仓位，开盘调仓并扣费，日内收益归新仓位。
    overnight = (result["开盘"] / result["收盘"].shift(1) - 1).fillna(0)
    intraday = result["收盘"] / result["开盘"] - 1
    daily_factor = (1 + previous_position * overnight) * (1 - result["调仓"].abs() * fee) * (1 + result["开盘后仓位"] * intraday)
    result["策略净值"] = daily_factor.cumprod()
    result["基准净值"] = result["收盘"] / result["收盘"].iloc[0]
    return result


def metrics(nav):
    periods = len(nav) - 1
    annual_return = (nav.iloc[-1] / nav.iloc[0]) ** (252 / periods) - 1
    daily = nav.pct_change().dropna()
    volatility = daily.std() * (252 ** 0.5)
    sharpe = daily.mean() / daily.std() * (252 ** 0.5) if daily.std() > 0 else float("nan")
    drawdown = (nav / nav.cummax() - 1).min()
    return annual_return, volatility, sharpe, drawdown


def main():
    args = parse_args()
    try:
        data = load_prices(args)
        result = backtest(data, args.short, args.long, args.fee)
    except (ValueError, OSError, RuntimeError) as exc:
        raise SystemExit(f"无法完成回测：{exc}") from exc
    except Exception as exc:
        raise SystemExit(f"数据获取失败：{exc}。请检查网络、升级 AKShare 或使用 --csv。") from exc

    latest = result.iloc[-1]
    current = int(latest["开盘后仓位"])
    target = int(latest["收盘信号"])
    action = {(-1): "下一交易日开盘转为空仓", 0: "下一交易日维持当前仓位", 1: "下一交易日开盘转为满仓"}[target - current]
    print(f"数据区间：{result['日期'].iloc[0]:%Y-%m-%d} 至 {latest['日期']:%Y-%m-%d}，共 {len(result)} 个交易日")
    print(f"最新收盘：{latest['收盘']:.2f}，{args.short} 日均线：{latest['短均线']:.2f}，{args.long} 日均线：{latest['长均线']:.2f}")
    print(f"当前模拟仓位：{current * 100}%；收盘目标：{target * 100}%；{action}")
    print(f"单边成本：{args.fee:.2%}；调仓次数：{int(result['调仓'].abs().sum())}")
    print("项目          累计收益      年化收益      年化波动      夏普比率      最大回撤")
    for label, column in [("策略", "策略净值"), ("基准", "基准净值")]:
        nav = result[column]
        annual, volatility, sharpe, drawdown = metrics(nav)
        print(f"{label:<8} {nav.iloc[-1] - 1:>10.2%} {annual:>12.2%} {volatility:>12.2%} {sharpe:>12.2f} {drawdown:>12.2%}")
    if args.output:
        result.to_csv(args.output, index=False, encoding="utf-8-sig", float_format="%.8f")
        print(f"每日结果已保存：{args.output}")


if __name__ == "__main__":
    main()
