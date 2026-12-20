# ╔══════════════════════════════════════════════════════════════════════════════╗
# ║  ENEBA PRICE TRACKER (MÁRGENES DINÁMICOS PORCENTUALES Y ANTI-SPAM)          ║
# ║  Trackea ratios de tarjetas Xbox en Eneba y avisa por Telegram                ║
# ╚══════════════════════════════════════════════════════════════════════════════╝
#
# CAMBIOS (dic 2026):
#  - Estado: lectura en "raw" (sin el límite de 1 MB), JSON compacto, historial de
#    HISTORIAL_DIAS días y recorte tras fusionar. Si no se puede leer estado.json,
#    la ejecución se cancela y NO se guarda nada (antes empezaba de cero y lo pisaba).
#  - Avisos falsos: antes de avisar se lee el precio de la web pública de la tarjeta y
#    se recalcula el ratio con él. Fantasmas -> aviso silencioso "👻"; web ilegible ->
#    aviso marcado "SIN CONFIRMAR".
#  - abTests vacío (ABTESTS = []).

# ─── SHA (ACTUALIZAR SI LA API FALLA) ────────────────────────────────────────
SHA = "8fd97a6d2641e0005bfdc37da4eb437f53ff00cfaefb3720a6515358633f9d62_7919258b69f283ad418d5c8481719850230a35208369ff072c78fa9b2fab9dc942bcd340c5fd347322076b2932cc7731664d5ccfa836b744013480079fef4f03"

# ─── AJUSTES NUEVOS ───────────────────────────────────────────────────────────
# Pruebas A/B que se envían a Eneba. Vacío = petición "limpia" (en el bot del PC,
# con esto desaparecieron los saltos de precios fantasma).
ABTESTS = []

# Días de historial que se guardan en estado.json. Lo anterior se descarta.
HISTORIAL_DIAS = 30

# Antes de avisar, el bot mira el precio de la página pública de la tarjeta y
# recalcula el ratio con ESE precio. Se avisa solo si sigue cumpliendo el objetivo
# (con esta pequeña tolerancia para redondeos de céntimos).
TOLERANCIA_WEB = 0.995

# ─── MÁRGENES DINÁMICOS EXIGENTES (PORCENTAJES VS MERCADO) ──────────────────── ────────────────────
# > 1.00 significa Arbitraje (ganas dinero frente al cambio oficial del banco).
# Filtro avanzado para evitar alertas con precios normales de mercado.
MARGENES_OBJETIVO = {
    "BRL": 1.090,   # 🇧🇷 Exiges un +9.0% sobre el mercado (Evita alertas con el +7.6% de hoy)
    "COP": 1.050,   # 🇨🇴 Exiges un +5.0% sobre el mercado (Evita alertas con el +3.6% de hoy)
    "ZAR": 1.045,   # 🇿🇦 Exiges un +4.5% sobre el mercado (Evita alertas con el +3.2% de hoy)
    "SAR": 1.035,   # 🇸🇦 Exiges un +3.5% sobre el mercado (Evita alertas con el +2.3% de hoy)
    
    # Monedas estables o caras donde superar al banco ya es una anomalía brutal:
    "TRY": 1.015,   # 🇹🇷 Exiges un +1.5% sobre el mercado oficial.
    "TWD": 1.015,   # 🇹🇼 Exiges un +1.5% sobre el mercado oficial.
    "HKD": 1.015,   # 🇭🇰 Exiges un +1.5% sobre el mercado oficial.
    "JPY": 1.005,   # 🇯🇵 Exiges un +0.5% (Solo avisa si consigues más yenes de lo que vale el euro)
    "CLP": 1.030,   # 🇨🇱 Exiges un +3.0% sobre el mercado oficial.
}

# Margen de aviso de "atraco" (Cuando el precio se infla demasiado en Eneba)
MARGEN_ALTO_ATRACO = 0.90  # Si el ratio es peor que un -10% vs mercado, avisa de precio alto

# % de mejora necesaria sobre la última alerta para volver a alertar (anti-spam consistente)
MARGEN_REALERTA_PCT = 0.6  # ej: 0.6 = se necesita un +0.6% de mejora sobre el último ratio alertado

