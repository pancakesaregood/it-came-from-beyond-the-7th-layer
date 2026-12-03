"""Render the narration script to audio with Kokoro on the GPU, then master it.

Run with the TTS venv:
  .tools\\tts-venv\\Scripts\\python.exe scripts\\audiobook\\render.py [--only 10] [--voice am_michael] [--speed 1.0]
  ... render.py --voices am_michael,af_heart,bm_george   (short voice audition)
  ... render.py --package                                 (M4B with chapters, from the rendered MP3s)

Per chapter: build/audio/wav/STEM.wav (raw, 24 kHz) -> dist/audiobook/mp3/STEM.mp3,
plus build/audio/timing/STEM.json (when each segment is spoken, for the web read-along).
Mastering targets audiobook-store specs: 44.1 kHz mono MP3, 192 kbps CBR,
loudness about -20 LUFS (RMS inside -23 to -18 dB), true peak below -3 dBFS,
room tone at the head (0.75 s) and tail (2.5 s).
"""
import argparse
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRIPT = os.path.join(ROOT, "build", "audio", "script")
WAV = os.path.join(ROOT, "build", "audio", "wav")
DIST = os.path.join(ROOT, "dist", "audiobook")
TIMING = os.path.join(ROOT, "build", "audio", "timing")  # per-chapter segment times for the read-along
SR = 24000

# Keep the Kokoro model in the project (the user-level Hugging Face cache may point at a missing drive).
os.environ.setdefault("HF_HOME", os.path.join(ROOT, ".tools", "hf-cache"))

# Silence after each segment kind, in seconds (and before, for headings and parts).
AFTER = {"part": 2.0, "title": 0.9, "subtitle": 1.6, "heading": 0.7, "para": 0.55, "item": 0.4,
         "cue": 0.25, "cmd": 0.35, "cmdline": 0.35}
BEFORE = {"part": 0.5, "heading": 0.9, "cue": 0.3, "cmd": 0.2}
HEAD, TAIL = 0.75, 2.5

AUDITION = ("Send the exact same request, word for word, to two people on another team. "
            "One of them does it within the hour. The other one doesn't reply. "
            "Same words. Same request. Same day. Different result. "
            "That's eight point three. Every person keeps a routing table, and you're in all of them.")


def ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    hits = glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\**\bin\ffmpeg.exe"), recursive=True)
    if hits:
        return hits[0]
    sys.exit("ffmpeg not found")


def silence(sec):
    return np.zeros(int(SR * sec), dtype=np.float32)


def synth(pipe, text, voice, speed):
    parts = [a.numpy() if hasattr(a, "numpy") else np.asarray(a) for _, _, a in pipe(text, voice=voice, speed=speed)]
    return np.concatenate(parts).astype(np.float32) if parts else silence(0.1)


def render_segments(pipe, segs, voice, speed):
    """Return the chapter audio and, for each segment, when its speech starts and ends (seconds).
    The read-along player on the web edition uses those times to highlight the text."""
    out = [silence(HEAD)]
    pos = len(out[0])
    times = []
    for kind, text in segs:
        if kind in BEFORE:
            out.append(silence(BEFORE[kind]))
            pos += len(out[-1])
        speech = synth(pipe, text, voice, speed)
        times.append([round(pos / SR, 3), round((pos + len(speech)) / SR, 3)])
        out.append(speech)
        pos += len(speech)
        out.append(silence(AFTER.get(kind, 0.5)))
        pos += len(out[-1])
    out.append(silence(TAIL))
    return np.concatenate(out), times


def master(src_wav, dst_mp3, title, track, album, author):
    os.makedirs(os.path.dirname(dst_mp3), exist_ok=True)
    cmd = [ffmpeg(), "-y", "-loglevel", "error", "-i", src_wav,
           "-af", "highpass=f=70,loudnorm=I=-20:TP=-3.5:LRA=11",
           "-ar", "44100", "-ac", "1", "-c:a", "libmp3lame", "-b:a", "192k",
           "-metadata", f"title={title}", "-metadata", f"artist={author}",
           "-metadata", f"album={album}", "-metadata", f"track={track}", "-metadata", "genre=Audiobook",
           dst_mp3]
    subprocess.run(cmd, check=True)


def chapter_title(segs, stem):
    """Marker text for players: "10. 8.3 Network: Revenge of the Routing Table"."""
    titles = [t for k, t in segs if k == "title" and not t.startswith("Chapter ")]
    title = " ".join(titles).rstrip(".") if titles else stem
    num = int(stem[:2]) if stem[:2].isdigit() else 0
    if 1 <= num <= 49:
        md = glob.glob(os.path.join(ROOT, "chapters", stem + ".md"))
        if md:  # use the printed title, so "8.3" stays "8.3" in the chapter list
            title = open(md[0], encoding="utf-8").readline().lstrip("# ").strip()
        return f"{num}. {title}"
    return title


def meta():
    m = open(os.path.join(ROOT, "metadata.yaml"), encoding="utf-8").read()
    author = re.search(r'^author:\s*"?(.*?)"?\s*$', m, re.M).group(1)
    return "It Came From Beyond the 7th Layer", author


