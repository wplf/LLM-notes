#!/usr/bin/env python3
"""NVDA 简单规则研究。价格 CSV 为仅拆股复权的 date/open/close 日线。"""

import argparse
import json
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd


ROUND_ONE = (
    "dual_ma_20_60", "sma_100", "sma_200", "sma_200_band_2pct",
    "breakout_120_60", "rsi_14_30_70",
)
RULES = ROUND_ONE + ("dual_ma_10_30", "breakout_20_10", "rsi_14_45_65")


def load_prices(csv_path, end, symbol="NVDA"):
    if csv_path:
        prices = pd.read_csv(csv_path, parse_dates=["date"])
    else:
        import akshare as ak

        prices = ak.stock_us_hist(
            symbol=f"105.{symbol}", start_date="20220101",
            end_date=end.strftime("%Y%m%d"), adjust="",
        ).rename(columns={"日期": "date", "开盘": "open", "收盘": "close"})
        prices["date"] = pd.to_datetime(prices["date"])
        # 仅使用拆股比例，不使用新浪的现金股息加减调整项。
        factors = ak.stock_us_daily(symbol=symbol, adjust="qfq-factor")
        factors["date"] = pd.to_datetime(factors["date"])
        factors["qfq_factor"] = pd.to_numeric(factors["qfq_factor"])
        prices = pd.merge_asof(
            prices.sort_values("date"),
            factors[["date", "qfq_factor"]].sort_values("date"), on="date",
        )
        prices[["open", "close"]] = prices[["open", "close"]].mul(prices["qfq_factor"], axis=0)

    prices = prices.loc[prices["date"] <= end, ["date", "open", "close"]].copy()
    prices = prices.sort_values("date").reset_index(drop=True)
    for column in ("open", "close"):
        prices[column] = pd.to_numeric(prices[column], errors="raise")
    if prices["date"].isna().any() or prices["date"].duplicated().any():
        raise ValueError("交易日期缺失或重复")
    if not np.isfinite(prices[["open", "close"]]).all().all() or (prices[["open", "close"]] <= 0).any().any():
        raise ValueError("价格必须为有限的正数")
    if len(prices.loc[prices["date"] < "2024-01-01"]) < 200:
        raise ValueError("需要至少 200 个 2024 年以前的交易日用于指标预热")
    if len(prices.loc[prices["date"] >= "2026-01-01"]) < 20:
        raise ValueError("需要至少 20 个 2026 年测试交易日")
    return prices


def make_signal(prices, rule):
    """收盘目标仓位。每个信号只依赖当前及此前的数据。"""
    close = prices["close"]
    if rule in ("dual_ma_20_60", "dual_ma_10_30"):
        short, long = (20, 60) if rule == "dual_ma_20_60" else (10, 30)
        return (close.rolling(short).mean() > close.rolling(long).mean()).astype(int)
    if rule in ("sma_100", "sma_200"):
        window = 100 if rule == "sma_100" else 200
        return (close > close.rolling(window).mean()).astype(int)
    if rule == "sma_200_band_2pct":
        average = close.rolling(200).mean()
        enter, exit_ = close > average * 1.02, close < average * 0.98
    elif rule in ("breakout_120_60", "breakout_20_10"):
        # 阈值不包含当前交易日。
        entry_window, exit_window = (120, 60) if rule == "breakout_120_60" else (20, 10)
        enter = close > close.shift(1).rolling(entry_window).max()
        exit_ = close < close.shift(1).rolling(exit_window).min()
    elif rule in ("rsi_14_30_70", "rsi_14_45_65"):
        change = close.diff()
        gain = change.clip(lower=0)
        loss = -change.clip(upper=0)
        # Wilder RSI 以最初 14 次变动的均值初始化，之后递推。
        gain.iloc[14] = gain.iloc[1:15].mean()
        loss.iloc[14] = loss.iloc[1:15].mean()
        gain.iloc[:14] = np.nan
        loss.iloc[:14] = np.nan
        average_gain = gain.ewm(alpha=1 / 14, adjust=False).mean()
        average_loss = loss.ewm(alpha=1 / 14, adjust=False).mean()
        rsi = 100 - 100 / (1 + average_gain / average_loss)
        rsi = rsi.mask((average_gain == 0) & (average_loss == 0), 50)
        entry_level, exit_level = (30, 70) if rule == "rsi_14_30_70" else (45, 65)
        enter, exit_ = rsi < entry_level, rsi > exit_level
    else:
        raise ValueError(f"未知规则 {rule}")

    # 阈值之间维持原目标仓位。
    target = pd.Series(np.nan, index=prices.index)
    target.loc[enter] = 1
    target.loc[exit_] = 0
    return target.ffill().fillna(0).astype(int)