# ─── CONFIGURACIÓN DE MONEDAS ─────────────────────────────────────────────────
MONEDAS = {
    "TRY": {
        "nombre": "Lira turca",
        "bandera": "🇹🇷",
        "slugs": [
            {"slug": "xbox-xbox-live-gift-card-25-try-xbox-live-key-turkey",  "valor": 25},
            {"slug": "xbox-xbox-live-gift-card-50-try-xbox-live-key-turkey",  "valor": 50},
            {"slug": "xbox-xbox-live-gift-card-100-try-xbox-live-key-turkey", "valor": 100},
            {"slug": "xbox-xbox-live-gift-card-250-try-xbox-live-key-turkey", "valor": 250},
            {"slug": "xbox-xbox-live-gift-card-300-try-xbox-live-key-turkey", "valor": 300},
            {"slug": "xbox-xbox-live-gift-card-500-try-xbox-live-key-turkey", "valor": 500},
            {"slug": "xbox-xbox-live-gift-card-1000-try-xbox-live-key-turkey", "valor": 1000},
            {"slug": "xbox-xbox-live-gift-card-1500-try-xbox-live-key-turkey", "valor": 1500},
            {"slug": "xbox-xbox-live-gift-card-3000-try-xbox-live-key-turkey", "valor": 3000},
            {"slug": "xbox-xbox-live-gift-card-5000-try-xbox-live-key-turkey", "valor": 5000},
            {"slug": "xbox-xbox-live-gift-card-7500-try-xbox-live-key-turkey", "valor": 7500},
            {"slug": "xbox-xbox-live-gift-card-10000-try-xbox-live-key-turkey", "valor": 10000},
        ],
    },
    "BRL": {
        "nombre": "Real brasileño",
        "bandera": "🇧🇷",
        "slugs": [
            {"slug": "xbox-xbox-live-gift-card-5-brl-xbox-live-key-brazil",   "valor": 5},
            {"slug": "xbox-xbox-live-gift-card-10-brl-xbox-live-key-brazil",  "valor": 10},
            {"slug": "xbox-xbox-live-gift-card-15-brl-xbox-live-key-brazil",  "valor": 15},
            {"slug": "xbox-xbox-live-gift-card-20-brl-xbox-live-key-brazil",  "valor": 20},
            {"slug": "xbox-xbox-live-gift-card-25-brl-xbox-live-key-brazil",  "valor": 25},
            {"slug": "xbox-xbox-live-gift-card-29-brl-xbox-live-key-brazil",  "valor": 29},
            {"slug": "xbox-xbox-live-gift-card-30-brl-xbox-live-key-brazil",  "valor": 30},
            {"slug": "xbox-xbox-live-gift-card-40-brl-xbox-live-key-brazil",  "valor": 40},
            {"slug": "xbox-xbox-live-gift-card-50-brl-xbox-live-key-brazil",  "valor": 50},
            {"slug": "xbox-xbox-live-gift-card-60-brl-xbox-live-key-brazil",  "valor": 60},
            {"slug": "xbox-xbox-live-gift-card-70-brl-xbox-live-key-brazil",  "valor": 70},
            {"slug": "xbox-xbox-live-gift-card-100-brl-xbox-live-key-brazil", "valor": 100},
            {"slug": "xbox-xbox-live-gift-card-200-brl-xbox-live-key-brazil", "valor": 200},
        ],
    },
    "CLP": {
        "nombre": "Peso chileno",
        "bandera": "🇨🇱",
        "slugs": [
            {"slug": "xbox-xbox-live-gift-card-10-000-clp-xbox-live-key-chile", "valor": 10000},
            {"slug": "xbox-xbox-live-gift-card-20-000-clp-xbox-live-key-chile", "valor": 20000},
            {"slug": "xbox-xbox-live-gift-card-35-000-clp-xbox-live-key-chile", "valor": 35000},
        ],
    },
    "COP": {
        "nombre": "Peso colombiano",
        "bandera": "🇨🇴",
        "slugs": [
            {"slug": "xbox-xbox-live-gift-card-30-000-cop-key-colombia",   "valor": 30000},
            {"slug": "xbox-xbox-live-gift-card-55-000-cop-key-colombia",   "valor": 55000},
            {"slug": "xbox-xbox-live-gift-card-100-000-cop-key-colombia",  "valor": 100000},
            {"slug": "xbox-xbox-live-gift-card-150-000-cop-key-colombia",  "valor": 150000},
        ],
    },
    "ZAR": {
        "nombre": "Rand sudafricano",
        "bandera": "🇿🇦",
        "slugs": [
            {"slug": "xbox-xbox-live-gift-card-50-zar-xbox-live-key-south-africa",  "valor": 50},
            {"slug": "xbox-xbox-live-gift-card-100-zar-xbox-live-key-south-africa", "valor": 100},
            {"slug": "xbox-xbox-live-gift-card-120-zar-xbox-live-key-south-africa", "valor": 120},
            {"slug": "xbox-xbox-live-gift-card-150-zar-xbox-live-key-south-africa", "valor": 150},
            {"slug": "xbox-xbox-live-gift-card-200-zar-xbox-live-key-south-africa", "valor": 200},
            {"slug": "xbox-xbox-live-gift-card-250-zar-xbox-live-key-south-africa", "valor": 250},
            {"slug": "xbox-xbox-live-gift-card-300-zar-xbox-live-key-south-africa", "valor": 300},
            {"slug": "xbox-xbox-live-gift-card-350-zar-xbox-live-key-south-africa", "valor": 350},
            {"slug": "xbox-xbox-live-gift-card-450-zar-xbox-live-key-south-africa", "valor": 450},
            {"slug": "xbox-xbox-live-gift-card-500-zar-xbox-live-key-south-africa", "valor": 500},
            {"slug": "xbox-xbox-live-gift-card-550-zar-xbox-live-key-south-africa", "valor": 550},
            {"slug": "xbox-xbox-live-gift-card-600-zar-xbox-live-key-south-africa", "valor": 600},
        ],
    },
    "SAR": {
        "nombre": "Riyal saudí",
        "bandera": "🇸🇦",
        "slugs": [
            {"slug": "xbox-xbox-live-gift-card-50-sar-xbox-live-key-saudi-arabia",  "valor": 50},
            {"slug": "xbox-xbox-live-gift-card-100-usd-xbox-live-key-saudi-arabia", "valor": 100},
            {"slug": "xbox-xbox-live-gift-card-200-sar-xbox-live-key-saudi-arabia", "valor": 200},
            {"slug": "xbox-xbox-live-gift-card-300-sar-xbox-live-key-saudi-arabia", "valor": 300},
        ],
    },
    "TWD": {
        "nombre": "Dólar taiwanés",
        "bandera": "🇹🇼",
        "slugs": [
            {"slug": "xbox-xbox-live-gift-card-200-twd-xbox-live-key-taiwan",  "valor": 200},
            {"slug": "xbox-xbox-live-gift-card-250-twd-xbox-live-key-taiwan",  "valor": 250},
            {"slug": "xbox-xbox-live-gift-card-500-twd-xbox-live-key-taiwan",  "valor": 500},
            {"slug": "xbox-xbox-live-gift-card-1000-twd-xbox-live-key-taiwan", "valor": 1000},
            {"slug": "xbox-xbox-live-gift-card-2000-twd-xbox-live-key-taiwan", "valor": 2000},
        ],
    },
    "HKD": {
        "nombre": "Dólar de Hong Kong",
        "bandera": "🇭🇰",
        "slugs": [
            {"slug": "xbox-xbox-live-gift-card-150-hkd-xbox-live-key-hong-kong", "valor": 150},
            {"slug": "xbox-xbox-live-gift-card-300-hkd-xbox-live-key-hong-kong", "valor": 300},
            {"slug": "xbox-xbox-live-gift-card-600-hkd-xbox-live-key-hong-kong", "valor": 600},
        ],
    },
    "JPY": {
        "nombre": "Yen japonés",
        "bandera": "🇯🇵",
        "slugs": [
            {"slug": "xbox-xbox-live-gift-card-1000-jpy-xbox-live-key-japan",  "valor": 1000},
            {"slug": "xbox-xbox-live-gift-card-1500-jpy-xbox-live-key-japan",  "valor": 1500},
            {"slug": "xbox-xbox-live-gift-card-2000-jpy-xbox-live-key-japan",  "valor": 2000},
            {"slug": "xbox-xbox-live-gift-card-2500-jpy-xbox-live-key-japan",  "valor": 2500},
            {"slug": "xbox-xbox-live-gift-card-3000-jpy-xbox-live-key-japan",  "valor": 3000},
            {"slug": "xbox-xbox-live-gift-card-5000-jpy-xbox-live-key-japan",  "valor": 5000},
            {"slug": "xbox-xbox-live-gift-card-10-000-jpy-xbox-live-key-japan", "valor": 10000},
        ],
    },
}

# ─── IMPORTS ──────────────────────────────────────────────────────────────────
import os
import json
import time
import csv
import io
import base64
import requests
import random
import yaml
import re
import sys
from datetime import datetime, timezone, timedelta

# ─── SESIÓN PERSISTENTE (MEJORA ANTI-BAN) ─────────────────────────────────────
session = requests.Session()

# ─── MÁRGENES MANUALES (OPCIONAL) ─────────────────────────────────────────────
# Carga margenes_manuales.yml si existe. Si no existe o está vacío, no afecta
# al funcionamiento normal del script (todo sigue con cálculo automático).
MARGENES_MANUALES = {}
try:
    with open("margenes_manuales.yml", "r", encoding="utf-8") as f:
        contenido_yaml = yaml.safe_load(f)
        if isinstance(contenido_yaml, dict):
            MARGENES_MANUALES = contenido_yaml
    print(f"✅ margenes_manuales.yml cargado: {MARGENES_MANUALES}")
except FileNotFoundError:
    print("ℹ️ No se encontró margenes_manuales.yml. Usando solo márgenes automáticos.")
except Exception as e:
    print(f"⚠️ Error al cargar margenes_manuales.yml: {e}")