def package():
    """Join the chapter MP3s into one M4B with chapter markers and the cover."""
    album, author = meta()
    mp3s = sorted(glob.glob(os.path.join(DIST, "mp3", "*.mp3")))
    if not mp3s:
        sys.exit("no MP3s rendered yet")
    ff = ffmpeg()
    lst = os.path.join(WAV, "concat.txt")
    with open(lst, "w", encoding="utf-8") as fh:
        for p in mp3s:
            fh.write(f"file '{p.replace(chr(92), '/')}'\n")
    # chapter markers from each file's duration
    chapters, start = [], 0.0
    probe = os.path.join(os.path.dirname(ff), "ffprobe" + os.path.splitext(ff)[1])
    for p in mp3s:
        res = subprocess.run([probe, "-v", "error", "-show_entries", "format=duration",
                              "-of", "default=nw=1:nk=1", p], capture_output=True, text=True, check=True)
        dur = float(res.stdout.strip())
        stem = os.path.basename(p)[:-4]
        segs = json.load(open(os.path.join(SCRIPT, stem + ".json"), encoding="utf-8"))
        chapters.append((start, start + dur, chapter_title(segs, stem)))
        start += dur
    fm = os.path.join(WAV, "chapters.txt")
    with open(fm, "w", encoding="utf-8") as fh:
        fh.write(";FFMETADATA1\n")
        fh.write(f"title={album}\nartist={author}\nalbum={album}\ngenre=Audiobook\n")
        for s, e, t in chapters:
            t = t.replace("=", "\\=").replace(";", "\\;").replace("#", "\\#")
            fh.write(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(s * 1000)}\nEND={int(e * 1000)}\ntitle={t}\n")
    cover = os.path.join(ROOT, "build", "cover.png")
    out = os.path.join(DIST, "it-came-from-beyond-the-7th-layer.m4b")
    cmd = [ff, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", fm]
    if os.path.exists(cover):
        cmd += ["-i", cover, "-map", "0:a", "-map", "2:v", "-c:v", "png", "-disposition:v", "attached_pic"]
    else:
        cmd += ["-map", "0:a"]
    cmd += ["-map_metadata", "1", "-map_chapters", "1", "-c:a", "aac", "-b:a", "96k", "-ar", "44100", "-ac", "1",
            "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    print(f"M4B: {out}  ({start / 3600:.2f} hours, {len(chapters)} chapters)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", type=int)
    ap.add_argument("--voice", default="am_michael")
    ap.add_argument("--speed", type=float, default=1.0)
    ap.add_argument("--voices", help="comma-separated voices for a short audition")
    ap.add_argument("--package", action="store_true")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    if args.package:
        return package()

    import torch
    from kokoro import KPipeline
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print("device:", device, torch.cuda.get_device_name(0) if device == "cuda" else "")
    pipe = KPipeline(lang_code="a", device=device)
    os.makedirs(WAV, exist_ok=True)
    album, author = meta()

    if args.voices:
        outdir = os.path.join(DIST, "voice-audition")
        for v in args.voices.split(","):
            lang = "b" if v.startswith("b") else "a"
            p = pipe if lang == "a" else KPipeline(lang_code="b", device=device)
            wav = os.path.join(WAV, f"audition-{v}.wav")
            sf.write(wav, np.concatenate([silence(0.5), synth(p, AUDITION, v, args.speed), silence(1.0)]), SR)
            master(wav, os.path.join(outdir, f"audition-{v}.mp3"), f"Voice audition: {v}", 0, album, author)
            print("audition:", v)
        return

    lang = "b" if args.voice.startswith("b") else "a"
    if lang == "b":
        pipe = KPipeline(lang_code="b", device=device)
    files = sorted(glob.glob(os.path.join(SCRIPT, "*.json")))
    for n, path in enumerate(files, 1):
        stem = os.path.basename(path)[:-5]
        if args.only is not None and not stem.startswith(f"{args.only:02d}-"):
            continue
        segs = json.load(open(path, encoding="utf-8"))
        key = hashlib.sha1((json.dumps(segs) + args.voice + str(args.speed)).encode()).hexdigest()[:12]
        wav = os.path.join(WAV, f"{stem}.wav")
        stamp = wav + ".key"
        mp3 = os.path.join(DIST, "mp3", f"{stem}.mp3")
        timing = os.path.join(TIMING, f"{stem}.json")
        if (not args.force and os.path.exists(mp3) and os.path.exists(stamp) and open(stamp).read() == key
                and os.path.exists(timing)):
            print(f"skip {stem} (unchanged)")
            continue
        audio, times = render_segments(pipe, segs, args.voice, args.speed)
        sf.write(wav, audio, SR)
        open(stamp, "w").write(key)
        os.makedirs(TIMING, exist_ok=True)
        with open(timing, "w", encoding="utf-8") as fh:
            json.dump({"key": key, "duration": round(len(audio) / SR, 3),
                       "segments": [[k, s, a, b] for (k, s), (a, b) in zip(segs, times)]}, fh, ensure_ascii=False)
        master(wav, mp3, chapter_title(segs, stem), n, album, author)
        print(f"{stem}: {len(audio) / SR / 60:.1f} min")


if __name__ == "__main__":
    main()
