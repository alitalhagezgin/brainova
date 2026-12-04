"""Brainova graf birlestirme kurali.

graphify, ayni ajani/komutu hem kendi dosyasindan hem README/CLAUDE.md'den ayri dugum olarak
cikarir (orn. `readme_cto` ve `_claude_agents_cto_cto`). Bu betik her /hafiza guncelle'den
sonra calisir ve tekrarlari tek kanonik dugume toplar.

Kurallar:
  1. Ajan: .claude/agents/<ad>.md icin kanonik dugum = o dosyanin ana dugumu
     (id `_claude_agents_<ad>_<ad>`). Baska dosyalarda etiketi `<ad>`, `<ad> agent`,
     `<ad> agent (..)` olan dugumler ona katilir.
  2. Komut: .claude/commands/<ad>.md icin kanonik dugum = o dosyadaki `/<ad> komutu` dugumu.
     Baska dosyalarda etiketi `/<ad>` veya `/<ad> komutu` olan dugumler ona katilir.
  3. Elle liste: .claude/graf/takma-adlar.json -> "birlestir".
  Yarisma icerigi (yarismalar/) dugumleri otomatik birlestirilmez.

Birlestirmede: kenarlar kanonik dugume tasinir, olusan oz-donguler silinir, ayni
(uc, uc, iliski) kenarlarindan en yuksek guvenli olan kalir; hiperkenar uyeleri yeniden
eslenir. Sonra topluluklar yeniden hesaplanir, eski topluluk adlari en cok ortusen yeni
topluluga tasinir, GRAPH_REPORT.md / graph.json / graph.html yeniden uretilir.

Calistirma (proje kokunden): <graphify python> .claude/graf/birlestir.py [--kuru]
  --kuru: sadece neyin birlesecegini yazar, dosyalara dokunmaz.
  --cozunurluk=<sayi>: topluluk cozunurlugu (varsayilan 2.0).
  --yeniden-kumele: tekrar olmasa da topluluklari yeniden hesapla ve raporu yeniden uret.
"""
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