def obtener_margen_manual(moneda, estado):
    """
    Devuelve (valor_float, es_valido) para el ratio manual de una moneda.
    - Si no hay valor manual (None o ausente) -> (None, True), se usará el automático.
    - Si hay valor y es convertible a float (corrigiendo coma por punto) -> (valor, True).
    - Si hay valor pero no es convertible -> (None, False), se avisa por Telegram una vez.
    """
    valor = MARGENES_MANUALES.get(moneda)
    if valor is None:
        return None, True

    try:
        if isinstance(valor, str):
            valor = valor.replace(",", ".")
        valor_float = float(valor)
        # Si ahora es válido, limpiar el flag de aviso por si antes era inválido
        if "margen_manual_invalido_alertado" in estado:
            estado["margen_manual_invalido_alertado"].pop(moneda, None)
        return valor_float, True
    except (ValueError, TypeError):
        # Aviso por Telegram una sola vez (anti-spam usando estado)
        if "margen_manual_invalido_alertado" not in estado:
            estado["margen_manual_invalido_alertado"] = {}
        if not estado["margen_manual_invalido_alertado"].get(moneda):
            send_telegram(
                f"⚠️ <b>Valor manual inválido para {moneda}</b>\n"
                f"El valor '{valor}' en margenes_manuales.yml no es un número válido.\n"
                f"Se usará el cálculo automático mientras tanto."
            )
            estado["margen_manual_invalido_alertado"][moneda] = True
        return None, False

# ─── TELEGRAM ─────────────────────────────────────────────────────────────────
TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

# ─── GITHUB API ───────────────────────────────────────────────────────────────
GITHUB_REPO = "lonyon-lab/enebaalert"
GITHUB_FILE = "estado.json"
GITHUB_TOKEN = os.environ["GH_TOKEN"]
GITHUB_HEADERS = {
    "Authorization": f"token {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json"
}

# ─── HEADERS ENEBA ────────────────────────────────────────────────────────────
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:143.0) Gecko/20100101 Firefox/143.0",
    "Accept": "*/*",
    "Accept-Language": "es_ES",
    "content-type": "application/json",
    "Origin": "https://www.eneba.com",
    "Referer": "https://www.eneba.com/",
    "Connection": "keep-alive"
}
session.headers.update(HEADERS)

HORAS_RECHECK_SIN_STOCK = 2

# ─── FUNCIONES CON REINTENTOS (SAFE_GET / SAFE_POST) ─────────────────────────
def safe_get(url, **kwargs):
    for intento in range(3):
        try:
            resp = session.get(url, timeout=kwargs.get("timeout", 10), headers=kwargs.get("headers"), params=kwargs.get("params"))
            if resp.status_code not in (429, 500, 502, 503, 504):  # Reintentamos 429 y 5xx
                return resp
            time.sleep(1 * (intento + 1))
        except Exception:
            time.sleep(1 * (intento + 1))
    return None

def safe_post(url, **kwargs):
    for intento in range(3):
        try:
            resp = session.post(url, timeout=kwargs.get("timeout", 10), json=kwargs.get("json"), headers=kwargs.get("headers"))
            if resp.status_code not in (429, 500, 502, 503, 504):  # Reintentamos 429 y 5xx
                return resp
            time.sleep(1 * (intento + 1))
        except Exception:
            time.sleep(1 * (intento + 1))
    return None

def safe_put(url, **kwargs):
    for intento in range(3):
        try:
            resp = session.put(url, timeout=kwargs.get("timeout", 10), json=kwargs.get("json"), headers=kwargs.get("headers"))
            if resp.status_code not in (409, 429, 500, 502, 503, 504):  # Reintentamos 409, 429 y 5xx
                return resp
            time.sleep(1 * (intento + 1))
        except Exception:
            time.sleep(1 * (intento + 1))
    return None

# ─── FUNCIONES ORIGINALES DE TELEGRAM, API Y GITHUB ───────────────────────────
def send_telegram(msg, silencioso=False):
    """Envía un mensaje. silencioso=True -> sin sonido. Devuelve True si Telegram lo aceptó."""
    try:
        params = {"chat_id": CHAT_ID, "text": msg, "parse_mode": "HTML"}
        if silencioso:
            params["disable_notification"] = "true"
        r = safe_get(
            f"https://api.telegram.org/bot{TOKEN}/sendMessage",
            params=params,
            timeout=10
        )
        return bool(r is not None and r.status_code == 200)
    except Exception as e:
        print(f"Error enviando Telegram: {e}")
        return False

def send_telegram_file(filename, content, caption=""):
    # Punto 6: Usar reintentos para envío de archivos a Telegram
    for intento in range(3):
        try:
            resp = session.post(
                f"https://api.telegram.org/bot{TOKEN}/sendDocument",
                data={"chat_id": CHAT_ID, "caption": caption},
                files={"document": (filename, content, "text/csv")},
                timeout=30
            )
            if resp and resp.status_code not in (429, 500, 502, 503, 504):
                return
            time.sleep(1 * (intento + 1))
        except Exception as e:
            print(f"Error enviando archivo Telegram: {e}")
            time.sleep(1 * (intento + 1))

# --- Fallback de tipo de cambio ---
def get_tipo_cambio_real(monedas, estado):
    # Intentar obtener tipo de cambio actual
    try:
        r = safe_get("https://open.er-api.com/v6/latest/EUR", timeout=5)
        if r and r.status_code == 200:
            rates = r.json().get("rates", {})
            nuevos = {m: rates[m] for m in monedas if m in rates}
            # Guardar como fallback en estado
            estado["ultimos_tipos_cambio"] = nuevos
            return nuevos
    except Exception:
        pass
    # Devolver última tasa guardada (fallback)
    return estado.get("ultimos_tipos_cambio", {})

def get_price(slug, estado):
    body = {
        "operationName": "ProductNoCache",
        "variables": {
            "isProductVariantSearch": True,
            "isCheapestAuctionIncluded": True,
            "loadCoinsValue": False,
            "currency": "EUR",
            "context": {"country": "ES", "region": "spain", "language": "es_ES"},
            "slug": slug,
            "language": "es_ES",
            "version": 3,
            "abTests": ABTESTS,
            "packContext": {"country": "ES", "region": "spain", "language": "es_ES"}
        },
        "extensions": {
            "persistedQuery": {"version": 1, "sha256Hash": SHA}
        }
    }

    # Confirmación de SHA inválido: reintentar varias veces con pausa antes de darlo
    # por bueno, ya que Eneba a veces devuelve este error de forma puntual y transitoria.
    INTENTOS_CONFIRMACION_SHA = 4
    ESPERA_ENTRE_INTENTOS = 3  # segundos

    for intento_sha in range(INTENTOS_CONFIRMACION_SHA):
        try:
            r = safe_post(
                "https://graphql.eneba.com/graphql/",
                json=body,
                timeout=10
            )
            if not r or r.status_code != 200:
                print(f"❌ Error de red o API caída (status {r.status_code if r else 'no response'})")
                return None, "api_error"

            data = r.json()

            if "errors" in data:
                error_msg = str(data["errors"])
                if "PersistedQueryNotFound" in error_msg or "Invalid extended query" in error_msg:
                    if intento_sha < INTENTOS_CONFIRMACION_SHA - 1:
                        print(f"⚠️ Posible SHA inválido (intento {intento_sha+1}/{INTENTOS_CONFIRMACION_SHA}), reintentando en {ESPERA_ENTRE_INTENTOS}s...")
                        time.sleep(ESPERA_ENTRE_INTENTOS)
                        continue
                    print(f"❌ SHA Inválido confirmado tras {INTENTOS_CONFIRMACION_SHA} intentos.")
                    if not estado.get("sha_error_alertado", False):
                        send_telegram(
                            "⚠️ <b>SHA de Eneba ha cambiado o es inválido</b>\n"
                            "La API ha respondido con errores de Query persistida."
                        )
                        estado["sha_error_alertado"] = True
                    return None, "sha_error"
                else:
                    print(f"⚠️ Error GraphQL genérico: {error_msg}")
                    return None, "api_error"

            if estado.get("sha_error_alertado", False):
                send_telegram("✅ <b>Tracker Recuperado:</b> El SHA de Eneba vuelve a funcionar de forma automática.")
                estado["sha_error_alertado"] = False

            try:
                edges = data["data"]["productNoCache"]["auctions"]["edges"]
            except (KeyError, TypeError):
                return None, "sin_stock"

            prices_con_stock = [
                e["node"]["price"]["amount"]
                for e in edges
                if e["node"]["isInStock"]
                and e["node"]["isCurrentlyAvailable"]
                and e["node"]["price"]["amount"] > 0
            ]
            if prices_con_stock:
                return min(prices_con_stock), "ok"
            else:
                return None, "sin_stock"

        except Exception as e:
            print(f"Error de red en {slug}: {e}")
            return None, "api_error"

