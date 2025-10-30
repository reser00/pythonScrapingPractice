import requests
from bs4 import BeautifulSoup

#この下がスクレイピングするwebページの対象URL
URL = "https://quotes.toscrape.com/"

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

if __name__ == "__main__":
    page_title = get_page_title(URL)
    print(f"webページのタイトル : {page_title}")

#ここまで①

