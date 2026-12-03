#!/usr/bin/env python3
"""Detect figure regions in Robbins PBoD chapter PDFs and crop them to WebP.

Usage: figures.py <pdf> <chapter_no> <out_img_dir> <out_json>
"""
import sys, re, json, os, subprocess, logging
import pdfplumber

logging.getLogger("pdfminer").setLevel(logging.ERROR)
pdf_path, chap, out_dir, out_json = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
os.makedirs(out_dir, exist_ok=True)
DPI = 150
S = DPI / 72


def is_body_font(fn):
    return "BookAntiqua" in fn or "GillSans" in fn


def union(a, b):
    return (min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]))


def expand(b, d):
    return (b[0] - d, b[1] - d, b[2] + d, b[3] + d)


def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def inside(pt, b):
    return b[0] <= pt[0] <= b[2] and b[1] <= pt[1] <= b[3]


def cluster(boxes, d=9):
    boxes = [list(b) for b in boxes]
    changed = True
    while changed:
        changed = False
        out = []
        while boxes:
            cur = boxes.pop()
            merged = True
            while merged:
                merged = False
                rest = []
                for b in boxes:
                    if overlap(expand(cur, d), b):
                        cur = list(union(cur, b))
                        merged = changed = True
                    else:
                        rest.append(b)
                boxes = rest
            out.append(cur)
        boxes = out
    return [tuple(b) for b in boxes]