URL_ESTADO = f"https://api.github.com/repos/{GITHUB_REPO}/contents/{GITHUB_FILE}"
# Con este Accept GitHub devuelve el archivo tal cual (sin el límite de 1 MB de la API normal).
GITHUB_HEADERS_RAW = {**GITHUB_HEADERS, "Accept": "application/vnd.github.raw+json"}

def estado_vacio():
    return {"monedas": {}, "historial": [], "resumenes": {}, "stock": {},
            "sha_error_alertado": False, "ultimos_tipos_cambio": {}}

def normalizar_estado(estado):
    for clave, defecto in estado_vacio().items():
        estado.setdefault(clave, defecto)
    return estado

def leer_estado_remoto():
    """
    Lee estado.json de GitHub. Devuelve (resultado, datos, sha):
      "ok"        -> archivo leído (datos = dict, sha = sha actual)
      "no_existe" -> el archivo no existe todavía (404): empezar de cero es legítimo
      "error"     -> no se ha podido leer: NO se debe empezar de cero ni sobrescribir
    """
    for intento in range(3):
        try:
            meta = safe_get(URL_ESTADO, headers=GITHUB_HEADERS, timeout=15)
            if meta is None:
                raise RuntimeError("sin respuesta de GitHub")
            if meta.status_code == 404:
                return "no_existe", None, None
            if meta.status_code != 200:
                raise RuntimeError(f"GitHub devolvió {meta.status_code}")
            sha = meta.json().get("sha")

            raw = safe_get(URL_ESTADO, headers=GITHUB_HEADERS_RAW, timeout=30)
            if raw is None or raw.status_code != 200:
                raise RuntimeError(f"lectura raw fallida ({raw.status_code if raw is not None else 'sin respuesta'})")
            datos = json.loads(raw.content.decode("utf-8"))
            if not isinstance(datos, dict):
                raise ValueError("estado.json no es un objeto JSON")
            return "ok", datos, sha
        except Exception as e:
            print(f"⚠️ Error leyendo estado (intento {intento+1}/3): {e}")
            time.sleep(3 * (intento + 1))
    return "error", None, None

def cargar_estado():
    """Devuelve (estado, fallo). Si fallo=True, estado es None y no hay que tocar nada."""
    resultado, datos, _ = leer_estado_remoto()
    if resultado == "error":
        return None, True
    if resultado == "no_existe":
        return estado_vacio(), False
    return normalizar_estado(datos), False

def recortar_historial(estado, ahora):
    """Deja solo los últimos HISTORIAL_DIAS días. Lo anterior se descarta."""
    limite = (ahora - timedelta(days=HISTORIAL_DIAS)).isoformat()
    estado["historial"] = [h for h in estado.get("historial", []) if h.get("timestamp", "") >= limite]

def guardar_estado(estado, ahora=None):
    ahora = ahora or datetime.now(timezone.utc)
    # Fusión con reintentos ante 409 Conflict (condición de carrera):
    # en cada intento se lee el estado remoto actual, se fusiona con el local y se guarda.
    for intento in range(3):
        try:
            resultado, remoto, sha = leer_estado_remoto()
            if resultado == "error":
                # No se ha podido leer lo que hay en GitHub: no se guarda nada para no pisarlo.
                print("❌ No he podido leer el estado remoto; no guardo nada para no sobrescribirlo.")
                return False
            remoto = remoto or {}

            # 🛑 ABORTO DE SEGURIDAD: El historial se ha vaciado a 0 inesperadamente
            historial_viejo = len(remoto.get("historial", []))
            historial_nuevo = len(estado.get("historial", []))
            if historial_viejo > 0 and historial_nuevo == 0:
                print("🛑 ABORTO DE SEGURIDAD: El historial se ha vaciado a 0 inesperadamente.")
                return False

            # Fusionar si existe estado remoto (previene pérdida de datos en conflictos)
            if remoto:
                # --- Historial: unión sin duplicados por (moneda, timestamp) ---
                claves_locales = {(e["moneda"], e["timestamp"]) for e in estado.get("historial", [])}
                for e in remoto.get("historial", []):
                    if (e["moneda"], e["timestamp"]) not in claves_locales:
                        estado["historial"].append(e)

                # --- Stock: gana el que tenga ultima_comprobacion más reciente ---
                for slug, info_rem in remoto.get("stock", {}).items():
                    if slug not in estado.get("stock", {}):
                        estado["stock"][slug] = info_rem
                    else:
                        ts_loc = estado["stock"][slug].get("ultima_comprobacion", "")
                        ts_rem = info_rem.get("ultima_comprobacion", "")
                        if ts_rem > ts_loc:
                            estado["stock"][slug] = info_rem

                # --- monedas, resumenes, sha_error_alertado, ultimos_tipos_cambio ---
                # Se mantiene el estado local (lo que esta ejecución ha calculado).

            # El recorte va DESPUÉS de fusionar: si no, la fusión volvería a meter
            # lo antiguo que aún está en el archivo remoto y nunca se reduciría.
            recortar_historial(estado, ahora)

            # Timestamp de última actualización, usado por /status en el bot de Telegram
            estado["ultima_actualizacion"] = datetime.now(timezone.utc).isoformat()
            # Sin sangrías ni espacios: el archivo pesa bastante menos.
            contenido = json.dumps(estado, separators=(",", ":")).encode("utf-8")

            body = {
                "message": "Actualizar estado",
                "content": base64.b64encode(contenido).decode("utf-8"),
            }
            if sha:
                body["sha"] = sha

            res_put = safe_put(URL_ESTADO, headers=GITHUB_HEADERS, json=body, timeout=30)

            if res_put is not None and res_put.status_code in (200, 201):
                print(f"Estado guardado en GitHub ✅ ({len(contenido)/1024:.0f} KB, {len(estado['historial'])} entradas de historial)")
                return True
            elif res_put is not None and res_put.status_code == 409:
                print(f"⚠️ Conflicto 409 (intento {intento+1}/3), recargando y fusionando...")
                time.sleep(1)
                continue
            else:
                print(f"❌ Error inesperado al guardar: {res_put.status_code if res_put is not None else 'sin respuesta'}")
                return False

        except Exception as e:
            print(f"Error guardando estado: {e}")
            return False

    print("❌ No se pudo guardar el estado tras 3 intentos por conflictos.")
    return False

def debe_comprobar_slug(slug, estado, ahora):
    info = estado.get("stock", {}).get(slug)
    if info is None:
        return True
    if info.get("tiene_stock"):
        return True
    ultima = info.get("ultima_comprobacion")
    if not ultima:
        return True
    try:
        diff = ahora - datetime.fromisoformat(ultima)
        return diff >= timedelta(hours=HORAS_RECHECK_SIN_STOCK)
    except Exception:
        return True

