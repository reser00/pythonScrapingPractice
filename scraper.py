import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

#この下がスクレイピングするwebページの対象URL
# URL = "https://quotes.toscrape.com/"
BASE_URL = "https://quotes.toscrape.com" #ベースURL
START_URL = "https://quotes.toscrape.com/" #最初のページ
#スクレイピングしたデータを出力する先のディレクトリ名
OUTPUT_DIR = "scrapingData"

#①ページのタイトルを取得する

def get_page_title(url):
    """指定されたURLのwebページからタイトルを取得する関数"""
    try:
        #Webページの内容を取得する
        response = requests.get(url)
        response.raise_for_status()
        #HTTPエラーが出た場合、例外を発生させる

        #beautifulSoupでHTMLを解析する
        soup = BeautifulSoup(response.text, 'html.parser')

        #ページのタイトルを取得
        title = soup.title.string if soup.title else "title not found."
        return title

    except requests.exceptions.RequestException as e:
        return f"webページへのアクセス中にエラーが発生しました : {e}"
    except Exception as e:
        return f"予期せぬエラーが発生しました : {e}"

#ここまで①
#②名言の内容およびその著者の情報を取得する
# def get_quotes_and_authors(url):
#     """指定されたURLのwebページから名言と著者の情報を取得する関数"""
#↓以下ページ送りに対応させた場合の記述
def extract_quotes_from_soup(soup):
    """BeautifulSoupオブジェクトから名言と著者の情報を抽出する関数"""

    quotes_data = []
    try:
        #Webページの内容を取得する
        # response = requests.get(url)
        # response.raise_for_status()
        # soup = BeautifulSoup(response.text, 'html.parser')

        #名言と著者の情報を取得
        quotes = soup.find_all('div' , class_='quote')

        for quote in quotes:
            #それぞれの引用文からテキストと著者の情報を取得する
            text = quote.find('span', class_='text').text if quote.find('span', class_='text') else "引用文なし"
            author = quote.find('small', class_='author').text if quote.find('small', class_='author') else "著者不明"

            quotes_data.append({"text": text, "author": author})
        return quotes_data
    
    except requests.exceptions.RequestException as e:
        print(f"webページへのアクセス中にエラーが発生しました : {e}")
        return []
    except Exception as e:
        print(f"予期せぬエラーが発生しました : {e}")
        return []

#ここまで②

#③最後のページまで引用文と著者の情報を取得し続ける
def get_all_quotes_and_authors(start_url):

    """START_URLで指定されたURLから、最後のページまで引用文と著者を取得する関数"""
    all_quotes_data = [] #引用文と著者のデータを格納するリスト
    current_url = start_url #いま処理しているURL

    while current_url:
        print(f'スクレイピング中: {current_url}') #いま処理しているページのURLを表示して進捗を明示

        try:
            #Webページの内容を取得する
            response = requests.get(current_url)
            response.raise_for_status() #HTTPエラーが発生した時例外を発生させる

            #BeautifulSoupでHTMLを解析する
            soup = BeautifulSoup(response.text, 'html.parser')

            #現在のページから引用文と著者情報を抽出
            quotes_on_page = extract_quotes_from_soup(soup)

            #引用文と著者情報をリストに追加
            all_quotes_data.extend(quotes_on_page)
            
            #次のページへのリンクを探す
            #→liタグで'next'クラスを持つ要素を探して、その中のaタグのhref属性を取得
            next_link = soup.find('li', class_='next')
            if next_link and next_link.find('a'):

            # #BASE_URLと結合して絶対URLを作成
                next_page_path = next_link.find('a')['href']
                current_url = BASE_URL + next_page_path
            else:
                #次のページへのリンクがない場合（最後のページに到達した場合）、ループを終了する
                current_url = None
        except requests.exceptions.RequestException as e:
            print(f"webページへのアクセス中にエラーが発生しました : {e}")
            current_url = None #エラーを吐いたらループ終了
        except Exception as e:
            print(f"予期せぬエラーが発生しました : {e}")
            current_url = None #予期せぬエラーでもループ終了
    #全ての引用文データを返す
    return all_quotes_data
#ここまで③

#④データをExcelファイルに保存する
def save_data_to_excel(quotes_data, output_dir, filename="quotes_and_authors.xlsx"):
    """取得した引用文データをexcelファイルに保存する関数"""
    try:
        #取得したデータをpandas DataFrameへ変換
        df = pd.DataFrame(quotes_data)
        
        #出力先のディレクトリが存在しない場合は作成する
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            print(f"ディレクトリ'{output_dir}'を作成しました。このディレクトリにスクレイピングデータを格納します")
        #excelファイルのフルパスを構築
        full_path = os.path.join(output_dir, filename)

        #excelファイルで保存
        df.to_excel(full_path, index=False, engine='openpyxl')
        print(f"データを'{full_path}'に保存しました。")
        return True
    except Exception as e:
        print(f"データの保存中にエラーが発生しました : {e}")
        return False




#ここから出力処理

if __name__ == "__main__":
    #①タイトルの取得・実行
    page_title = get_page_title(START_URL)
    print(f"webページのタイトル : {page_title}")
    print("-" * 30)#区切りの線

    #②引用文と著者の取得・実行
    all_quotes_info = get_all_quotes_and_authors(START_URL)
    if all_quotes_info:
        print("---取得した全ての引用文と著者---")
        #以下４行はターミナルへの出力を行うためのプログラム
        # for i, item in enumerate(all_quotes_info): #連番を追加
        #     print(f"[{i+1}]引用文 : {item['text']}")
        #     print(f"    著者 : {item['author']}")
        #     print("-" * 30)#区切りの線

        # #データをpandas DataFrameへ変換
        # df = pd.DataFrame(all_quotes_info)

        # #出力先のディレクトリがない場合は作成する
        # if not os.path.exists(OUTPUT_DIR):
        #     os.makedirs(OUTPUT_DIR)
        #     print(f"ディレクトリ'{OUTPUT_DIR}'を作成しました。このディレクトリにスクレイピングデータを格納します")
        
        # #excelファイルをフルパスで構築する
        # output_filename = os.path.join(OUTPUT_DIR, "quotes_and_authors.xlsx")

        # #excelファイルで保存
        # df.to_excel(output_filename, index=False, engine='openpyxl')
        # print(f"データを'{output_filename}'に保存しました。")

        #データをexcelファイルに保存する
        save_data_to_excel(all_quotes_info, OUTPUT_DIR)
    else:
        print("引用文と著者を取得できませんでした。")



