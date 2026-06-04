---
name: chanlun-stock-analyzer
description: Analyze a stock using Chanlun (缠论) and return buy/sell points and plot.
metadata:
  short-description: Chanlun stock analysis
---

# Chanlun Stock Analyzer

This skill uses the `chan.py` library to perform Chanlun (缠论) analysis on stocks. It automatically calculates Bi (笔), Segments (线段), Zhongshu (中枢), and Buy/Sell Points.

## Prerequisites

- Python 3.11+
- The following Python libraries installed:
  ```bash
  pip install akshare pandas matplotlib mplfinance
  ```

## Workflow

1. Use the provided Python script `scripts/analyze.py` to analyze a stock.
2. The script expects standard parameters:
   - `--code`: The stock code (e.g., `sz.000001` or `sh.600000`). For A-shares, use `baostock` format.
   - `--begin_time`: Start date, e.g., `2023-01-01`.
   - `--end_time`: End date, e.g., `2024-01-01` (optional).
   - `--data_src`: Data source, defaults to `baostock`. Can be `akshare` if modified.
   - `--out`: Output image path.
3. Once the command completes, view the output image for the Chanlun elements (Bi, Segments, Zhongshu, and Buy/Sell Points).
4. Parse the standard output to report the latest Buy/Sell Points to the user.

## Instructions for Codex

When the user asks to analyze a stock using Chanlun:
1. Ensure the required Python packages are installed (if not, suggest installing them or use `require_escalated` to run the pip install).
2. Run `export MPLCONFIGDIR=/tmp/matplotlib_cache && /Users/xiwang/Documents/stock/chanlun-skill/venv/bin/python /Users/xiwang/Documents/stock/chanlun-skill/scripts/analyze.py --code <stock_code> --begin_time <date> --out <image_path>`.
3. Display the resulting `<image_path>` to the user.
4. Summarize the terminal output, focusing on the latest Buy/Sell Points (if any are `is_sure=True` or near the end).