def actualizar_stock_slug(slug, tiene_stock, ahora, estado):
    if "stock" not in estado:
        estado["stock"] = {}
    estado["stock"][slug] = {
        "tiene_stock": tiene_stock,
        "ultima_comprobacion": ahora.isoformat()
    }

def get_ratios_moneda(config, estado, ahora):
    resultados = []
    for item in config["slugs"]:
        slug = item["slug"]
        valor = item["valor"]

        if not debe_comprobar_slug(slug, estado, ahora):
            print(f"  {valor} = ⚫ Sin stock (sin recomprobar todavía)")
            resultados.append({"valor": valor, "precio_eur": None, "ratio": None, "stock": "sin_stock"})
            continue

        price_cents, estado_slug = get_price(slug, estado)

        if estado_slug == "api_error":
            print(f"  {valor} = ⚠️ Error API (estado sin cambios)")
            resultados.append({"valor": valor, "precio_eur": None, "ratio": None, "stock": "api_error"})
            continue

        if estado_slug == "sha_error":
            print(f"  {valor} = ⚠️ SHA inválido")
            resultados.append({"valor": valor, "precio_eur": None, "ratio": None, "stock": "sha_error"})
            continue

        if estado_slug == "ok":
            actualizar_stock_slug(slug, True, ahora, estado)
            price_eur = price_cents / 100
            ratio = valor / price_eur
            resultados.append({"valor": valor, "precio_eur": price_eur, "ratio": ratio, "stock": "ok"})
            print(f"  {valor} = {price_eur:.2f}€ → {ratio:.2f}/€")
        else:
            actualizar_stock_slug(slug, False, ahora, estado)
            resultados.append({"valor": valor, "precio_eur": None, "ratio": None, "stock": "sin_stock"})
            print(f"  {valor} = ⚫ Sin stock")

        # JITTER: Pausa aleatoria para evitar detección de bot (valor reducido)
        time.sleep(random.uniform(0.3, 0.7))
    return resultados

# ─── CONFIRMACIÓN CONTRA LA WEB PÚBLICA (ANTI-FANTASMA) ───────────────────────
def _recoger_precios_json(obj, salida):
    """Recorre un árbol JSON y añade a 'salida' todos los valores 'price' numéricos."""
    if isinstance(obj, dict):
        p = obj.get("price")
        if p is not None:
            try:
                salida.append(float(str(p).replace(",", ".")))
            except ValueError:
                pass
        for v in obj.values():
            _recoger_precios_json(v, salida)
    elif isinstance(obj, list):
        for v in obj:
            _recoger_precios_json(v, salida)

def precio_web(slug):
    """Precio en euros que enseña la página pública de la tarjeta. None si no se puede leer."""
    cabeceras = {
        "User-Agent": HEADERS["User-Agent"],
        "Accept": "text/html,application/xhtml+xml",
        "Accept-Language": "es-ES,es;q=0.9,en;q=0.8",
    }
    html = None
    for url in (f"https://www.eneba.com/es/{slug}", f"https://www.eneba.com/{slug}"):
        for intento in range(2):
            try:
                r = requests.get(url, headers=cabeceras, timeout=15)
                if r.status_code == 200 and r.text:
                    html = r.text
                    break
            except Exception as e:
                print(f"  ⚠️ Error leyendo la web ({url}): {e}")
            time.sleep(1.5)
        if html:
            break
    if not html:
        return None

    precios = []
    for m in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.+?)</script>', html, re.DOTALL):
        try:
            data = json.loads(m.group(1))
        except Exception:
            continue
        _recoger_precios_json(data, precios)
    precios = [p for p in precios if p > 0]
    if not precios:
        return None

    # Precio más repetido (el principal); en empate, el más barato.
    centimos = [round(p * 100) for p in precios]
    conteo = {}
    for c in centimos:
        conteo[c] = conteo.get(c, 0) + 1
    maximo = max(conteo.values())
    return min(c for c, n in conteo.items() if n == maximo) / 100

def confirmar_en_web(moneda, config, candidatas, umbral_compra, estado_moneda):
    """
    Comprueba en la web pública las tarjetas candidatas a aviso y recalcula su ratio
    con el precio de la web. Devuelve (alertables, descartadas):
      alertables  -> lista de {valor, precio_eur, ratio, confirmado}
                     (confirmado=False si no se pudo leer la web: se avisa "SIN CONFIRMAR")
      descartadas -> lista de {valor, precio_api, precio_web} (la web no cumple el objetivo)
    También avisa en silencio (una vez) si la web deja de poder leerse, y cuando se recupera.
    """
    slugs = {i["valor"]: i["slug"] for i in config["slugs"]}
    alertables, descartadas = [], []
    web_leida = False
    web_fallo = False

    for n, r in enumerate(candidatas):
        if n > 0:
            time.sleep(random.uniform(1, 3))
        precio = precio_web(slugs[r["valor"]])
        if precio is None:
            web_fallo = True
            print(f"  ⚠️ {moneda} {r['valor']}: no se pudo leer la web -> aviso SIN CONFIRMAR")
            alertables.append({"valor": r["valor"], "precio_eur": r["precio_eur"], "ratio": r["ratio"], "confirmado": False})
            continue
        web_leida = True
        ratio_web = r["valor"] / precio
        if ratio_web >= umbral_compra * TOLERANCIA_WEB:
            alertables.append({"valor": r["valor"], "precio_eur": precio, "ratio": ratio_web, "confirmado": True})
        else:
            print(f"  👻 {moneda} {r['valor']}: API {r['precio_eur']:.2f}€ vs web {precio:.2f}€ -> descartado")
            descartadas.append({"valor": r["valor"], "precio_api": r["precio_eur"], "precio_web": precio})

    # Salud de la lectura de la web (avisos silenciosos, una sola vez por racha)
    if web_leida:
        if estado_moneda.get("web_alertada"):
            if send_telegram(f"✅ <b>Recuperado:</b> vuelvo a leer la web pública de Eneba ({config['bandera']} {moneda}).", silencioso=True):
                estado_moneda["web_alertada"] = False
    elif web_fallo and not estado_moneda.get("web_alertada"):
        if send_telegram(
            f"⚠️ <b>No puedo leer la web pública de Eneba</b> ({config['bandera']} {moneda}).\n"
            "Seguiré avisando de las ofertas, marcadas como SIN CONFIRMAR.",
            silencioso=True
        ):
            estado_moneda["web_alertada"] = True

    return alertables, descartadas

