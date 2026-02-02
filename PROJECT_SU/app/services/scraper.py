import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_results():
    # رابط الموقع الرسمي لنتائج جامعة صنعاء
    url = "https://results.su.edu.ye/results/search?q=search&year=aHk5TlpxYVZlQkpCdGRFd1A1cThNUT09&for_high_studies=0&faculty=ZHE5UjBRN3hPWmJrRW1od3pCQ1EvRmhKckZXc1hURkRHWTBicmlCTFFiWT0&major=SUg1SmZhVEtwbi82MlBrMFEwdW5aUT09&system=cGF2S2t3UkNtemdzT3ZGbVlSSzVxZz09&gendar=0"

    response = requests.get(url)
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    rows = []
    for tr in soup.find_all("tr")[1:]:
        cols = [td.text.strip() for td in tr.find_all("td")]
        if len(cols) == 11:
            rows.append(cols)

    df = pd.DataFrame(rows, columns=[
        "rank", "exam_id", "coord_id", "name", "highschool_avg",
        "total_score", "hs_percent", "exam_percent",
        "final_result", "attendance", "status"
    ])
    df.to_csv("data/raw/students_full.csv", index=False, encoding="utf-8-sig")
    print("✅ تم حفظ البيانات في students_full.csv")
    return df

if __name__ == "__main__":
    scrape_results()
