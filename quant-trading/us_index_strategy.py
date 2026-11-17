#!/usr/bin/env python3
"""纳斯达克综合指数与道琼斯工业平均指数的同参数规则探索。"""

import argparse
import json
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

from nvda_experiments import candidates, experiment_signal, persistent_signal
from nvda_strategy import backtest, performance

INDEXES = ("IXIC", "DJI")


def index_candidates():
    proposals = candidates(4)
    for window in (5, 10, 20):
        for gain in (0.03, 0.05, 0.08, 0.10):
            for days in (2, 3, 5):
                proposals.append((f"index_pause_{window}_{int(gain * 100)}_{days}", "profit_pause", {"window": window, "gain": gain, "days": days}))
    for window in (20, 50, 100, 200):
        for band in (0.01, 0.02):
            if window == 200 and band == 0.02:
                continue  # 已包含在旧规则中。
            proposals.append((f"sma_band_{window}_{int(band * 100)}", "average_band", {"window": window, "band": band}))
    for stop in (0.05, 0.08):
        for window in (20, 50):
            proposals.append((f"index_trailing_{int(stop * 100)}_{window}", "trailing", {"stop": stop, "window": window}))
    for enter in (50, 60, 70):
        for exit_ in (70, 75, 80):
            if enter >= exit_ or (exit_ == 80 and enter in (50, 70)):
                continue
            proposals.append((f"index_rsi_14_{enter}_{exit_}", "overheat", {"window": 14, "enter": enter, "exit": exit_}))
    for window in (20, 63, 126):
        for limit in (0.03, 0.05, 0.08):
            proposals.append((f"index_drawdown_{window}_{int(limit * 100)}", "drawdown", {"window": window, "limit": limit}))
    return proposals


def signal_for(prices, family, parameters):
    if family == "average_band":
        average = prices["close"].rolling(parameters["window"]).mean()
        enter = prices["close"] > average * (1 + parameters["band"])
        exit_ = prices["close"] < average * (1 - parameters["band"])
        return persistent_signal(enter, exit_)
    return experiment_signal(prices, family, parameters)


def load_index(symbol, end, data_dir):
    if data_dir:
        prices = pd.read_csv(data_dir / f"{symbol.lower()}-prices.csv", parse_dates=["date"])
    else:
        import akshare as ak
        prices = ak.index_us_stock_sina(symbol=f".{symbol}")
        prices["date"] = pd.to_datetime(prices["date"])
    prices = prices.loc[prices["date"].between("2014-01-01", end), ["date", "open", "close"]].copy()
    # 新浪道指数据含 2016 年感恩节填充行，当日美国股票市场休市。
    prices = prices.loc[prices["date"] != pd.Timestamp("2016-11-24")]
    prices = prices.sort_values("date").reset_index(drop=True)
    for column in ("open", "close"):
        prices[column] = pd.to_numeric(prices[column], errors="raise")
    if prices["date"].isna().any() or prices["date"].duplicated().any():
        raise ValueError(f"{symbol} 日期缺失或重复")
    if not np.isfinite(prices[["open", "close"]]).all().all() or (prices[["open", "close"]] <= 0).any().any():
        raise ValueError(f"{symbol} 存在无效价格")
    if len(prices.loc[prices["date"] < "2015-01-01"]) < 250:
        raise ValueError(f"{symbol} 缺少 2014 年预热数据")
    if len(prices.loc[prices["date"] >= "2024-01-01"]) < 500:
        raise ValueError(f"{symbol} 缺少主要比较区间的数据")
    return prices


