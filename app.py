import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
#ttkはよりモダンなウイジェットを提供する
#この行にscraper.pyから必要な関数をインポートする
from scraper import get_page_title, get_all_quotes_and_authors, save_data_to_excel,START_URL, OUTPUT_DIR

def create_ui():
    root = tk.Tk()
    root.title("スクレイピングツール")
    root.geometry("800x600") #これはウインドウの初期サイズです
    
    #スクレイピングしたデータを一時的に保管する変数（リスト）
    #この変数は、引用文取得アクションとexcel保存アクションの両方からアクセスできるようにします

    scraped_data = []


    #この空間にUIの各要素を追加します
    #ページのタイトルを表示するラベルの要素↓
    title_label = ttk.Label(root, text="webページのタイトル：　未取得", wraplength=750)
    title_label.pack(pady=10)

    #タイトル取得ボタンのクリックイベントハンドラ↓
    def get_title_action():
        title = get_page_title(START_URL)
        title_label.config(text=f"webページのタイトル：　{title}")

    #タイトル取得ボタンの要素↓
    get_title_button = ttk.Button(root, text="タイトル取得", command=get_title_action)
    get_title_button.pack(pady=5)

    #引用文と著者を表示するテキストエリア
    quotes_text_area = tk.Text(root, wrap=tk.WORD, width=90, height=20)
    quotes_text_area.pack(pady=10)

    #スクロールバーを追加
    scrollbar = ttk.Scrollbar(root, command=quotes_text_area.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    quotes_text_area.config(yscrollcommand=scrollbar.set)

    #引用文と著者取得ボタンのクリックイベントハンドラ
    def get_quotes_action():
        nonlocal scraped_data #scraped_data変数を変更するために必要な行です
        quotes_text_area.delete(1.0, tk.END) #既存のテキストをクリア
        quotes_text_area.insert(tk.END, "引用文と著者を取得中...¥n")

        scraped_data = get_all_quotes_and_authors(START_URL)
        #取得したデータをscraped_dataへ格納する

        if scraped_data:
            quotes_text_area.delete(1.0, tk.END) #取得中のメッセージをクリア
            for i, item in enumerate(scraped_data):
                quotes_text_area.insert(tk.END, f"[{i+1}]引用文：{item['text']}¥n")
                quotes_text_area.insert(tk.END, f"    著者：{item['author']}¥n")
                quotes_text_area.insert(tk.END, "-" * 20 + "¥n")
        else:
            quotes_text_area.delete(1.0, tk.END) #取得中のメッセージをクリア
            quotes_text_area.insert(tk.END, "引用文と著者を取得できませんでした。¥n")  
            scraped_data = [] #取得に失敗したら空のリストを代入してデータをクリアする

        # if all_quotes_info:
        #     quotes_text_area.delete(1.0, tk.END) #取得中のメッセージをクリア

        #     for i, item in enumerate(all_quotes_info):
        #         quotes_text_area.insert(tk.end, f"[{i+1}]引用文：{item['text']}¥n")
        #         quotes_text_area.insert(tk.END, f"    著者：{item['author']}¥n")
        #         quotes_text_area.insert(tk.END, "-" * 20 + "¥n")
        # else:
        #     quotes_text_area.delete(1.0, tk.END) #取得中のメッセージをクリア
        #     quotes_text_area.insert(tk.END, "引用文と著者を取得できませんでした。¥n")

    #引用文と著者取得ボタン
    get_quotes_button = ttk.Button(root, text="引用文と著者取得", command=get_quotes_action)
    get_quotes_button.pack(pady=5)

    #excel保存ボタンのクリックイベントハンドラ
    def save_to_excel_action():
        if scraped_data: #データの中身が存在する場合だけ保存を実行
            if save_data_to_excel(scraped_data, OUTPUT_DIR):
                messagebox.showinfo("保存完了", f"データを'{OUTPUT_DIR}'に保存しました。")
            else:
                messagebox.showerror("保存失敗", "データの保存中にエラーが発生しました。")
        else:
            messagebox.showwarning("警告", "保存するデータがありません。先に引用文を取得してください。")
    
    #excel保存ボタン
    save_excel_button = ttk.Button(root, text="excel保存", command=save_to_excel_action)
    save_excel_button.pack(pady=10)


        

    #ここの空間にUIの要素を追加します↑

    root.mainloop()

if __name__ == "__main__":
    create_ui()