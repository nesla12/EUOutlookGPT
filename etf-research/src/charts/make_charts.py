"""Phase 4/5 visuals. Emits dependency-free SVG so the pipeline runs on a bare
Python install and the output stays diff-reviewable in git."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from src.paths import NORMALIZED, REPORTS

PAL = ["#2f6f9f", "#4f9d69", "#c07f3c", "#9c5a8f", "#7a7f8a",
       "#b5544a", "#4a8f8f", "#8a7a3c", "#6a6fb0"]
FG, MUTED, GRID = "#1c2126", "#5b6673", "#dfe4e9"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def hbar(title, items, vmax, width=880, rowh=26, pad_l=250, subtitle=""):
    h = 74 + rowh * len(items) + 24
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{h}" '
         f'viewBox="0 0 {width} {h}" font-family="Inter,Segoe UI,Helvetica,Arial,sans-serif">',
         f'<rect width="{width}" height="{h}" fill="#ffffff"/>',
         f'<text x="20" y="30" font-size="16" font-weight="600" fill="{FG}">{esc(title)}</text>']
    if subtitle:
        p.append(f'<text x="20" y="50" font-size="11" fill="{MUTED}">{esc(subtitle)}</text>')
    plot_w = width - pad_l - 90
    for i, (label, val, note) in enumerate(items):
        y = 70 + i * rowh
        bw = 0 if not vmax else max(1.0, plot_w * float(val) / vmax)
        p.append(f'<line x1="{pad_l}" y1="{y+rowh-4}" x2="{width-70}" y2="{y+rowh-4}" '
                 f'stroke="{GRID}" stroke-width="1"/>')
        p.append(f'<text x="{pad_l-10}" y="{y+15}" font-size="11.5" text-anchor="end" '
                 f'fill="{FG}">{esc(label)}</text>')
        p.append(f'<rect x="{pad_l}" y="{y+3}" width="{bw:.1f}" height="{rowh-11}" '
                 f'rx="2" fill="{PAL[i % len(PAL)]}"/>')
        p.append(f'<text x="{pad_l+bw+7:.1f}" y="{y+15}" font-size="11" fill="{MUTED}">'
                 f'{esc(note)}</text>')
    p.append("</svg>")
    return "\n".join(p)


def heatmap(title, ids, matrix, cell=27, pad=170):
    n = len(ids)
    w, h = pad + n * cell + 24, pad + n * cell + 24
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
         f'font-family="Inter,Segoe UI,Helvetica,Arial,sans-serif">',
         f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
         f'<text x="14" y="24" font-size="15" font-weight="600" fill="{FG}">{esc(title)}</text>',
         f'<text x="14" y="42" font-size="10.5" fill="{MUTED}">'
         f'Modelled exposure overlap (cosine). Dark = the two funds own the same kind of thing.</text>']
    for j, b in enumerate(ids):
        x = pad + j * cell + cell / 2
        p.append(f'<text x="{x}" y="{pad-8}" font-size="9" fill="{FG}" '
                 f'transform="rotate(-60 {x} {pad-8})">{esc(b)}</text>')
    for i, a in enumerate(ids):
        y = pad + i * cell
        p.append(f'<text x="{pad-8}" y="{y+cell*0.68:.0f}" font-size="9" text-anchor="end" '
                 f'fill="{FG}">{esc(a)}</text>')
        for j, b in enumerate(ids):
            v = matrix[i][j]
            g = int(255 - 175 * min(1.0, max(0.0, v)))
            fill = f"rgb({g},{min(255,g+18)},{min(255,g+34)})"
            p.append(f'<rect x="{pad+j*cell}" y="{y}" width="{cell-1.5}" height="{cell-1.5}" '
                     f'fill="{fill}"/>')
            if v >= 0.55:
                p.append(f'<text x="{pad+j*cell+cell/2-1:.0f}" y="{y+cell*0.66:.0f}" font-size="8" '
                         f'text-anchor="middle" fill="{"#ffffff" if v>0.8 else FG}">'
                         f'{int(round(v*100))}</text>')
    p.append("</svg>")
    return "\n".join(p)


def main():
    bs = json.load(open(NORMALIZED / "bucket_scores.json"))
    sc = json.load(open(NORMALIZED / "scenarios.json"))

    items = [(r["label"], r["composite_score"],
              f"{r['composite_score']:.2f}  (Evidenz {r['evidence_confidence']:.2f} | Risiko {r['risk_sum']})")
             for r in bs["ranking"]]
    (REPORTS / "01_bucket_scores.svg").write_text(
        hbar("Bucket-Score 0-10 (gewichtet nach Vorgabe des Briefings)", items, 10,
             subtitle="Risikoachsen sind bewusst NICHT eingerechnet - Summe der 7 Risikoachsen in Klammern (max 70)."))

    items = [(r["label"], r["etr_high_pct"] - r["etr_low_pct"],
              f"{r['etr_low_pct']:.1f}% bis {r['etr_high_pct']:.1f}% p.a.") for r in bs["ranking"]]
    (REPORTS / "02_expected_total_return_ranges.svg").write_text(
        hbar("Erwartete Gesamtrendite - Bandbreite, nicht Punktschaetzung", items,
             max(i[1] for i in items),
             subtitle="Balkenlaenge = Unsicherheit. Ein langer Balken heisst: wir wissen es nicht genau, und sagen das."))

    ov = json.load(open(NORMALIZED / "overlap_pairs.json"))
    ids = sorted({p["a"] for p in ov} | {p["b"] for p in ov})
    idx = {k: i for i, k in enumerate(ids)}
    m = [[1.0 if i == j else 0.0 for j in range(len(ids))] for i in range(len(ids))]
    for p in ov:
        i, j = idx[p["a"]], idx[p["b"]]
        m[i][j] = m[j][i] = p["modelled_exposure_overlap"]
    (REPORTS / "03_overlap_heatmap.svg").write_text(heatmap("Overlap-Matrix des Research-Universums", ids, m))

    for key, s in sc.items():
        c = s["modelled_geography"]["country"]
        items = [(k, v, f"{v:.1f}%") for k, v in list(c.items())[:12]]
        (REPORTS / f"04_{key}_country.svg").write_text(
            hbar(f"{s['label']} - Laendergewichte (modelliert)", items, max(v for _, v, _ in items),
                 subtitle="Modelliert aus Exposure-Vektoren, keine gemessenen Holdings-Daten."))
        se = s["modelled_geography"]["sector"]
        items = [(k, v, f"{v:.1f}%") for k, v in list(se.items())[:12]]
        (REPORTS / f"05_{key}_sector.svg").write_text(
            hbar(f"{s['label']} - Sektorgewichte (modelliert)", items, max(v for _, v, _ in items),
                 subtitle="Warnschwelle 30% je Sektor."))
    print(f"charts written to {REPORTS}")


if __name__ == "__main__":
    main()
