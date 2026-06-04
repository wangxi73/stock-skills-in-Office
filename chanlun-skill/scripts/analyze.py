import sys
import os
import argparse

# Add the cloned chan_py repo to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'chan_py'))

try:
    from Chan import CChan
    from ChanConfig import CChanConfig
    from Common.CEnum import AUTYPE, DATA_SRC, KL_TYPE
    from Plot.PlotDriver import CPlotDriver
except ImportError as e:
    print(f"Error importing chan.py: {e}")
    sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Chanlun Stock Analyzer")
    parser.add_argument('--code', type=str, required=True, help="Stock code, e.g. sz.000001")
    parser.add_argument('--begin_time', type=str, default="2022-01-01", help="Begin time")
    parser.add_argument('--end_time', type=str, default=None, help="End time")
    parser.add_argument('--out', type=str, default="chanlun_output.png", help="Output plot image path")
    args = parser.parse_args()

    # Configure Chan.py
    config = CChanConfig({
        "bi_strict": True,
        "trigger_step": False,
        "skip_step": 0,
        "divergence_rate": float("inf"),
        "bsp2_follow_1": False,
        "bsp3_follow_1": False,
        "min_zs_cnt": 0,
        "bs1_peak": False,
        "macd_algo": "peak",
        "bs_type": '1,2,3a,1p,2s,3b',
        "print_warning": True,
        "zs_algo": "normal",
    })

    # Plot Configuration
    plot_config = {
        "plot_kline": True,
        "plot_kline_combine": True,
        "plot_bi": True,
        "plot_seg": True,
        "plot_eigen": False,
        "plot_zs": True,
        "plot_macd": True,
        "plot_mean": False,
        "plot_channel": False,
        "plot_bsp": True,
        "plot_extrainfo": False,
        "plot_demark": False,
        "plot_marker": False,
        "plot_rsi": False,
        "plot_kdj": False,
    }

    plot_para = {
        "figure": {
            "x_range": 200,
        }
    }

    print(f"Analyzing {args.code} from {args.begin_time}...")
    try:
        chan = CChan(
            code=args.code,
            begin_time=args.begin_time,
            end_time=args.end_time,
            data_src=DATA_SRC.BAO_STOCK,
            lv_list=[KL_TYPE.K_DAY],
            config=config,
            autype=AUTYPE.QFQ,
        )
    except Exception as e:
        print(f"Failed to analyze data: {e}")
        sys.exit(1)

    # Output analysis results
    kl_data = chan.kl_datas[KL_TYPE.K_DAY]
    
    # Extract Latest Buy/Sell Points
    bsp_list = kl_data.bs_point_lst.get_latest_bsp(5)
    if bsp_list:
        print("\n--- Recent Buy/Sell Points ---")
        for bsp in bsp_list[-5:]:
            date_str = bsp.klu.time.to_str()
            buy_or_sell = "BUY" if bsp.is_buy else "SELL"
            types_str = ",".join(str(t) for t in bsp.type)
            print(f"Date: {date_str}, Action: {buy_or_sell}, Type: {types_str}")
    else:
        print("\nNo recent Buy/Sell Points found.")

    # Plot
    plot_driver = CPlotDriver(
        chan,
        plot_config=plot_config,
        plot_para=plot_para,
    )
    plot_driver.save2img(args.out)
    print(f"\nSaved analysis plot to {args.out}")

if __name__ == "__main__":
    main()
