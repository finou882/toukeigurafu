import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager

# 日本語フォントを明示的に指定（Windowsの場合）
plt.rcParams['font.family'] = 'Meiryo'  # 'Yu Gothic', 'MS Gothic' なども可
plt.rcParams['axes.unicode_minus'] = False  # マイナス記号の文字化け防止


def load_excel_files(file1_path, file2_path, file3_path):
    """
    3つのExcelファイルを読み込む
    
    Args:
        file1_path (str): 第1次産業のExcelファイルパス
        file2_path (str): 第2次産業のExcelファイルパス  
        file3_path (str): 第3次産業のExcelファイルパス
    
    Returns:
        tuple: (df1, df2, df3) 各産業のDataFrame
    """
    df1 = pd.read_excel(file1_path)
    df2 = pd.read_excel(file2_path)
    df3 = pd.read_excel(file3_path)
    
    return df1, df2, df3

def merge_industry_data(df1, df2, df3):
    """
    3つの産業データを結合して統合データフレームを作成
    
    Args:
        df1, df2, df3: 各産業のDataFrame
    
    Returns:
        pd.DataFrame: 統合されたデータフレーム
    """
    # 列名を統一（最初の列を'県名'、2番目の列を各産業の値とする）
    df1.columns = ['県名', '第1次産業']
    df2.columns = ['県名', '第2次産業'] 
    df3.columns = ['県名', '第3次産業']
    
    # 県名をキーにしてマージ
    merged_df = df1.merge(df2, on='県名').merge(df3, on='県名')
    
    # 総計を計算
    merged_df['総計'] = merged_df['第1次産業'] + merged_df['第2次産業'] + merged_df['第3次産業']
    
    # 割合を計算
    merged_df['第1次産業_割合'] = (merged_df['第1次産業'] / merged_df['総計']) * 100
    merged_df['第2次産業_割合'] = (merged_df['第2次産業'] / merged_df['総計']) * 100
    merged_df['第3次産業_割合'] = (merged_df['第3次産業'] / merged_df['総計']) * 100
    
    return merged_df

def create_stacked_bar_chart(df, figsize=(20, 12)):
    """
    産業別の積み上げ棒グラフを作成
    
    Args:
        df (pd.DataFrame): 統合されたデータフレーム
        figsize (tuple): 図のサイズ
    """
    # データを総計でソート（降順）
    df_sorted = df.sort_values('総計', ascending=False)
    
    # グラフの設定
    fig, ax = plt.subplots(figsize=figsize)
    
    # 県名
    prefectures = df_sorted['県名']
    
    # 各産業の値（億円単位に変換）
    primary = df_sorted['第1次産業'] / 100  # 百万円→億円
    secondary = df_sorted['第2次産業'] / 100
    tertiary = df_sorted['第3次産業'] / 100
    
    # 色の設定
    colors = ['#2E8B57', '#4682B4', '#DC143C']  # 緑、青、赤
    
    # 積み上げ棒グラフ
    x = np.arange(len(prefectures))
    width = 0.8
    
    # 棒グラフを描画
    bars1 = ax.bar(x, primary, width, label='第1次産業', color=colors[0], alpha=0.8)
    bars2 = ax.bar(x, secondary, width, bottom=primary, label='第2次産業', color=colors[1], alpha=0.8)
    bars3 = ax.bar(x, tertiary, width, bottom=primary + secondary, label='第3次産業', color=colors[2], alpha=0.8)
    
    # 割合を棒の中に表示
    for i, (p, s, t) in enumerate(zip(primary, secondary, tertiary)):
        total = p + s + t
        
        # 第1次産業の割合（棒の下部）
        if p > total * 0.05:  # 5%以上の場合のみ表示
            ax.text(i, p/2, f'{df_sorted.iloc[i]["第1次産業_割合"]:.1f}%', 
                   ha='center', va='center', fontweight='bold', color='white', fontsize=8)
        
        # 第2次産業の割合（棒の中部）
        if s > total * 0.05:  # 5%以上の場合のみ表示
            ax.text(i, p + s/2, f'{df_sorted.iloc[i]["第2次産業_割合"]:.1f}%', 
                   ha='center', va='center', fontweight='bold', color='white', fontsize=8)
        
        # 第3次産業の割合（棒の上部）
        if t > total * 0.05:  # 5%以上の場合のみ表示
            ax.text(i, p + s + t/2, f'{df_sorted.iloc[i]["第3次産業_割合"]:.1f}%', 
                   ha='center', va='center', fontweight='bold', color='white', fontsize=8)
    
    # グラフの設定
    ax.set_xlabel('都道府県', fontsize=12, fontweight='bold')
    ax.set_ylabel('県内総生産額（億円）', fontsize=12, fontweight='bold')
    ax.set_title('都道府県別産業構成（第1次・第2次・第3次産業）\n※棒内の数値は各産業の割合（%）', 
                fontsize=16, fontweight='bold', pad=20)
    
    # X軸の設定
    ax.set_xticks(x)
    ax.set_xticklabels(prefectures, rotation=90, ha='center', fontsize=10)
    
    # Y軸の設定
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:,.0f}'))
    
    # 凡例
    ax.legend(loc='upper right', fontsize=12)
    
    # グリッド
    ax.grid(True, alpha=0.3, axis='y')
    
    # レイアウト調整
    plt.tight_layout()
    
    # グラフを保存
    plt.savefig('産業別県内総生産_積み上げ棒グラフ.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return fig, ax

def display_top_prefectures(df, n=10):
    """
    上位n県のデータを表示
    
    Args:
        df (pd.DataFrame): 統合されたデータフレーム
        n (int): 表示する県数
    """
    df_sorted = df.sort_values('総計', ascending=False).head(n)
    
    print(f"\n=== 県内総生産額 上位{n}都道府県 ===")
    print(f"{'順位':<4} {'都道府県':<8} {'第1次':<10} {'第2次':<12} {'第3次':<12} {'総計':<12}")
    print("=" * 70)
    
    for i, (_, row) in enumerate(df_sorted.iterrows(), 1):
        print(f"{i:<4} {row['県名']:<8} "
              f"{row['第1次産業_割合']:>5.1f}% "
              f"{row['第2次産業_割合']:>8.1f}% "
              f"{row['第3次産業_割合']:>8.1f}% "
              f"{row['総計']/100:>8,.0f}億円")

# メイン実行部分
def main():

        # ファイルパスを指定（実際のファイルパスに変更してください）
        file1_path = "1st.xlsx"  # 第1次産業
        file2_path = "2nd.xlsx"  # 第2次産業  
        file3_path = "3rd.xlsx"  # 第3次産業
        
        print("Excelファイルを読み込み中...")
        df1, df2, df3 = load_excel_files(file1_path, file2_path, file3_path)
        
        print("データを統合中...")
        merged_df = merge_industry_data(df1, df2, df3)
        
        print("グラフを作成中...")
        fig, ax = create_stacked_bar_chart(merged_df)
        
        # 上位10県のデータ表示
        display_top_prefectures(merged_df, 10)
        
        print("\nグラフが正常に作成されました！")
        print("ファイル名: '産業別県内総生産_積み上げ棒グラフ.png'")
        
        return merged_df
# サンプルデータでのテスト用関数

if __name__ == "__main__":
    main()