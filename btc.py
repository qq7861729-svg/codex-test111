#!/usr/bin/env python3
"""查詢 Binance 現貨 BTCUSDT 最新價格。"""

from __future__ import annotations

import json
import urllib.error
import urllib.request


def get_btc_price() -> float:
    """從 Binance API 取得 BTCUSDT 最新價格。"""
    url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"

    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        raise RuntimeError(f"無法連線 Binance API：{exc}") from exc

    if "price" not in data:
        raise RuntimeError(f"API 回傳格式異常：{data}")

    return float(data["price"])


def main() -> None:
    price = get_btc_price()
    print(f"Binance BTC/USDT 即時價格：{price:,.2f}")


if __name__ == "__main__":
    main()