KOK = Path(__file__).resolve().parents[2]
OUT = KOK / "graphify-out"
KURU = "--kuru" in sys.argv
# Birlestirme sistem dugumlerini buyuk merkezlere toplar; varsayilan 1.0 cozunurluk o zaman
# sistem tarafini 2-3 dev topluluga yigiyor. 2.0 hem daha cok hem daha tutarli topluluk verdi
# (2026-12-04 testi: 1.0 -> 10 topluluk, ort. tutarlilik 0,101; 2.0 -> 16 topluluk, 0,143).
COZUNURLUK = float(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--cozunurluk=")), 2.0))
CONF_SIRA = {"EXTRACTED": 3, "INFERRED": 2, "AMBIGUOUS": 1}


def slug(ad):
    return ad.replace("-", "_")


def eslesme_bul(nodes):
    """{eski_id: kanonik_id} dondurur."""
    by_id = {n["id"]: n for n in nodes}
    esle = {}

    def ekle(kanonik, eski, neden):
        if eski == kanonik or eski not in by_id or kanonik not in by_id:
            return
        if by_id[eski].get("source_file", "").startswith("yarismalar/"):
            return
        esle[eski] = (kanonik, neden)

    for klasor, tur in ((".claude/agents", "ajan"), (".claude/commands", "komut")):
        for f in sorted((KOK / klasor).glob("*.md")):
            ad = f.stem
            kaynak = f"{klasor}/{f.name}"
            if tur == "ajan":
                kanonik = f"_claude_agents_{slug(ad)}_{slug(ad)}"
                desen = re.compile(rf"{re.escape(ad)}( agent| ajan[ıi]?)?( \(.*\))?", re.I)
            else:
                kanonik = f"_claude_commands_{slug(ad)}_{slug(ad)}_komutu"
                desen = re.compile(rf"/{re.escape(ad)}( komutu)?", re.I)
            if kanonik not in by_id:
                # yedek: dosyanin kendi dugumlerinden etiketi uyan ilki
                aday = [n for n in nodes if n.get("source_file") == kaynak and desen.fullmatch(n["label"].strip())]
                if not aday:
                    print(f"  ! {tur} '{ad}': kanonik dugum bulunamadi, atlandi")
                    continue
                kanonik = aday[0]["id"]
            for n in nodes:
                if n.get("source_file") != kaynak and desen.fullmatch(n["label"].strip()):
                    ekle(kanonik, n["id"], tur)

    ta = KOK / ".claude/graf/takma-adlar.json"
    if ta.exists():
        for kanonik, eskiler in json.loads(ta.read_text(encoding="utf-8")).get("birlestir", {}).items():
            for e in eskiler:
                ekle(kanonik, e, "elle")
    return {k: v[0] for k, v in esle.items()}, {k: v[1] for k, v in esle.items()}, by_id


def uygula(g, esle):
    m = lambda i: esle.get(i, i)
    by_id = {n["id"]: n for n in g["nodes"]}
    for eski, kan in esle.items():
        k = by_id[kan]
        k.setdefault("merged_from", [])
        k["merged_from"].append({"id": eski, "source_file": by_id[eski].get("source_file")})
    g["nodes"] = [n for n in g["nodes"] if n["id"] not in esle]

    yonlu = g.get("directed", False)
    en_iyi = {}
    oz = 0
    for e in g["links"]:
        s, t = m(e["source"]), m(e["target"])
        if s == t:
            oz += 1
            continue
        e = dict(e, source=s, target=t)
        anahtar = (s, t, e.get("relation")) if yonlu else (*sorted((s, t)), e.get("relation"))
        skor = (CONF_SIRA.get(e.get("confidence"), 0), e.get("confidence_score", 0))
        if anahtar not in en_iyi or skor > en_iyi[anahtar][0]:
            en_iyi[anahtar] = (skor, e)
    once = len(g["links"])
    g["links"] = [v[1] for v in en_iyi.values()]

    for h in g.get("hyperedges", []):
        h["nodes"] = list(dict.fromkeys(m(x) for x in h["nodes"]))
    g["graph"]["hyperedges"] = g.get("hyperedges", [])
    return oz, once - oz - len(g["links"])


def yeniden_uret(g, eski_topluluk_adi):
    from graphify.analyze import god_nodes, suggest_questions, surprising_connections
    from graphify.cluster import cluster, score_all
    from graphify.detect import detect
    from graphify.export import to_json
    from graphify.paths import load_node_link_graph, out_path
    from graphify.report import generate
    from graphify.watch import _read_build_excludes, _read_build_gitignore

    G = load_node_link_graph(g)
    comms = cluster(G, resolution=COZUNURLUK)
    coh = score_all(G, comms)

    # eski topluluk adlarini ortusmeye gore acgozlu esle: her ad en fazla bir kez kullanilir
    ciftler = []
    for cid, uyeler in comms.items():
        for ad, sayi in Counter(eski_topluluk_adi[u] for u in uyeler if eski_topluluk_adi.get(u) and not eski_topluluk_adi[u].startswith("Yeni: ")).items():
            ciftler.append((sayi, cid, ad))
    labels, kullanilan = {}, set()
    for sayi, cid, ad in sorted(ciftler, reverse=True):
        if cid not in labels and ad not in kullanilan:
            labels[cid] = ad
            kullanilan.add(ad)
    ta = KOK / ".claude/graf/topluluk-adlari.json"  # kuruluma ozel, git'e girmez
    elle_ad = json.loads(ta.read_text(encoding="utf-8")).get("topluluk_adlari", {}) if ta.exists() else {}
    for cid, uyeler in comms.items():
        if cid not in labels:  # yeni topluluk
            merkez = max(uyeler, key=lambda u: G.degree(u))
            ad = elle_ad.get(merkez) or next((elle_ad[u] for u in uyeler if u in elle_ad), None)
            labels[cid] = ad if ad and ad not in kullanilan else f"Yeni: {G.nodes[merkez].get('label', merkez)}"
            kullanilan.add(labels[cid])

    root = (OUT / ".graphify_root").read_text(encoding="utf-8-sig").strip()
    det = detect(Path(root), extra_excludes=_read_build_excludes(out_path()), gitignore=_read_build_gitignore(out_path()))
    cost = json.loads((OUT / "cost.json").read_text(encoding="utf-8"))
    son = cost["runs"][-1] if cost.get("runs") else {}
    tokens = {"input": son.get("input_tokens", 0), "output": son.get("output_tokens", 0)}
    q = suggest_questions(G, comms, labels)
    rapor = generate(G, comms, coh, labels, god_nodes(G), surprising_connections(G, comms), det, tokens, root, suggested_questions=q)
    (OUT / "GRAPH_REPORT.md").write_text(rapor, encoding="utf-8")
    (OUT / ".graphify_labels.json").write_text(json.dumps({str(k): v for k, v in labels.items()}, ensure_ascii=False), encoding="utf-8")
    to_json(G, comms, str(OUT / "graph.json"), community_labels=labels, force=True)
    # to_json hiperkenarlari korumazsa geri yaz
    yeni = json.loads((OUT / "graph.json").read_text(encoding="utf-8"))
    if len(yeni.get("hyperedges", [])) != len(g["hyperedges"]):
        yeni["hyperedges"] = g["hyperedges"]
        yeni.setdefault("graph", {})["hyperedges"] = g["hyperedges"]
        (OUT / "graph.json").write_text(json.dumps(yeni, ensure_ascii=False, indent=2), encoding="utf-8")
    graphify_exe = Path(sys.executable).parent / "graphify.exe"
    cmd = [str(graphify_exe) if graphify_exe.exists() else "graphify", "export", "html"]
    subprocess.run(cmd, cwd=KOK, check=False, capture_output=True)
    return len(G.nodes), len(G.edges), len(comms), len(yeni.get("hyperedges", g["hyperedges"]))


def main():
    gp = OUT / "graph.json"
    g = json.loads(gp.read_text(encoding="utf-8"))
    esle, neden, by_id = eslesme_bul(g["nodes"])
    if not esle:
        print("Birlestirilecek tekrar yok.")
        if "--yeniden-kumele" not in sys.argv:
            return
    print(f"{len(esle)} tekrar dugum bulundu:")
    for eski, kan in sorted(esle.items(), key=lambda kv: kv[1]):
        print(f"  [{neden[eski]}] {by_id[eski]['label']!r} ({by_id[eski].get('source_file')}) -> {kan}")
    if KURU:
        return
    eski_ad = {n["id"]: n.get("community_name") for n in g["nodes"]}
    d0, k0 = len(g["nodes"]), len(g["links"])
    oz, cift = uygula(g, esle)
    print(f"Kenar: {oz} oz-dongu silindi, {cift} cift kenar teklestirildi.")
    n, e, c, h = yeniden_uret(g, eski_ad)
    print(f"Once: {d0} dugum / {k0} kenar -> Sonra: {n} dugum / {e} kenar, {c} topluluk, {h} hiperkenar")


if __name__ == "__main__":
    main()
