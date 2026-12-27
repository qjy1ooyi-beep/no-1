def test_data(tmp_path):
    import akshare as ak
    import baostock as bs
    import duckdb
    import pandas as pd
    import polars as pl
    import statsmodels.api as sm

    assert callable(ak.stock_zh_a_hist_em) and callable(bs.query_history_k_data_plus)
    df = pd.DataFrame({"turnover": [1, 2, 3]})
    df.to_parquet(tmp_path / "a.parquet")
    assert pl.read_parquet(tmp_path / "a.parquet")["turnover"].mean() == 2
    assert duckdb.sql("select avg(turnover) from df").fetchall()[0][0] == 2
    assert abs(sm.OLS([2, 4, 6], [1, 2, 3]).fit().params[0] - 2) < 0.01


def test_media(tmp_path):
    import cv2
    import moviepy
    import pydub
    import pysubs2
    import scenedetect
    import soundfile

    path = str(tmp_path / "video.mp4")
    with moviepy.ColorClip((64, 64), color=(50, 40, 30), duration=1) as clip:
        clip.write_videofile(path, fps=12, codec="libx264", logger=None)
    capture = cv2.VideoCapture(path)
    assert capture.read()[0]
    capture.release()
    assert scenedetect.detect(path, scenedetect.ContentDetector()) == []
    assert (
        len(
            pysubs2.SSAFile.from_string(
                "1\n00:00:00,000 --> 00:00:01,000\n字幕\n", format_="srt"
            )
        )
        == 1
    )
    with pydub.AudioSegment.silent(duration=500).export(
        str(tmp_path / "a.wav"), format="wav"
    ):
        assert abs(soundfile.info(tmp_path / "a.wav").duration - 0.5) < 0.01


def test_text():
    import bs4
    import jieba
    import markdownify
    import rapidfuzz
    import rich

    assert jieba.lcut("股票数据")
    assert rapidfuzz.fuzz.ratio("交易", "交易") == 100
    assert bs4.BeautifulSoup("<p>数据</p>", "html.parser").text == "数据"
    assert markdownify.markdownify("<b>测试</b>") == "**测试**"
    rich.print("ok")


def test_docs(tmp_path):
    import docx
    import openpyxl
    import plotly.express as px
    import pptx
    import pymupdf
    import qrcode
    import xlsxwriter

    px.line(x=[1, 2], y=[3, 4]).write_html(tmp_path / "chart.html")
    with xlsxwriter.Workbook(str(tmp_path / "a.xlsx")) as w:
        w.add_worksheet().write(0, 0, 123)
    assert openpyxl.load_workbook(tmp_path / "a.xlsx").active["A1"].value == 123
    with pymupdf.open() as doc:
        doc.new_page()
        doc.save(tmp_path / "a.pdf")
    docx.Document().save(tmp_path / "a.docx")
    pptx.Presentation().save(tmp_path / "a.pptx")
    qrcode.make("test").save(tmp_path / "a.png")
