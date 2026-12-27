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
    from media_info import inspect_media

    info = inspect_media(path)
    assert info["streams"][0]["width"] == 64 and info["streams"][0]["avg_fps"] == 12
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


def test_extensions(tmp_path):
    import altair as alt
    import exchange_calendars as xc
    import imagehash
    import jsonschema
    import vl_convert
    from opencc import OpenCC
    from PIL import Image
    from pypdf import PdfReader, PdfWriter

    assert xc.get_calendar("XSHG").is_session("2025-01-06")
    assert OpenCC("t2s").convert("臺灣") == "台湾"
    pic = Image.new("RGB", (32, 32), "red")
    assert imagehash.phash(pic) == imagehash.phash(pic.copy())
    chart = alt.Chart(alt.Data(values=[{"a": 1}])).mark_bar().encode(y="a:Q")
    spec = chart.to_dict()
    jsonschema.validate(spec, {"type": "object", "required": ["mark"]})
    assert "<svg" in vl_convert.vegalite_to_svg(spec)
    writer = PdfWriter()
    writer.add_blank_page(width=72, height=72)
    writer.write(tmp_path / "sample.pdf")
    assert len(PdfReader(tmp_path / "sample.pdf").pages) == 1


def test_turnover(tmp_path):
    import pandas as pd
    import pytest

    from turnover import load_pairs, summarize

    df = pd.DataFrame(
        {
            "code": ["000001", "000002", "000003", "000004", "000005", "000006"],
            "date": ["2025-01-06"] * 6,
            "turnover_pct": [0, 0.5, 1, 1.01, 40, 40.01],
            "retained_pct": [0, 40, 80, 50, 20, 10],
        }
    )
    for ext in ["csv", "xlsx", "parquet"]:
        path = tmp_path / f"inputs.{ext}"
        getattr(df, "to_" + ("excel" if ext == "xlsx" else ext))(path, index=False)
        pairs = load_pairs(path)
        assert pairs.code.iloc[0] == "000001"
        out = summarize(pairs)
        assert len(out) == 40 and out.samples.sum() == 4
        assert out.mean_retained_pct.iloc[[0, 1, 39]].tolist() == [60, 50, 20]
        assert pd.isna(out.mean_retained_pct.iloc[2])
    with pytest.raises(ValueError, match="重复"):
        summarize(pd.concat([df, df]))
    with pytest.raises(ValueError):
        summarize(df.assign(retained_pct=101))


def test_daily():
    import pandas as pd
    import pytest

    from fetch_daily import normalize

    df = pd.DataFrame(
        {
            "date": ["2025-01-06"],
            "volume": [5],
            "outstanding_share": [1000],
            "turnover": [0.005],
        }
    )
    assert normalize(df, "sz000001").turnover_pct.iloc[0] == 0.5
    with pytest.raises(ValueError):
        normalize(df.assign(turnover=0.5), "sz000001")


def test_sound_and_subtitles(tmp_path):
    import numpy as np
    import pyloudnorm
    import soundfile
    import soxr
    import srt
    from mutagen.wave import WAVE

    from media_info import inspect_media

    x = np.random.default_rng(7).normal(0, 0.02, 48000)
    assert np.isfinite(pyloudnorm.Meter(48000).integrated_loudness(x))
    y = soxr.resample(x, 48000, 16000)
    path = tmp_path / "speech.wav"
    soundfile.write(path, y, 16000)
    assert WAVE(path).info.sample_rate == 16000
    assert inspect_media(path)["streams"][0]["channels"] == 1
    assert (
        next(iter(srt.parse("1\n00:00:00,000 --> 00:00:01,000\n测试\n\n"))).content
        == "测试"
    )


def test_analysis():
    import pandas as pd
    from sklearn.linear_model import LinearRegression
    from ta.trend import sma_indicator

    assert sma_indicator(pd.Series([1.0, 2.0, 3.0]), window=3).iloc[-1] == 2
    assert (
        abs(LinearRegression().fit([[1], [2], [3]], [2, 4, 6]).predict([[4]])[0] - 8)
        < 1e-6
    )


def test_document_conversion(tmp_path):
    import docx
    import docx2txt
    from pypdf import PdfReader
    from pypinyin import lazy_pinyin
    from reportlab.pdfgen.canvas import Canvas

    doc = docx.Document()
    doc.add_paragraph("中文")
    doc.save(tmp_path / "input.docx")
    assert lazy_pinyin(docx2txt.process(tmp_path / "input.docx")) == ["zhong", "wen"]
    out = tmp_path / "output.pdf"
    page = Canvas(str(out))
    page.drawString(72, 720, "no-1")
    page.save()
    assert "no-1" in PdfReader(out).pages[0].extract_text()
