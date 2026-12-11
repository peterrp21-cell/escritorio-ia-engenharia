"""Confere a pasta de entrega do projeto elétrico: PDF, DWG e lista de materiais.

Uso: python verificar_entrega.py "<pasta de entrega>"
Gera carimbo-*.png na pasta temporária (não suja a entrega) para conferir o carimbo.
"""
import sys
import tempfile
from pathlib import Path

FORMATOS = {"A0": (1189, 841), "A1": (841, 594), "A2": (594, 420), "A3": (420, 297)}


def main(pasta: Path) -> int:
    falhas = 0

    def ok(msg): print("OK    ", msg)

    def falha(msg):
        nonlocal falhas
        falhas += 1
        print("FALHA ", msg)

    pdfs = sorted(pasta.glob("*.pdf"))
    dwgs = sorted({f.resolve() for f in pasta.iterdir() if f.suffix.lower() == ".dwg"})
    xlsx = sorted(pasta.glob("*.xlsx"))

    if not pdfs: falha("nenhum PDF")
    if not dwgs: falha("nenhum DWG")
    if not xlsx: falha("nenhuma lista de materiais .xlsx")

    import fitz
    for p in pdfs:
        doc = fitz.open(p)
        for i, page in enumerate(doc):
            w, h = (round(v / 72 * 25.4) for v in (page.rect.width, page.rect.height))
            fmt = next((k for k, (a, b) in FORMATOS.items() if abs(w - a) <= 2 and abs(h - b) <= 2), None)
            (ok if fmt else falha)(f"{p.name} pág {i+1}: {w}x{h} mm {fmt or '(fora de formato ISO; margens de impressão em 0?)'}")
            r = page.rect
            page.get_pixmap(dpi=150, clip=fitz.Rect(r.width * .77, r.height * .87, r.width, r.height)).save(png := Path(tempfile.gettempdir()) / f"carimbo-{p.stem}-{i+1}.png")
            print("       carimbo:", png)

    for d in dwgs:
        head = d.read_bytes()[:6]
        (ok if head.startswith(b"AC10") else falha)(f"{d.name}: versão {head.decode(errors='replace')}")

    import openpyxl
    for x in xlsx:
        ws = openpyxl.load_workbook(x, read_only=True).active
        linhas = [r for r in ws.iter_rows(min_row=4, values_only=True) if r and isinstance(r[4], (int, float))]
        (ok if linhas else falha)(f"{x.name}: {len(linhas)} itens")
        metros = [r[4] for r in linhas if r[5] == "m"]
        if metros and max(metros) > 1000:
            falha(f"{x.name}: {max(metros)} m num item; decimal errado?")

    print(f"\n{falhas} falha(s). Olhe os carimbo-*.png antes de entregar.")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