def backtest(prices, signal, start, end, fee):
    result = prices.copy()
    result["signal"] = signal
    result["position"] = signal.shift(1, fill_value=0)
    result["overnight"] = prices["open"] / prices["close"].shift(1) - 1
    result = result.loc[result["date"].between(start, end)].copy()
    if result.empty:
        raise ValueError("回测区间没有行情")
    # 每个评估区间从相同的现金本金开始，按前一日已知信号在首日开盘建仓。
    previous = result["position"].shift(1, fill_value=0)
    result["trade"] = result["position"] - previous
    intraday = result["close"] / result["open"] - 1
    result["return"] = (
        (1 + previous * result["overnight"].fillna(0))
        * (1 - result["trade"].abs() * fee)
        * (1 + result["position"] * intraday) - 1
    )
    result["nav"] = (1 + result["return"]).cumprod()
    return result


def performance(result):
    nav = result["nav"]
    running_peak = nav.cummax().clip(lower=1)
    drawdown = float((nav / running_peak - 1).min())
    annual = float(nav.iloc[-1] ** (252 / len(result)) - 1)
    std = result["return"].std()
    sharpe = float(result["return"].mean() / std * np.sqrt(252)) if std > 0 else 0.0
    calmar = annual / abs(drawdown) if drawdown < 0 else 0.0
    return {
        "return": float(nav.iloc[-1] - 1), "annual_return": annual,
        "max_drawdown": drawdown, "sharpe": sharpe, "calmar": calmar,
        "trades": int(result["trade"].abs().sum()),
        "exposure": float(result["position"].mean()),
    }


def choose_rule(prices, fee, candidates=RULES):
    """仅根据 2024 训练和 2025 验证选择规则，函数不评估 2026 表现。"""
    rows = []
    baseline_signal = pd.Series(1, index=prices.index)
    train_baseline = performance(backtest(prices, baseline_signal, "2024-01-01", "2024-12-31", fee))
    for rule in candidates:
        # 选择阶段完全排除 2026 行情。
        development = prices.loc[prices["date"] < "2026-01-01"]
        signal = make_signal(development, rule)
        train = performance(backtest(development, signal, "2024-01-01", "2024-12-31", fee))
        validation = performance(backtest(development, signal, "2025-01-01", "2025-12-31", fee))
        eligible = train["return"] > 0 and train["max_drawdown"] >= train_baseline["max_drawdown"] - 1e-12
        rows.append({
            "rule": rule, "eligible": eligible,
            **{f"train_{k}": v for k, v in train.items()},
            **{f"validation_{k}": v for k, v in validation.items()},
        })
    table = pd.DataFrame(rows)
    eligible = table.loc[table["eligible"]]
    if eligible.empty:
        raise ValueError("候选均未通过训练筛选，无法选出策略")
    ranked = eligible.sort_values(["validation_calmar", "validation_trades"], ascending=[False, True], kind="stable")
    return str(ranked.iloc[0]["rule"]), table


