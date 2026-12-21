# -*- coding: utf-8 -*-
"""
DIAGNÓSTICO PUNTUAL (Brasil) — no toca estado.json ni manda avisos de ofertas.

Para cada tarjeta de BRL compara, medido desde ESTE servidor de GitHub:
  1) el precio de la API (el método por tarjeta que usa el bot online)
  2) el precio que lee el bot en la web pública (ld+json)
  3) el precio de tu captura de la web (los valores de REF, escritos abajo)
Además guarda, para ver de dónde sale cada número:
  - los campos completos de las 3 ofertas más baratas de la API (5 y 15 BRL)
  - todos los precios que trae el ld+json de la página, y si el precio de tu captura
    aparece en cualquier parte del HTML
  - desde qué país/red sale este servidor (ipinfo.io)
Resultado: una tabla por Telegram y un archivo JSON con todo el detalle.
"""
import html, json, re, time, random
import requests
import check_price as cp

MONEDA = "BRL"
# Precios de tu captura de la web (eneba.com/es ... brl, 20/12/2026 ~23:10)
REF = {5: 0.78, 10: 1.59, 15: 2.39, 20: 3.28, 25: 3.89, 29: 8.67, 30: 9.85,
       40: 6.54, 50: 7.96, 60: 9.64, 70: 11.21, 100: 15.95, 200: 31.81}
DETALLE_API = (5, 15, 70)   # 5 y 70 salen un ~5 % bajo la web; 15 un ~4,4 %: se guardan completas


def api_edges(slug):
    body = {
        "operationName": "ProductNoCache",
        "variables": {
            "isProductVariantSearch": True, "isCheapestAuctionIncluded": True, "loadCoinsValue": False,
            "currency": "EUR",
            "context": {"country": "ES", "region": "spain", "language": "es_ES"},
            "slug": slug, "language": "es_ES", "version": 3, "abTests": cp.ABTESTS,
            "packContext": {"country": "ES", "region": "spain", "language": "es_ES"},
        },
        "extensions": {"persistedQuery": {"version": 1, "sha256Hash": cp.SHA}},
    }
    r = cp.safe_post("https://graphql.eneba.com/graphql/", json=body, timeout=15)
    if not r or r.status_code != 200:
        return None, f"status {r.status_code if r else 'sin respuesta'}"
    data = r.json()
    if "errors" in data:
        return None, str(data["errors"])[:200]
    try:
        prod = data["data"]["productNoCache"]
        resto = {k: v for k, v in prod.items() if k != "auctions"}
        otros = {k: v for k, v in (prod.get("auctions") or {}).items() if k != "edges"}
        return prod["auctions"]["edges"], {"producto": resto, "auctions_otros": otros}
    except (KeyError, TypeError):
        return None, "sin edges (sin stock o slug erróneo)"


def leer_web(slug, ref, con_idioma=True):
    url = f"https://www.eneba.com/{'es/' if con_idioma else ''}{slug}"
    cab = {"User-Agent": cp.HEADERS["User-Agent"], "Accept": "text/html,application/xhtml+xml",
           "Accept-Language": "es-ES,es;q=0.9,en;q=0.8"}
    out = {"url": url}
    try:
        r = requests.get(url, headers=cab, timeout=20)
        out.update(status=r.status_code, url_final=r.url, bytes=len(r.text))
        pagina = r.text
    except Exception as e:
        out["error"] = str(e)[:150]
        return out
    precios = []
    for m in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.+?)</script>', pagina, re.DOTALL):
        try:
            cp._recoger_precios_json(json.loads(m.group(1)), precios)
        except Exception:
            pass
    out["precios_ldjson"] = sorted(set(precios))
    if precios:
        cent = [round(p * 100) for p in precios]
        cuenta = {}
        for c in cent:
            cuenta[c] = cuenta.get(c, 0) + 1
        mx = max(cuenta.values())
        out["precio_bot"] = min(c for c, n in cuenta.items() if n == mx) / 100
    # ¿aparece el precio de tu captura en el HTML?
    patron = r"\b" + f"{ref:.2f}".replace(".", "[.,]") + r"\b"
    out["captura_en_html"] = bool(re.search(patron, pagina))
    return out


def pct(a, b):
    return None if (a is None or not b) else (a / b - 1) * 100


