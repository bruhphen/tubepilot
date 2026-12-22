"""Run the whole pipeline: script + metadata (+ upload if a video is given).

Usage:
  python pipeline.py "5 free AI tools nobody talks about"
  python pipeline.py "5 free AI tools" --video video.mp4
"""

import argparse
import subprocess
import sys


def run(*cmd: str) -> None:
    print(f"\n$ {' '.join(cmd)}")
    subprocess.run([sys.executable, *cmd], check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topic", help="Video topic")
    parser.add_argument("--video", help="Finished video file to upload")
    parser.add_argument("--shorts", action="store_true", help="Shorts script")
    args = parser.parse_args()

    script_cmd = ["generate_script.py", args.topic]
    if args.shorts:
        script_cmd.append("--shorts")
    run(*script_cmd)
    run("generate_metadata.py", args.topic)

    if args.video:
        run("upload_video.py", args.video)
    else:
        print(
            "\nScript + metadata ready in output/. Record your video, then:\n"
            "  python upload_video.py your-video.mp4"
        )


if __name__ == "__main__":
    main()