def run(prices_by_symbol, end, fee, output_dir, fixed_rule=None):
    output_dir.mkdir(parents=True, exist_ok=True)
    proposals = index_candidates()
    if fixed_rule:
        proposals = [proposal for proposal in proposals if proposal[0] == fixed_rule]
        if not proposals:
            raise ValueError("未知固定规则")
    manifest = {
        "indexes": list(INDEXES), "start": "2024-01-01", "end": str(end.date()),
        "fee": fee, "exploratory": True,
        "selection": "fixed rule" if fixed_rule else "maximize the smaller terminal relative wealth excess across two indexes, then fewer trades",
        "success": "net cumulative return strictly beats each index's buy-and-hold",
        "candidates": [{"name": n, "family": f, "parameters": p} for n, f, p in proposals],
    }
    (output_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    baselines = {}
    for symbol, prices in prices_by_symbol.items():
        prices.to_csv(output_dir / f"{symbol.lower()}-prices.csv", index=False)
        hold = pd.Series(1, index=prices.index)
        baselines[symbol] = performance(backtest(prices, hold, "2024-01-01", end, fee))
    rows = []
    for name, family, parameters in proposals:
        row = {"name": name, "family": family, "total_trades": 0}
        for symbol, prices in prices_by_symbol.items():
            signal = signal_for(prices, family, parameters)
            perf = performance(backtest(prices, signal, "2024-01-01", end, fee))
            row.update({f"{symbol}_{key}": value for key, value in perf.items()})
            row[f"{symbol}_relative_wealth"] = (1 + perf["return"]) / (1 + baselines[symbol]["return"]) - 1
            row["total_trades"] += perf["trades"]
        row["worst_relative_wealth"] = min(row[f"{symbol}_relative_wealth"] for symbol in INDEXES)
        row["both_beat"] = row["worst_relative_wealth"] > 1e-10
        rows.append(row)
    ranking = pd.DataFrame(rows).sort_values(["worst_relative_wealth", "total_trades"], ascending=[False, True], kind="stable")
    ranking.to_csv(output_dir / "ranking.csv", index=False)
    winner_name = ranking.iloc[0]["name"]
    _, family, parameters = next(proposal for proposal in proposals if proposal[0] == winner_name)
    summaries = []
    for symbol, prices in prices_by_symbol.items():
        signal = signal_for(prices, family, parameters)
        hold = pd.Series(1, index=prices.index)
        result = backtest(prices, signal, "2024-01-01", end, fee)
        baseline = backtest(prices, hold, "2024-01-01", end, fee)
        result["benchmark_nav"] = baseline["nav"]
        result.to_csv(output_dir / f"{symbol.lower()}-daily.csv", index=False)
        result.loc[result["trade"] != 0].to_csv(output_dir / f"{symbol.lower()}-trades.csv", index=False)
        for period, start, stop in [("full", "2024-01-01", end), ("earlier", "2015-01-01", "2023-12-31")]:
            for label, sig in [(winner_name, signal), ("buy_and_hold", hold)]:
                perf = performance(backtest(prices, sig, start, stop, fee))
                summaries.append({"symbol": symbol, "period": period, "rule": label, **perf})
    pd.DataFrame(summaries).to_csv(output_dir / "summary.csv", index=False)
    (output_dir / "best.json").write_text(json.dumps({
        "name": winner_name, "family": family, "parameters": parameters,
        "both_beat": bool(ranking.iloc[0]["both_beat"]), "fee": fee,
        "baselines": baselines, "exploratory": True,
    }, ensure_ascii=False, indent=2) + "\n")
    print("候选数量", len(proposals), "两个指数同时跑赢的数量", int(ranking["both_beat"].sum()))
    print("基准", baselines)
    print(ranking[["name", "IXIC_return", "DJI_return", "IXIC_relative_wealth", "DJI_relative_wealth", "total_trades", "both_beat"]].head(15).to_string(index=False))
    print("所选规则", winner_name, parameters)
    print(pd.DataFrame(summaries).to_string(index=False))


def main():
    now = datetime.now(ZoneInfo("America/New_York"))
    completed = now.date() if now.hour >= 16 else now.date() - timedelta(days=1)
    parser = argparse.ArgumentParser(description="纳斯达克综合指数与道琼斯工业平均指数的同参数规则探索")
    parser.add_argument("--end", default=completed.isoformat())
    parser.add_argument("--fee", type=float, default=0.001)
    parser.add_argument("--data-dir", type=Path, help="包含 ixic-prices.csv 和 dji-prices.csv 的目录")
    parser.add_argument("--rule", choices=[proposal[0] for proposal in index_candidates()], help="固定规则，跳过搜索")
    parser.add_argument("--output-dir", type=Path, default=Path("us-index-results"))
    args = parser.parse_args()
    if not 0 <= args.fee < 1:
        parser.error("fee 必须在 [0, 1) 范围内")
    end = pd.Timestamp(args.end)
    if end > pd.Timestamp(completed):
        parser.error("结束日期不能晚于已完成的美股交易日历日期")
    try:
        prices_by_symbol = {symbol: load_index(symbol, end, args.data_dir) for symbol in INDEXES}
        for symbol in INDEXES:
            if prices_by_symbol[symbol]["date"].iloc[-1] != end:
                raise ValueError(f"{symbol} 最新行情未覆盖指定日期，请核对数据更新和交易日")
        run(prices_by_symbol, end, args.fee, args.output_dir, args.rule)
    except Exception as exc:
        raise SystemExit(f"研究失败：{exc}") from exc


if __name__ == "__main__":
    main()