def main():
    detalle = {"fecha": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()), "tarjetas": {}}
    try:
        ip = requests.get("https://ipinfo.io/json", timeout=8).json()
        detalle["servidor"] = {k: ip.get(k) for k in ("country", "region", "city", "org")}
    except Exception as e:
        detalle["servidor"] = {"error": str(e)[:100]}
    print("Servidor:", detalle["servidor"])

    cfg = cp.MONEDAS[MONEDA]
    filas = []
    for it in cfg["slugs"]:
        v, slug = it["valor"], it["slug"]
        if v not in REF:
            continue
        ref = REF[v]
        edges, extra = api_edges(slug)
        api = None
        reg = {"slug": slug}
        if edges is None:
            reg["api_error"] = extra
        elif v in DETALLE_API:
            reg["api_producto"] = extra
        if edges is not None:
            ok = [e["node"] for e in edges
                  if e["node"].get("isInStock") and e["node"].get("isCurrentlyAvailable")
                  and e["node"]["price"]["amount"] > 0]
            ok.sort(key=lambda n: n["price"]["amount"])
            if ok:
                api = ok[0]["price"]["amount"] / 100
            if v in DETALLE_API:
                reg["api_3_mas_baratas"] = ok[:3]
        time.sleep(random.uniform(1, 2))
        web = leer_web(slug, ref)
        reg["web_es"] = web
        if v in DETALLE_API:   # la misma tarjeta sin /es/ para ver si cambia el precio
            time.sleep(random.uniform(1, 2))
            reg["web_sin_idioma"] = leer_web(slug, ref, con_idioma=False)
        time.sleep(random.uniform(2, 4))
        detalle["tarjetas"][str(v)] = reg
        filas.append((v, api, web.get("precio_bot"), ref))
        print(v, "API", api, "web", web.get("precio_bot"), "captura", ref)

    # Tabla
    lin = [f"{'BRL':>4} {'API':>6} {'web':>6} {'capt.':>6} {'API%':>6} {'web%':>6}"]
    da, dw = [], []
    for v, api, web, ref in filas:
        pa, pw = pct(api, ref), pct(web, ref)
        if pa is not None: da.append(pa)
        if pw is not None: dw.append(pw)
        f = lambda x: f"{x:6.2f}" if x is not None else "   ---"
        g = lambda x: f"{x:+5.1f}%" if x is not None else "   ---"
        lin.append(f"{v:>4} {f(api)} {f(web)} {ref:6.2f} {g(pa)} {g(pw)}")
    media = lambda l: f"{sum(l)/len(l):+.1f}%" if l else "---"
    srv = detalle["servidor"]
    cab = (f"🔬 <b>Diagnóstico {MONEDA}</b>\nServidor: {srv.get('country')} · {srv.get('org')}\n"
           f"API% / web% = diferencia frente a tu captura. Media API {media(da)} · media web {media(dw)}\n\n")
    cp.send_telegram(cab + "<pre>" + "\n".join(lin) + "</pre>")
    texto_json = json.dumps(detalle, indent=1, ensure_ascii=False)
    with open("diagnostico_brl.json", "w", encoding="utf-8") as f:
        f.write(texto_json)          # también queda como artefacto del workflow
    try:
        r = requests.post(f"https://api.telegram.org/bot{cp.TOKEN}/sendDocument",
                          data={"chat_id": cp.CHAT_ID, "caption": "Detalle del diagnóstico (API y web)"},
                          files={"document": ("diagnostico_brl.json", texto_json.encode("utf-8"), "application/json")},
                          timeout=30)
        print("Archivo a Telegram:", r.status_code, r.text[:150])
    except Exception as e:
        print("No se pudo enviar el archivo:", e)
    # Los campos clave también como texto (por si el archivo no se ve)
    for v in DETALLE_API:
        reg = detalle["tarjetas"].get(str(v), {})
        trozo = {"api_producto": reg.get("api_producto"), "ofertas": reg.get("api_3_mas_baratas", [])[:2],
                 "web_precios_ldjson": reg.get("web_es", {}).get("precios_ldjson"),
                 "captura_en_html": reg.get("web_es", {}).get("captura_en_html")}
        t = json.dumps(trozo, ensure_ascii=False, separators=(",", ":"))
        cp.send_telegram(f"🔬 <b>{MONEDA} {v}</b>\n<pre>{html.escape(t[:3500])}</pre>")


if __name__ == "__main__":
    main()