def procesar_alertas(moneda, config, resultados, estado, tipos_cambio):
    con_stock = [r for r in resultados if r["stock"] == "ok" and r["ratio"]]
    hay_api_error = any(r["stock"] in ("api_error", "sha_error") for r in resultados)
    sin_stock_confirmado = all(r["stock"] == "sin_stock" for r in resultados)

    estado_moneda = estado["monedas"].get(moneda, {
        "ultimo_ratio_alertado": None,
        "sobre_umbral": False,
        "bajo_umbral_bajo": False,
        "sin_datos_alertado": False,
        "api_error_alertado": False,
    })

    if not con_stock:
        if hay_api_error:
            if not estado_moneda.get("api_error_alertado"):
                send_telegram(f"⚠️ <b>API no disponible: {config['bandera']} {moneda}</b>")
                estado_moneda["api_error_alertado"] = True
        elif sin_stock_confirmado:
            estado_moneda["api_error_alertado"] = False
            if not estado_moneda.get("sin_datos_alertado"):
                send_telegram(f"⚠️ <b>Sin stock: {config['bandera']} {moneda}</b>")
                estado_moneda["sin_datos_alertado"] = True
        estado["monedas"][moneda] = estado_moneda
        return

    estado_moneda["sin_datos_alertado"] = False
    estado_moneda["api_error_alertado"] = False

    mejor = max(con_stock, key=lambda x: x["ratio"])
    mejor_ratio = mejor["ratio"]
    tipo_cambio = tipos_cambio.get(moneda)

    # Mejora 1: margen manual (si existe y es válido, sobrescribe el cálculo dinámico)
    margen_manual, _ = obtener_margen_manual(moneda, estado)
    es_manual = margen_manual is not None

    if not tipo_cambio and not es_manual:
        return  # Sin cambio del banco en vivo y sin override manual, abortamos evaluación dinámica

    # 🧠 CÁLCULO DINÁMICO RESTRINGIDO DE UMBRALES (o manual si está definido)
    if es_manual:
        umbral_compra = margen_manual
    else:
        umbral_compra = tipo_cambio * MARGENES_OBJETIVO.get(moneda, 1.00)

    indicador_manual = " 🔧 manual" if es_manual else ""

    if tipo_cambio:
        umbral_atraco = tipo_cambio * MARGEN_ALTO_ATRACO
        margen = ((mejor_ratio / tipo_cambio) - 1) * 100
        signo = "+" if margen >= 0 else ""
        comparativa = f"\n💱 Cambio real: {tipo_cambio:.2f} {moneda}/€ ({signo}{margen:.1f}% vs mercado)"
    else:
        umbral_atraco = None
        comparativa = ""

    # Alerta de precio inflado (Atraco en el mercado gris) - solo si hay cambio real disponible
    if umbral_atraco is not None:
        if mejor_ratio < umbral_atraco and not estado_moneda.get("bajo_umbral_bajo"):
            send_telegram(
                f"📉 <b>Precio inflado {config['bandera']} {moneda}</b>\n"
                f"Tarjeta: <b>{mejor['valor']} {moneda}</b> por <b>{mejor['precio_eur']:.2f}€</b>\n"
                f"Ratio actual: {mejor_ratio:.2f} {moneda}/€{comparativa}"
            )
            estado_moneda["bajo_umbral_bajo"] = True
        elif mejor_ratio >= umbral_atraco:
            estado_moneda["bajo_umbral_bajo"] = False

    # Alerta de Arbitraje Real (Compra rentable blindada)
    if mejor_ratio >= umbral_compra:
        ultimo = estado_moneda.get("ultimo_ratio_alertado")
        debe_alertar = False
        if not estado_moneda.get("sobre_umbral"):
            debe_alertar = True
        elif ultimo is not None and mejor_ratio > ultimo * (1 + MARGEN_REALERTA_PCT / 100):
            debe_alertar = True

        if debe_alertar:
            # Candidatas: la mejor tarjeta y las que empaten con ella (soporte multi-copa)
            empates = [r for r in con_stock if round(r["ratio"], 2) == round(mejor_ratio, 2)]

            # Antes de avisar: comprobar el precio en la web pública y recalcular con él
            alertables, descartadas = confirmar_en_web(moneda, config, empates, umbral_compra, estado_moneda)

            # Fantasmas descartados: aviso silencioso, una sola vez por racha
            if descartadas and not estado_moneda.get("fantasma_avisado"):
                lin = [f"👻 <b>{config['bandera']} {moneda} · precio fantasma descartado</b>", ""]
                for d in descartadas:
                    lin.append(f"{d['valor']} {moneda} → API {d['precio_api']:.2f}€ · web {d['precio_web']:.2f}€")
                if send_telegram("\n".join(lin), silencioso=True):
                    estado_moneda["fantasma_avisado"] = True

            if alertables:
                alertables.sort(key=lambda a: -a["ratio"])
                ratio_alerta = alertables[0]["ratio"]

                def fila(a):
                    return f"{a['valor']} {moneda} por {a['precio_eur']:.2f}€" + ("" if a["confirmado"] else " ⚠️")

                if len(alertables) == 1:
                    txt_tarjeta = f"Tarjeta: {fila(alertables[0])}"
                else:
                    txt_tarjeta = "Tarjetas en empate:\n" + "\n".join(f"  • {fila(a)}" for a in alertables)

                if all(a["confirmado"] for a in alertables):
                    txt_estado = "\n✅ Confirmado en la web de Eneba"
                else:
                    txt_estado = "\n⚠️ <b>SIN CONFIRMAR</b> (no he podido leer la web de Eneba). Compruébalo antes de comprar."

                if tipo_cambio:
                    margen_a = ((ratio_alerta / tipo_cambio) - 1) * 100
                    signo_a = "+" if margen_a >= 0 else ""
                    comparativa_alerta = f"\n💱 Cambio real: {tipo_cambio:.2f} {moneda}/€ ({signo_a}{margen_a:.1f}% vs mercado)"
                else:
                    comparativa_alerta = ""

                send_telegram(
                    f"🚨 <b>¡Arbitraje Cazado! {config['bandera']} {moneda}</b>\n"
                    f"Mejor ratio: <b>{ratio_alerta:.2f} {moneda}/€</b> (Objetivo: >={umbral_compra:.2f}{indicador_manual})\n"
                    f"{txt_tarjeta}"
                    f"{txt_estado}"
                    f"{comparativa_alerta}"
                )
                # Se guarda el ratio de la API (no el de la web) para que la comparación
                # del anti-spam sea siempre entre cifras de la misma fuente.
                estado_moneda["ultimo_ratio_alertado"] = mejor_ratio
                estado_moneda["sobre_umbral"] = True
                estado_moneda["fantasma_avisado"] = False
            # Si todo se ha descartado como fantasma: no se marca sobre_umbral,
            # así en la siguiente ejecución se vuelve a comprobar.
    else:
        estado_moneda["sobre_umbral"] = False
        estado_moneda["ultimo_ratio_alertado"] = None
        estado_moneda["fantasma_avisado"] = False

    estado["monedas"][moneda] = estado_moneda

def actualizar_precios_actuales(moneda, resultados, estado):
    """
    Guarda en estado["precios_actuales"][moneda] un diccionario {valor: precio_eur}
    con las tarjetas que tienen stock ahora mismo. Usado por el bot de Telegram
    para los comandos /try, /brl, etc. (comparador de combinaciones de tarjetas).
    """
    if "precios_actuales" not in estado:
        estado["precios_actuales"] = {}

    precios = {}
    for r in resultados:
        if r["stock"] == "ok" and r["precio_eur"]:
            precios[str(r["valor"])] = round(r["precio_eur"], 4)

    estado["precios_actuales"][moneda] = precios


# ─── HISTORIAL (SOLO LOS ÚLTIMOS HISTORIAL_DIAS DÍAS) ───────────────────────────
def guardar_historial(moneda, resultados, estado, ahora):
    con_stock = [r for r in resultados if r["stock"] == "ok" and r["ratio"]]
    if not con_stock:
        return
    mejor = max(con_stock, key=lambda x: x["ratio"])
    
    estado["historial"].append({
        "moneda": moneda,
        "timestamp": ahora.isoformat(),
        "mejor_ratio": round(mejor["ratio"], 2),
        "mejor_valor": mejor["valor"],
        "mejor_precio_eur": round(mejor["precio_eur"], 4),
    })
    
    # Solo se conservan los últimos HISTORIAL_DIAS días (lo anterior se descarta)
    recortar_historial(estado, ahora)

