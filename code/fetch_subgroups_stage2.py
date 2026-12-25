# -*- coding: utf-8 -*-
"""round-011 候选 1（Eurostat ESAW 工位类型 hsw_ph3_01）阶段 2 亚组缓存补拉。

只读取数（Eurostat dissemination API，unit=NR，severity=D_GE4 与 FAT）：
  NACE 行业亚组：nace_r2 = A..U 加 UNK（21 个一位部门加 UNK，不含 TOTAL 与 A_C-N 合计），sex=T，age=TOTAL，2014 与 2024；
  性别亚组：sex = M 与 F，age=TOTAL，nace_r2=TOTAL，2014 与 2024；
  年龄亚组：age = Y_LT25、Y25-54、Y_GE55，sex=T，nace_r2=TOTAL，2014 与 2024。
缓存写入 _cache/，并输出 subgroup_cache_manifest.json（字节、sha256、单元格数与维度核对断言）。
不改任何稿件、台账或锁。
"""
import hashlib
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
CACHE.mkdir(exist_ok=True)
MANIFEST = HERE / "subgroup_cache_manifest.json"

DS = "hsw_ph3_01"
SEVS = ["D_GE4", "FAT"]
NACE = list("ABCDEFGHIJKLMNOPQRSTU") + ["UNK"]
SEX = ["M", "F"]
AGE = ["Y_LT25", "Y25-54", "Y_GE55"]
YEARS = ["2014", "2024"]
EU_AGG = ["EU27_2020", "EU27_2007", "EU28"]


def fetch(params, tag):
    fp = CACHE / (tag + ".json")
    if fp.exists():
        return json.loads(fp.read_text(encoding="utf-8")), "cache"
    q = {"format": "JSON", "lang": "EN"}
    q.update(params)
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/%s?%s" % (
        DS, urllib.parse.urlencode(q, doseq=True))
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=180) as r:
                d = json.load(r)
            fp.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
            return d, "fetched"
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(3 * (attempt + 1))
    raise last


def sha256(fp):
    h = hashlib.sha256()
    h.update(fp.read_bytes())
    return h.hexdigest()


def main():
    specs = []
    for y in YEARS:
        specs.append(("nace_" + y, {
            "unit": "NR", "sex": ["T"], "age": ["TOTAL"], "nace_r2": NACE,
            "severity": SEVS, "time": [y]}, {"nace_r2": len(NACE), "sex": 1, "age": 1}))
        specs.append(("sex_" + y, {
            "unit": "NR", "sex": SEX, "age": ["TOTAL"], "nace_r2": ["TOTAL"],
            "severity": SEVS, "time": [y]}, {"nace_r2": 1, "sex": len(SEX), "age": 1}))
        specs.append(("age_" + y, {
            "unit": "NR", "sex": ["T"], "age": AGE, "nace_r2": ["TOTAL"],
            "severity": SEVS, "time": [y]}, {"nace_r2": 1, "sex": 1, "age": len(AGE)}))

    chk = {"total": 0, "failed": 0, "items": []}

    def need(cond, msg):
        chk["total"] += 1
        if not cond:
            chk["failed"] += 1
        chk["items"].append({"ok": bool(cond), "msg": msg})
        return cond

    files = {}
    for tag, params, expect in specs:
        d, src = fetch(params, "%s_NR_%s" % (DS, tag))
        fp = CACHE / ("%s_NR_%s.json" % (DS, tag))
        ids = d["id"]
        sizes = d["size"]
        dims = dict(zip(ids, sizes))
        # geo dimension must have 34 codes (31 countries + 3 aggregates)
        geo_cats = list(d["dimension"]["geo"]["category"]["label"].keys())
        countries = sorted(g for g in geo_cats if len(g) == 2 and g.isalpha() and g not in ("EU", "ZK"))
        need(len(geo_cats) == 34, "%s geo 34 codes (got %d)" % (tag, len(geo_cats)))
        need(len(countries) == 31, "%s 31 country codes (got %d)" % (tag, len(countries)))
        need(dims.get("unit") == 1, "%s unit dimension size 1" % tag)
        need(dims.get("freq") == 1, "%s freq dimension size 1" % tag)
        need(dims.get("severity") == 2, "%s severity dimension size 2" % tag)
        need(dims.get("wrkstat") == 5, "%s wrkstat dimension size 5" % tag)
        need(dims.get("time") == 1, "%s time dimension size 1" % tag)
        for k, v in expect.items():
            need(dims.get(k) == v, "%s %s dimension size %d (got %s)" % (tag, k, v, dims.get(k)))
        nval = len(d.get("value", {}))
        nstat = len(d.get("status", {}))
        need(nval > 0, "%s has values (%d)" % (tag, nval))
        files[tag] = {
            "file": fp.name,
            "bytes": fp.stat().st_size,
            "sha256": sha256(fp),
            "source": src,
            "updated": d.get("updated"),
            "label": d.get("label"),
            "dims": dims,
            "values": nval,
            "status_cells": nstat,
            "geo_codes": len(geo_cats),
            "country_codes": len(countries),
            "params": params,
        }
        print(tag, "ok", fp.stat().st_size, "bytes,", nval, "values,", nstat, "status", "src=" + src)

    out = {"dataset": DS, "fetched_at": time.strftime("%Y-%m-%d %H:%M:%S"),
           "files": files, "checks": chk}
    MANIFEST.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("CHECKS", chk["total"], "failed", chk["failed"])
    print("WROTE", MANIFEST)
    assert chk["failed"] == 0


if __name__ == "__main__":
    main()