figs = []
with pdfplumber.open(pdf_path) as pdf:
    for pn, page in enumerate(pdf.pages):
        W, H = page.width, page.height
        words = page.extract_words(extra_attrs=["fontname", "size"], keep_blank_chars=False)
        lines_ = page.extract_text_lines(return_chars=True)
        # captions
        caps = []
        for i, w in enumerate(words):
            if w["text"] == "Figure" and "Bold" in w["fontname"] and abs(w["size"] - 8) < 0.6:
                nxt = words[i + 1]["text"] if i + 1 < len(words) else ""
                m = re.match(r"(\d+)\.(\d+)", nxt)
                if m and int(m.group(1)) == chap:
                    caps.append({"num": f"{m.group(1)}.{m.group(2)}", "x0": w["x0"], "top": w["top"]})
        if not caps:
            continue
        # caption blocks: 8pt GillSans lines starting at caption, same column
        cap_boxes = []
        for c in caps:
            col = (c["x0"] - 2, c["x0"] + 260)
            ws = [w for w in words if abs(w["size"] - 8) < 0.6 and "GillSans" in w["fontname"]
                  and col[0] <= w["x0"] <= col[1] and w["top"] >= c["top"] - 1]
            ws.sort(key=lambda w: (round(w["top"]), w["x0"]))
            box = (c["x0"], c["top"], c["x0"] + 10, c["top"] + 8)
            last = c["top"]
            text = []
            for w in ws:
                if w["top"] - last > 14:
                    break
                box = union(box, (w["x0"], w["top"], w["x1"], w["bottom"]))
                last = max(last, w["top"])
                text.append(w["text"])
            c["box"] = box
            c["text"] = " ".join(text)
            cap_boxes.append(box)
        # text boxes (shaded MORPHOLOGY / KEY CONCEPTS etc.) = filled rects with many body words
        textboxes = []
        for r in page.rects:
            rb = (r["x0"], r["top"], r["x1"], r["bottom"])
            if rb[1] < 45 or (rb[2] - rb[0]) * (rb[3] - rb[1]) < 4000:
                continue
            n = sum(1 for w in words if is_body_font(w["fontname"]) and abs(w["size"] - 8) > 0.6
                    and inside(((w["x0"] + w["x1"]) / 2, (w["top"] + w["bottom"]) / 2), rb))
            if n >= 12:
                textboxes.append(rb)
        objs = []

        def clip(b):
            b = (max(b[0], 0), max(b[1], 45), min(b[2], W), min(b[3], H - 30))
            for cb in cap_boxes:
                if overlap(b, cb) and b[1] < cb[1] - 10:
                    b = (b[0], b[1], b[2], min(b[3], cb[1] - 2))
            return b
        for im in page.images:
            b = clip((im["x0"], im["top"], im["x1"], im["bottom"]))
            if (b[2] - b[0]) > 40 and (b[3] - b[1]) > 40:
                objs.append(b)
        for coll in (page.curves, page.lines, page.rects):
            for o in coll:
                b = (o["x0"], o["top"], o["x1"], o["bottom"])
                if b[1] < 45 or b[3] > H - 30:
                    continue
                if any(overlap(expand(t, 14), b) for t in textboxes):
                    continue
                if any(overlap(cb, b) for cb in cap_boxes) and b[1] >= min(cb[1] for cb in cap_boxes if overlap(cb, b)) - 10:
                    continue
                objs.append(clip(b))
        # label text (non-body fonts) counts as figure content
        for w in words:
            if not is_body_font(w["fontname"]) and w["top"] > 45:
                b = (w["x0"], w["top"], w["x1"], w["bottom"])
                if not any(overlap(t, b) for t in textboxes):
                    objs.append(b)
        for w in words:
            if "GillSans" in w["fontname"] and w["size"] < 8.9 and w["top"] > 45 and not any(
                    cb[1] - 1 <= w["top"] <= cb[3] + 12 for cb in cap_boxes):
                b = (w["x0"], w["top"], w["x1"], w["bottom"])
                if not any(overlap(expand(t, 2), b) for t in textboxes):
                    objs.append(b)
        # panel letters (GillSans-Bold, large) / small GillSans labels near images
        for w in words:
            if "GillSans" in w["fontname"] and w["size"] >= 9.5 and re.fullmatch(r"[A-H]", w["text"]):
                objs.append((w["x0"], w["top"], w["x1"], w["bottom"]))
        clusters = [c for c in cluster(objs) if (c[2] - c[0]) * (c[3] - c[1]) > 2500
                    and (c[2] - c[0]) > 30 and (c[3] - c[1]) > 30]
        cut = []
        for cl in clusters:
            for cb in cap_boxes:
                if overlap(cl, cb) and cl[1] < cb[1] - 20:
                    cl = (cl[0], cl[1], cl[2], cb[1] - 2)
            cut.append(cl)
        clusters = cut
        if os.environ.get("DEBUG_PAGE") == str(pn + 1):
            print("caps", [(c["num"], [round(v) for v in c["box"]]) for c in caps])
            print("clusters", [[round(v) for v in c] for c in clusters])
        # assign clusters to captions
        assign = {i: [] for i in range(len(caps))}
        for cl in clusters:
            best, bestd = None, 1e9
            for i, c in enumerate(caps):
                cb = c["box"]
                hov = min(cl[2], cb[2]) - max(cl[0], cb[0])
                vov = min(cl[3], cb[3]) - max(cl[1], cb[1])
                d = 1e9
                if hov > 20 and cl[3] <= cb[1] + 6:            # caption below
                    d = cb[1] - cl[3]
                elif vov > 5 and cb[2] <= cl[0] + 8:           # side caption to the left
                    d = cl[0] - cb[2] + 5
                elif vov > 5 and cl[2] <= cb[0] + 8:           # side caption to the right
                    d = cb[0] - cl[2] + 5
                elif hov > 20 and cl[1] >= cb[3] - 4:          # caption above (rare)
                    d = (cl[1] - cb[3]) + 40
                if d < bestd:
                    best, bestd = i, d
            if best is not None and bestd < 90:
                assign[best].append(cl)
        for i, c in enumerate(caps):
            if not assign[i]:
                figs.append({"num": c["num"], "page": pn + 1, "missing": True, "caption": c["text"]})
                continue
            box = assign[i][0]
            for cl in assign[i][1:]:
                box = union(box, cl)
            box = expand(box, 4)
            box = (max(0, box[0]), max(44, box[1]), min(W, box[2]), min(H, box[3]))
            body = [w for w in words if "BookAntiqua" in w["fontname"] and abs(w["size"] - 9.5) < 0.6
                    and overlap(box, (w["x0"], w["top"], w["x1"], w["bottom"]))]
            for _ in range(30):
                top_band = [w for w in body if w["top"] < box[1] + 30 and w["bottom"] > box[1] - 1]
                if not top_band:
                    break
                box = (box[0], max(w["bottom"] for w in top_band) + 2, box[2], box[3])
            for _ in range(30):
                bot_band = [w for w in body if w["bottom"] > box[3] - 30 and w["top"] < box[3] + 1 and w["top"] > box[1]]
                if not bot_band:
                    break
                box = (box[0], box[1], box[2], min(w["top"] for w in bot_band) - 2)
            for cb in cap_boxes:
                hov = min(box[2], cb[2]) - max(box[0], cb[0])
                if hov > 10 and box[1] < cb[1] < box[3] + 1:
                    box = (box[0], box[1], box[2], cb[1] - 1)
            if box[3] - box[1] < 25:
                figs.append({"num": c["num"], "page": pn + 1, "missing": True, "caption": c["text"]})
                continue
            fn = f"fig_{c['num'].replace('.', '_')}"
            if any(f.get("file", "").startswith(fn) for f in figs):
                fn += f"_p{pn + 1}"
            tmp = f"/tmp/crop_{chap}"
            x, y, w_, h_ = [int(round(v * S)) for v in (box[0], box[1], box[2] - box[0], box[3] - box[1])]
            subprocess.run(["pdftoppm", "-r", str(DPI), "-f", str(pn + 1), "-l", str(pn + 1), "-x", str(x), "-y", str(y),
                            "-W", str(w_), "-H", str(h_), "-png", "-singlefile", pdf_path, tmp], check=True)
            out = os.path.join(out_dir, fn + ".webp")
            subprocess.run(["convert", tmp + ".png", "-resize", "900x900>", "-quality", "72", out], check=True)
            figs.append({"num": c["num"], "page": pn + 1, "file": fn + ".webp", "caption": c["text"],
                         "box": [round(v, 1) for v in box]})

json.dump(figs, open(out_json, "w"), ensure_ascii=False, indent=1)
print(chap, "figures:", sum(1 for f in figs if "file" in f), "missing:", [f["num"] for f in figs if f.get("missing")])