def debe_enviar_resumen(tipo, estado, ahora):
    ultimo = estado.get("resumenes", {}).get(f"ultimo_{tipo}")
    if tipo == "diario":
        return ultimo != ahora.strftime("%Y-%m-%d")
    elif tipo == "semanal":
        return ultimo != f"{ahora.isocalendar()[0]}-W{ahora.isocalendar()[1]}"
    return False

def marcar_resumen_enviado(tipo, estado, ahora):
    if "resumenes" not in estado:
        estado["resumenes"] = {}
    if tipo == "diario":
        estado["resumenes"]["ultimo_diario"] = ahora.strftime("%Y-%m-%d")
    elif tipo == "semanal":
        estado["resumenes"]["ultimo_semanal"] = f"{ahora.isocalendar()[0]}-W{ahora.isocalendar()[1]}"

def formatear_bloque_moneda(moneda, config, resultados, tipo_cambio, estado):
    con_stock = [r for r in resultados if r["stock"] == "ok" and r["ratio"]]
    lineas = [f"{config['bandera']} <b>{moneda}</b>"]

    if not con_stock:
        for r in resultados:
            if r["stock"] == "api_error":
                lineas.append(f"  {r['valor']} {moneda} → ⚠️ API no disponible")
            else:
                lineas.append(f"  {r['valor']} {moneda} → ⚫ Sin stock")
        lineas.append("")
        return lineas

    mejor_ratio = max(r["ratio"] for r in con_stock)

    for r in resultados:
        if r["stock"] == "api_error":
            lineas.append(f"  {r['valor']} {moneda} → ⚠️ API no disponible")
        elif r["stock"] != "ok":
            lineas.append(f"  {r['valor']} {moneda} → ⚫ Sin stock")
        elif round(r["ratio"], 2) == round(mejor_ratio, 2):  # Soporte multi-copa si empatan ratios
            lineas.append(f"  🏆 <b>{r['valor']} {moneda} → {r['precio_eur']:.2f}€ → {r['ratio']:.2f} {moneda}/€</b>{' ⚠️' if r.get('web') is False else ''}")
        else:
            lineas.append(f"  {r['valor']} {moneda} → {r['precio_eur']:.2f}€ → {r['ratio']:.2f} {moneda}/€{' ⚠️' if r.get('web') is False else ''}")

    # Mejora 1: margen manual (si existe y es válido, sobrescribe el objetivo mostrado)
    margen_manual, _ = obtener_margen_manual(moneda, estado)
    es_manual = margen_manual is not None
    indicador_manual = " 🔧 manual" if es_manual else ""

    if es_manual:
        lineas.append(f"  (Objetivo compra hoy: >{margen_manual:.2f}{indicador_manual})")
    elif tipo_cambio:
        objetivo_hoy = tipo_cambio * MARGENES_OBJETIVO.get(moneda, 1.00)
        lineas.append(f"  (Objetivo compra hoy: >{objetivo_hoy:.2f})")

    if tipo_cambio:
        mejor = max(con_stock, key=lambda x: x["ratio"])
        margen = ((mejor['ratio'] / tipo_cambio) - 1) * 100
        signo = "+" if margen >= 0 else ""
        lineas.append(f"  💱 Cambio real: {tipo_cambio:.2f} {moneda}/€ ({signo}{margen:.1f}%)")

    lineas.append("")
    return lineas

# Tiempo máximo que el resumen diario dedica a leer precios en la web (el resto usa la API, con ⚠️)
LIMITE_WEB_RESUMEN_SEG = 480

def precios_web_para_resumen(todos_resultados):
    """
    Devuelve (copia de los resultados con el precio que enseña la web de Eneba, leidos, fallidos).
    La API da precios ~4,5 % por debajo de la web, así que para el resumen se lee la página de
    cada tarjeta con stock. Si no se puede leer, se deja el precio de la API marcado con
    web=False (⚠️). Si fallan 3 seguidas o se pasa del tiempo, se deja de leer la web.
    """
    inicio = time.time()
    fallos_seguidos = 0
    leidos = fallidos = 0
    web_activa = True
    salida = {}
    for moneda, config in MONEDAS.items():
        slugs = {i["valor"]: i["slug"] for i in config["slugs"]}
        nuevos = []
        for r in todos_resultados.get(moneda, []):
            r2 = dict(r)
            if r.get("stock") == "ok" and r.get("ratio"):
                if web_activa and (time.time() - inicio > LIMITE_WEB_RESUMEN_SEG or fallos_seguidos >= 3):
                    web_activa = False
                    print("⚠️ Resumen: dejo de leer la web (3 fallos seguidos o tiempo agotado).")
                if web_activa:
                    time.sleep(random.uniform(2, 4))
                    p = precio_web(slugs[r["valor"]])
                    if p:
                        r2["precio_eur"] = p
                        r2["ratio"] = r["valor"] / p
                        r2["web"] = True
                        fallos_seguidos = 0
                        leidos += 1
                    else:
                        r2["web"] = False
                        fallos_seguidos += 1
                        fallidos += 1
                else:
                    r2["web"] = False
                    fallidos += 1
            nuevos.append(r2)
        salida[moneda] = nuevos
    return salida, leidos, fallidos

# ─── RESUMEN DIARIO: PRECIOS LEÍDOS DE LA WEB ─────────────────────────────────
def enviar_resumen_diario(estado, ahora, tipos_cambio, todos_resultados, marcar=False):
    lineas = [f"📊 <b>Resumen diario Eneba — {ahora.strftime('%d/%m/%Y')}</b>\n"]
    resultados_web, leidos, fallidos = precios_web_para_resumen(todos_resultados)
    print(f"Resumen: {leidos} precios leídos de la web, {fallidos} con precio de la API.")
    for moneda, config in MONEDAS.items():
        resultados = resultados_web.get(moneda, [])
        tipo_cambio = tipos_cambio.get(moneda)
        lineas += formatear_bloque_moneda(moneda, config, resultados, tipo_cambio, estado)
    if fallidos:
        lineas.append("⚠️ = no he podido leer la web: es el precio de la API, que suele estar ~4,5 % por debajo del real.")
    send_telegram("\n".join(lineas))
    # Mejora 2: solo marcar ultimo_diario si es un envío automático (no manual)
    if marcar:
        marcar_resumen_enviado("diario", estado, ahora)

