#!/usr/bin/env python3
"""NVDA 第三、四轮探索，以全区间累计收益筛选，复用原回测口径。"""

import argparse
import json
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

from nvda_strategy import RULES, backtest, load_prices, make_signal, performance


def candidates(round_number=3):
    result = [(rule, "previous", {"rule": rule}) for rule in RULES]
    for stop in (0.10, 0.15, 0.20, 0.25):
        for window in (10, 20, 50):
            result.append((f"trailing_{int(stop * 100)}_sma_{window}", "trailing", {"stop": stop, "window": window}))
    for window in (63, 126, 252):
        for limit in (0.10, 0.15, 0.20):
            result.append((f"drawdown_{window}_{int(limit * 100)}", "drawdown", {"window": window, "limit": limit}))
    for window in (10, 20, 50):
        result.append((f"ema_{window}", "ema", {"window": window}))
    for fast, slow, smooth in ((12, 26, 9), (8, 21, 9), (20, 50, 10)):
        result.append((f"macd_{fast}_{slow}_{smooth}", "macd", {"fast": fast, "slow": slow, "smooth": smooth}))
    for band in (1.5, 2.0):
        for exit_band in (0, 2):
            for trend in (False, True):
                result.append((f"bollinger_20_{band}_exit_{exit_band}_trend_{int(trend)}", "bollinger", {"band": band, "exit_band": exit_band, "trend": trend}))
    for enter in (10, 20):
        for exit_ in (70, 90):
            result.append((f"rsi_2_{enter}_{exit_}", "rsi2", {"enter": enter, "exit": exit_}))
    for window in (20, 63, 126):
        result.append((f"momentum_{window}", "momentum", {"window": window}))
    if round_number == 4:
        for window, exits in ((14, (80, 85, 90)), (2, (95, 98, 99))):
            for enter in (30, 50, 70):
                for exit_ in exits:
                    result.append((f"overheat_rsi_{window}_{enter}_{exit_}", "overheat", {"window": window, "enter": enter, "exit": exit_}))
        for window in (5, 10):
            for gain in (0.20, 0.30):
                for days in (3, 5):
                    result.append((f"profit_pause_{window}_{int(gain * 100)}_{days}", "profit_pause", {"window": window, "gain": gain, "days": days}))
    return result


def persistent_signal(enter, exit_):
    signal = pd.Series(np.nan, index=enter.index)
    signal.loc[enter] = 1
    signal.loc[exit_] = 0
    return signal.ffill().fillna(0).astype(int)


def wilder_rsi(close, window):
    change = close.diff()
    gain = change.clip(lower=0)
    loss = -change.clip(upper=0)
    gain.iloc[window] = gain.iloc[1:window + 1].mean()
    loss.iloc[window] = loss.iloc[1:window + 1].mean()
    gain.iloc[:window] = np.nan
    loss.iloc[:window] = np.nan
    average_gain = gain.ewm(alpha=1 / window, adjust=False).mean()
    average_loss = loss.ewm(alpha=1 / window, adjust=False).mean()
    rsi = 100 - 100 / (1 + average_gain / average_loss)
    return rsi.mask((average_gain == 0) & (average_loss == 0), 50)


def experiment_signal(prices, family, parameters):
    close = prices["close"]
    if family == "previous":
        return make_signal(prices, parameters["rule"])
    if family == "trailing":
        average = close.rolling(parameters["window"]).mean()
        position, peak = 0, 0.0
        positions = []
        for price, threshold in zip(close, average):
            if position:
                peak = max(peak, price)
                if price < peak * (1 - parameters["stop"]):
                    position = 0
            elif price > threshold:
                position, peak = 1, price
            positions.append(position)
        return pd.Series(positions, index=prices.index)
    if family == "drawdown":
        peak = close.rolling(parameters["window"]).max()
        return (close >= peak * (1 - parameters["limit"])).astype(int)
    if family == "ema":
        average = close.ewm(span=parameters["window"], adjust=False, min_periods=parameters["window"]).mean()
        return (close > average).astype(int)
    if family == "macd":
        fast = close.ewm(span=parameters["fast"], adjust=False).mean()
        slow = close.ewm(span=parameters["slow"], adjust=False).mean()
        macd = fast - slow
        threshold = macd.ewm(span=parameters["smooth"], adjust=False).mean()
        return (macd > threshold).astype(int)
    if family == "bollinger":
        average = close.rolling(20).mean()
        deviation = close.rolling(20).std()
        enter = close < average - parameters["band"] * deviation
        exit_ = close > average + parameters["exit_band"] * deviation
        if parameters["trend"]:
            long_average = close.rolling(200).mean()
            enter &= close > long_average
            exit_ |= close < long_average
        return persistent_signal(enter, exit_)
    if family == "rsi2":
        rsi = wilder_rsi(close, 2)
        return persistent_signal(rsi < parameters["enter"], rsi > parameters["exit"])
    if family == "overheat":
        rsi = wilder_rsi(close, parameters["window"])
        return persistent_signal(rsi < parameters["enter"], rsi > parameters["exit"])
    if family == "profit_pause":
        gain = close / close.shift(parameters["window"]) - 1
        remaining = 0
        positions = []
        for value in gain:
            if remaining > 0:
                remaining -= 1
            elif value > parameters["gain"]:
                remaining = parameters["days"]
            positions.append(int(remaining == 0))
        return pd.Series(positions, index=prices.index)
    if family == "momentum":
        return (close > close.shift(parameters["window"])).astype(int)
    raise ValueError(f"未知规则类别 {family}")


