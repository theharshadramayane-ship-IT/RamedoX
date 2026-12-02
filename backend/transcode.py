import subprocess
import os

def transcode_video(input_path: str, output_dir: str):
    
    os.makedirs(output_dir, exist_ok=True)
    base = os.path.splitext(os.path.basename(input_path))[0]
    outputs = {}

    qualities = {
        "360p": "scale=-2:360",
        "720p": "scale=-2:720",
    }

    for quality, scale in qualities.items():
        out_path = os.path.join(output_dir, f"{base}_{quality}.mp4")
        cmd = [
            "ffmpeg", "-y",
            "-i", input_path,
            "-vf", scale,
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "23",
            "-c:a", "aac",
            "-b:a", "128k",
            out_path
        ]
        subprocess.run(cmd, check=True)
        outputs[quality] = out_path

    return outputs