def enviar_resumen_semanal(estado, ahora):
    lineas = [f"📈 <b>Resumen semanal Eneba — semana {ahora.isocalendar()[1]}</b>\n"]
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    for moneda in MONEDAS:
        config = MONEDAS[moneda]
        una_semana = (ahora - timedelta(days=7)).isoformat()
        semana = [h for h in estado["historial"] if h["moneda"] == moneda and h["timestamp"] >= una_semana]
        if not semana:
            lineas.append(f"{config['bandera']} <b>{moneda}</b>: sin datos esta semana\n")
            continue
        mejor = max(semana, key=lambda x: x["mejor_ratio"])
        peor = min(semana, key=lambda x: x["mejor_ratio"])
        mejor_dt = datetime.fromisoformat(mejor["timestamp"])
        peor_dt = datetime.fromisoformat(peor["timestamp"])
        lineas.append(f"{config['bandera']} <b>{moneda}</b>")
        lineas.append(f"  🏆 Mejor: {mejor['mejor_ratio']:.2f} {moneda}/€")
        lineas.append(f"     {dias[mejor_dt.weekday()]} {mejor_dt.strftime('%d/%m')} a las {mejor_dt.strftime('%H:%M')} ({mejor['mejor_valor']} {moneda} por {mejor['mejor_precio_eur']:.2f}€)")
        lineas.append(f"  📉 Peor: {peor['mejor_ratio']:.2f} {moneda}/€")
        lineas.append(f"     {dias[peor_dt.weekday()]} {peor_dt.strftime('%d/%m')} a las {peor_dt.strftime('%H:%M')}\n")
    send_telegram("\n".join(lineas))
    marcar_resumen_enviado("semanal", estado, ahora)

PALABRAS_RESUMEN = ["resu", "resumen", "lista", "enviar", "envio", "precios", "precio", "prices", "summary"]

# ─── MONEDAS FIAT DEL BOT PÚBLICO ────────────────────────────────────────────
MONEDAS_FIAT_PUBLICO = ["EUR", "GBP", "PLN", "SEK", "NOK", "CHF", "USD", "CAD", "AUD", "MXN", "ARS", "BRL"]

# ─── ESTADO PÚBLICO TRY (para el bot público tryeneba_bot) ────────────────────
def actualizar_estado_try_publico(todos_resultados, tipos_cambio_eur, ahora):
    """
    Escribe estado_try_publico.json en el repo con los precios actuales de TRY,
    el tipo de cambio TRY/EUR y los tipos de cambio EUR→fiat de las monedas
    soportadas por el bot público. Lo lee el Worker del bot público tryeneba_bot.
    """
    try:
        resultados_try = todos_resultados.get("TRY", [])
        precios = {}
        for r in resultados_try:
            if r["stock"] == "ok" and r["precio_eur"]:
                precios[str(r["valor"])] = round(r["precio_eur"], 4)

        tipo_cambio = round(tipos_cambio_eur.get("TRY", 0), 2)

        # Obtener tipos de cambio TRY→fiat directos para las monedas del bot público
        # Usamos TRY como base para evitar errores de doble conversión
        try:
            r_fiat = safe_get("https://open.er-api.com/v6/latest/TRY", timeout=5)
            if r_fiat and r_fiat.status_code == 200:
                rates = r_fiat.json().get("rates", {})
                tipos_fiat = {m: round(rates[m], 6) for m in MONEDAS_FIAT_PUBLICO if m in rates}
            else:
                tipos_fiat = {}
        except Exception:
            tipos_fiat = {}

        datos = {
            "ultima_actualizacion": ahora.isoformat(),
            "tipo_cambio": tipo_cambio,
            "precios": precios,
            "tipos_fiat": tipos_fiat
        }

        nombre_archivo = "estado_try_publico.json"
        url = f"https://api.github.com/repos/{GITHUB_REPO}/contents/{nombre_archivo}"

        r = safe_get(url, headers=GITHUB_HEADERS, timeout=10)
        sha_archivo = r.json().get("sha") if r and r.status_code == 200 else None

        contenido = json.dumps(datos, indent=2).encode("utf-8")
        body = {
            "message": "Actualizar estado_try_publico.json",
            "content": base64.b64encode(contenido).decode("utf-8")
        }
        if sha_archivo:
            body["sha"] = sha_archivo

        res = safe_put(url, headers=GITHUB_HEADERS, json=body, timeout=10)
        if res and res.status_code in (200, 201):
            print("estado_try_publico.json actualizado ✅")
        else:
            print(f"❌ Error actualizando estado_try_publico.json: {res.status_code if res else 'sin respuesta'}")
    except Exception as e:
        print(f"Error en actualizar_estado_try_publico: {e}")

# ─── MODIFICADO: CONTROLADOR PRINCIPAL CON PASADA ÚNICA ───────────────────────
def main():
    ahora = datetime.now(timezone.utc)
    hora_utc = ahora.hour
    es_lunes = ahora.weekday() == 0

    estado, fallo_lectura = cargar_estado()
    if fallo_lectura:
        print("🛑 No se ha podido leer estado.json. Esta ejecución se cancela sin guardar nada.")
        send_telegram(
            "⚠️ <b>No he podido leer el estado de GitHub.</b>\n"
            "Cancelo esta ejecución sin guardar nada para no estropear el archivo. "
            "Se reintentará en la siguiente."
        )
        sys.exit(1)
    tipos_cambio = get_tipo_cambio_real(list(MONEDAS.keys()), estado)

    # Punto 4: Avisar si no hay tipos de cambio disponibles
    if not tipos_cambio:
        send_telegram("⚠️ <b>Tracker ciego:</b> No hay tipos de cambio disponibles (API caída y sin fallback). Las alertas de arbitraje no funcionarán hasta que se recupere.")
        print("⚠️ Sin tipos de cambio disponibles.")

    accion = os.environ.get("INPUT_ACCION", "").lower().strip()
    resumen_forzado = accion in PALABRAS_RESUMEN

    # 🚀 [PASADA ÚNICA]: Consultamos Eneba UNA SOLA VEZ al principio del script
    todos_resultados = {}
    print("🚀 Iniciando escaneo único de mercados en Eneba...")
    for moneda, config in MONEDAS.items():
        print(f"  Obteniendo {moneda}...")
        todos_resultados[moneda] = get_ratios_moneda(config, estado, ahora)
        # Punto 2: Si el SHA es inválido, abortar toda la ejecución tras el primer fallo
        if estado.get("sha_error_alertado"):
            print("🛑 SHA inválido detectado. Abortando escaneo para evitar spam.")
            guardar_estado(estado)
            return

    # Si se pulsa el botón manual, procesa el resumen con los datos frescos y corta ejecución
    if resumen_forzado:
        print(f"Resumen forzado por acción: {accion}")
        # Mejora 2: marcar=False para que el resumen automático del día siga enviándose
        enviar_resumen_diario(estado, ahora, tipos_cambio, todos_resultados, marcar=False)
        guardar_estado(estado)
        actualizar_estado_try_publico(todos_resultados, tipos_cambio, ahora)
        return

    # Turno del informe semanal (Solo lee el historial de GitHub, no consume red)
    if es_lunes and hora_utc >= 9 and debe_enviar_resumen("semanal", estado, ahora):
        print("Enviando resumen semanal...")
        enviar_resumen_semanal(estado, ahora)

    # Turno del informe diario: Usa los datos guardados en memoria, tardando 0 segundos adicionales
    if hora_utc >= 9 and debe_enviar_resumen("diario", estado, ahora):
        print("Enviando resumen diario...")
        enviar_resumen_diario(estado, ahora, tipos_cambio, todos_resultados, marcar=True)

    # Bucle de evaluación de alertas e historial usando los datos ya cacheados
    for moneda, config in MONEDAS.items():
        resultados = todos_resultados[moneda]
        procesar_alertas(moneda, config, resultados, estado, tipos_cambio)
        guardar_historial(moneda, resultados, estado, ahora)
        actualizar_precios_actuales(moneda, resultados, estado)

    guardar_estado(estado)
    actualizar_estado_try_publico(todos_resultados, tipos_cambio, ahora)

if __name__ == "__main__":
    main()
