import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib

# 日本語フォントを明示的に指定（Windowsの場合）
matplotlib.rcParams['font.family'] = 'Meiryo'  # 'Yu Gothic', 'MS Gothic' なども可
matplotlib.rcParams['axes.unicode_minus'] = False  # マイナス記号の文字化け防止

def main():
    # データ読み込み
    gdp_df = pd.read_excel("GDP_2017.xlsx")
    guests_df = pd.read_excel("3rd.xlsx")

    # 「都道府県」列で内部結合
    merged = pd.merge(gdp_df, guests_df, on="都道府県", how="inner")

    # 結果を保存
    merged.to_excel("2015.xlsx", index=False)

    # 都道府県ごとに宿泊者数とGDPを折れ線グラフで比較
    merged_sorted = merged.sort_values("外国人延べ宿泊者数", ascending=False)

    plt.figure(figsize=(14, 7))
    plt.plot(merged_sorted["都道府県"], merged_sorted["第三次産業"], marker='o', label="外国人延べ宿泊者数", color="royalblue")
    plt.plot(merged_sorted["都道府県"], merged_sorted["県内総生産（支出側）（実質）"], marker='s', label="県内総生産（支出側）（実質）", color="orange")

    plt.xlabel("都道府県", fontsize=12)
    plt.ylabel("値", fontsize=12)
    plt.title("都道府県別 外国人延べ宿泊者数とGDP(2017年)", fontsize=14)
    plt.xticks(rotation=90)
    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()