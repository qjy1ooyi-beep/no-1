"""快速检查本地视频和音频文件的封装信息。"""

import argparse
import json
from pathlib import Path

import av


def inspect_media(path):
    with av.open(Path(path).resolve(strict=True)) as container:
        result = {
            "format": container.format.name,
            "duration_sec": None
            if container.duration is None
            else container.duration / av.time_base,
            "streams": [],
        }
        for stream in container.streams:
            if stream.type not in ("video", "audio", "subtitle"):
                continue
            codec = stream.codec_context
            info = {
                "index": stream.index,
                "type": stream.type,
                "codec": codec.name if codec else None,
            }
            if stream.type == "video" and codec:
                info.update(
                    width=codec.width,
                    height=codec.height,
                    avg_fps=float(stream.average_rate) if stream.average_rate else None,
                )
            if stream.type == "audio" and codec:
                info.update(sample_rate=codec.sample_rate, channels=codec.channels)
            result["streams"].append(info)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    print(
        json.dumps(
            inspect_media(parser.parse_args().file), ensure_ascii=False, indent=2
        )
    )
