#!/usr/bin/env python3
"""Mix voice + ducked music + SFX to -14 LUFS (two-pass loudnorm + true-peak limiter), then composite the video.
Usage: mix_master.py <aroll_with_voice> <music.wav> <sfx.wav> <base.mp4> <overlay_png_dir> <duration_s> <out.mp4> [music_level]
music_level defaults to 0.10 (about -20 dB before ducking). Overlay frames are named f00000.png, f00001.png, ..."""
import json, os, subprocess, sys

aroll, music, sfx, base, ov, D, out = sys.argv[1:8]
D = float(D)
mlev = sys.argv[8] if len(sys.argv) > 8 else "0.10"
work = os.path.dirname(os.path.abspath(out))
V = ("[0:a]aresample=48000,highpass=f=80,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1.2:g=2.5,"
     "equalizer=f=6500:t=q:w=1.5:g=-3,acompressor=threshold=-24dB:ratio=3.5:attack=5:release=120:makeup=3,"
     "volume=2dB,asplit=2[voice][sc]")
M = (f"[1:a]aresample=48000,atrim=0:{D},asetpts=PTS-STARTPTS,volume={mlev},afade=t=in:d=0.5,"
     f"afade=t=out:st={D - 2.5}:d=2.5[mus];[mus][sc]sidechaincompress=threshold=0.015:ratio=8:attack=20:release=400[duck]")
X = "[2:a]aresample=48000,aformat=channel_layouts=stereo[sfx]"
graph = f"{V};{M};{X};[voice][duck][sfx]amix=inputs=3:normalize=0"
inp = ["-i", aroll, "-i", music, "-i", sfx]
err = subprocess.run(["ffmpeg", "-hide_banner", "-y"] + inp + ["-filter_complex",
                     graph + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-t", str(D), "-f", "null", "-"],
                     capture_output=True, text=True).stderr
j = json.loads(err[err.rindex("{"):err.rindex("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
      f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
mix, mixl = os.path.join(work, "mix.wav"), os.path.join(work, "mix_l.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", graph + "," + ln + ",aresample=48000[a]",
                "-map", "[a]", "-t", str(D), "-c:a", "pcm_s16le", mix], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mix, "-af",
                "aresample=192000,alimiter=limit=0.82:level=disabled,aresample=48000", "-c:a", "pcm_s16le", mixl], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-framerate", "30", "-i", os.path.join(ov, "f%05d.png"),
                "-i", mixl, "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto:eof_action=pass,format=yuv420p[v]",
                "-map", "[v]", "-map", "2:a", "-t", str(D), "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                out], check=True)
print("done", out, "- check loudness with: ffmpeg -i", out, "-af ebur128=peak=true -f null -")