def main():
    now = datetime.now(ZoneInfo("America/New_York"))
    completed_date = now.date() if now.hour >= 16 else now.date() - timedelta(days=1)
    parser = argparse.ArgumentParser(description="NVDA 2024 年以来的简单策略研究")
    parser.add_argument("--csv", type=Path, help="已仅拆股复权的 date/open/close CSV")
    parser.add_argument("--end", default=completed_date.isoformat(), help="结束日期 YYYY-MM-DD")
    parser.add_argument("--fee", type=float, default=0.001, help="单边成本比例，默认 0.1%%")
    parser.add_argument("--rule", choices=RULES, help="指定规则，省略则用训练及验证区间选择")
    parser.add_argument("--round", type=int, choices=(1, 2), default=2, help="研究轮次，第二轮为探索性研究")
    parser.add_argument("--output-dir", type=Path, default=Path("nvda-results"))
    args = parser.parse_args()
    if not 0 <= args.fee < 1:
        parser.error("fee 必须在 [0, 1) 范围内")
    end = pd.Timestamp(args.end)
    if end > pd.Timestamp(completed_date):
        parser.error("结束日期不能晚于最近已完成的美股交易日历日期")
    try:
        prices = load_prices(args.csv, end)
        args.output_dir.mkdir(parents=True, exist_ok=True)
        prices.to_csv(args.output_dir / "prices.csv", index=False)
        if args.rule:
            selected = args.rule
        else:
            selected, candidates = choose_rule(prices, args.fee, ROUND_ONE if args.round == 1 else RULES)
            candidates.to_csv(args.output_dir / "iterations.csv", index=False)
            print(candidates[["rule", "eligible", "train_return", "validation_return", "validation_max_drawdown", "validation_calmar"]].to_string(index=False))
        signal = make_signal(prices, selected)
        hold = pd.Series(1, index=prices.index)
        summaries = []
        for period, start in [("full", "2024-01-01"), ("test", "2026-01-01")]:
            strategy = backtest(prices, signal, start, end, args.fee)
            baseline = backtest(prices, hold, start, end, args.fee)
            strategy["benchmark_nav"] = baseline["nav"]
            strategy.to_csv(args.output_dir / f"{period}_daily.csv", index=False)
            strategy.loc[strategy["trade"] != 0].to_csv(args.output_dir / f"{period}_trades.csv", index=False)
            for name, frame in [(selected, strategy), ("buy_and_hold", baseline)]:
                summaries.append({"period": period, "rule": name, **performance(frame)})
        summary = pd.DataFrame(summaries)
        summary.to_csv(args.output_dir / "summary.csv", index=False)
        test_strategy, test_baseline = summaries[-2], summaries[-1]
        passed = (
            test_strategy["sharpe"] > test_baseline["sharpe"]
            and test_strategy["max_drawdown"] > test_baseline["max_drawdown"]
        )
        (args.output_dir / "selection.json").write_text(json.dumps({
            "selected": selected, "fee": args.fee, "last_date": str(prices["date"].iloc[-1].date()),
            "last_close": float(prices["close"].iloc[-1]), "next_target": int(signal.iloc[-1]),
            "round": args.round, "passed_test_criteria": passed,
            "test_is_exploratory": args.round == 2,
        }, ensure_ascii=False, indent=2) + "\n")
        print("\n选定规则", selected)
        print(summary.to_string(index=False))
        print("检验结论", "达到所设收益风险标准" if passed else "未达到所设收益风险标准")
        if args.round == 2:
            print("第二轮 2026 年结果为探索性检验，历史测试区间已经在第一轮使用过")
        print("最新数据日期", prices["date"].iloc[-1].date(), "收盘", prices["close"].iloc[-1], "下一交易日目标仓位", signal.iloc[-1])
        print("输出目录", args.output_dir.resolve())
    except Exception as exc:
        raise SystemExit(f"研究失败：{exc}") from exc


if __name__ == "__main__":
    main()