def run(prices, end, fee, output_dir, round_number=3, fixed_rule=None, symbol="NVDA"):
    output_dir.mkdir(parents=True, exist_ok=True)
    proposals = candidates(round_number)
    previous_count = len(RULES) if round_number == 3 else len(candidates(3))
    if fixed_rule:
        proposals = [proposal for proposal in proposals if proposal[0] == fixed_rule]
        if not proposals:
            raise ValueError("指定规则不在当前轮次中")
        previous_count = 0
    # 先记录全部候选和选优口径，再计算表现。
    manifest = {
        "symbol": symbol,
        "round": round_number,
        "selection": "fixed rule" if fixed_rule else "highest full-period cumulative return net of costs, then fewer trades",
        "exploratory": True,
        "previously_tested_candidates": previous_count,
        "new_candidates": 0 if fixed_rule else len(proposals) - previous_count,
        "candidates": [{"name": n, "family": f, "parameters": p} for n, f, p in proposals],
    }
    (output_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    prices.to_csv(output_dir / "prices.csv", index=False)
    hold = pd.Series(1, index=prices.index)
    baseline = backtest(prices, hold, "2024-01-01", end, fee)
    benchmark = performance(baseline)
    rows = []
    for name, family, parameters in proposals:
        signal = experiment_signal(prices, family, parameters)
        result = backtest(prices, signal, "2024-01-01", end, fee)
        row = {"name": name, "family": family, **performance(result)}
        row["excess_pp"] = (row["return"] - benchmark["return"]) * 100
        row["relative_wealth"] = result["nav"].iloc[-1] / baseline["nav"].iloc[-1] - 1
        for year in (2024, 2025, 2026):
            annual = performance(backtest(prices, signal, f"{year}-01-01", min(end, pd.Timestamp(f"{year}-12-31")), fee))
            row[f"return_{year}"] = annual["return"]
        rows.append(row)
    ranking = pd.DataFrame(rows).sort_values(["return", "trades"], ascending=[False, True], kind="stable")
    ranking.to_csv(output_dir / "ranking.csv", index=False)
    winner_name = ranking.iloc[0]["name"]
    _, family, parameters = next(p for p in proposals if p[0] == winner_name)
    winner_signal = experiment_signal(prices, family, parameters)
    winner = backtest(prices, winner_signal, "2024-01-01", end, fee)
    winner["benchmark_nav"] = baseline["nav"]
    winner.to_csv(output_dir / "best_daily.csv", index=False)
    winner.loc[winner["trade"] != 0].to_csv(output_dir / "best_trades.csv", index=False)
    (output_dir / "best.json").write_text(json.dumps({
        "symbol": symbol,
        "name": winner_name, "family": family, "parameters": parameters,
        "fee": fee, "benchmark": benchmark, "performance": performance(winner),
        "last_date": str(prices["date"].iloc[-1].date()),
        "next_target": int(winner_signal.iloc[-1]), "exploratory": True,
        "selection_mode": "fixed" if fixed_rule else "full_period_search",
        "beats_benchmark_return": bool(winner["nav"].iloc[-1] > baseline["nav"].iloc[-1]),
    }, ensure_ascii=False, indent=2) + "\n")
    print("基准", benchmark)
    print("候选数", len(proposals), "超过基准数量", int((ranking["excess_pp"] > 0).sum()))
    print(ranking.head(15).to_string(index=False))


def main():
    now = datetime.now(ZoneInfo("America/New_York"))
    completed_date = now.date() if now.hour >= 16 else now.date() - timedelta(days=1)
    parser = argparse.ArgumentParser(description="NVDA 简单策略第三、四轮探索")
    parser.add_argument("--symbol", type=str.upper, choices=("NVDA", "MSFT", "GOOG"), default="NVDA", help="股票代码，默认 NVDA")
    parser.add_argument("--csv", type=Path, help="上一版程序导出的仅拆股复权日线")
    parser.add_argument("--end", default=completed_date.isoformat())
    parser.add_argument("--fee", type=float, default=0.001)
    parser.add_argument("--round", type=int, choices=(3, 4), default=4)
    parser.add_argument("--rule", choices=[proposal[0] for proposal in candidates(4)], help="固定规则，跳过选优")
    parser.add_argument("--output-dir", type=Path, help="默认按股票代码和轮次建立输出目录")
    args = parser.parse_args()
    if not 0 <= args.fee < 1:
        parser.error("fee 必须在 [0, 1) 范围内")
    end = pd.Timestamp(args.end)
    if end > pd.Timestamp(completed_date):
        parser.error("结束日期不能晚于已完成的美股交易日历日期")
    try:
        prices = load_prices(args.csv, end, args.symbol)
        output_dir = args.output_dir or Path(f"{args.symbol.lower()}-round{args.round}")
        run(prices, end, args.fee, output_dir, args.round, args.rule, args.symbol)
    except Exception as exc:
        raise SystemExit(f"研究失败：{exc}") from exc


if __name__ == "__main__":
    main()
