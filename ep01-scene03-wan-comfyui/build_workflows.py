#!/usr/bin/env python3
"""Build ComfyUI API-format Wan 2.2 TI2V-5B I2V workflows, one per shot.
Usage: python3 build_workflows.py  -> workflows/<shot-id>.api.json
Each workflow expects keyframes/<shot-id>.png uploaded to ComfyUI/input/.
"""
import json, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "shots.json")))
s = data["settings"]
os.makedirs(os.path.join(HERE, "workflows"), exist_ok=True)

for i, shot in enumerate(data["shots"]):
    prompt = f"{data['style']} {shot['keyframe']}. {shot['motion']}."
    wf = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_ti2v_5B_fp16.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "type": "wan"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "wan2.2_vae.safetensors"}},
        "4": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": prompt}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": data["negative"]}},
        "6": {"class_type": "LoadImage", "inputs": {"image": f"{shot['id']}.png"}},
        "7": {"class_type": "Wan22ImageToVideoLatent", "inputs": {"vae": ["3", 0], "width": s["width"], "height": s["height"], "length": s["frames"], "batch_size": 1, "start_image": ["6", 0]}},
        "8": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["1", 0], "shift": s["shift"]}},
        "9": {"class_type": "KSampler", "inputs": {"model": ["8", 0], "seed": 989700 + i, "steps": s["steps"], "cfg": s["cfg"], "sampler_name": s["sampler"], "scheduler": s["scheduler"], "positive": ["4", 0], "negative": ["5", 0], "latent_image": ["7", 0], "denoise": 1.0}},
        "10": {"class_type": "VAEDecode", "inputs": {"samples": ["9", 0], "vae": ["3", 0]}},
        "11": {"class_type": "CreateVideo", "inputs": {"images": ["10", 0], "fps": float(s["fps"])}},
        "12": {"class_type": "SaveVideo", "inputs": {"video": ["11", 0], "filename_prefix": f"omar-sara/{shot['id']}", "format": "mp4", "codec": "h264"}},
    }
    json.dump(wf, open(os.path.join(HERE, "workflows", f"{shot['id']}.api.json"), "w"), ensure_ascii=False, indent=1)
print(f"built {len(data['shots'])} workflows")
