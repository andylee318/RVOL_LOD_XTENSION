import os
import sys
import datetime
from zoneinfo import ZoneInfo
import pandas as pd
import yfinance as yf
import requests
import os
import sys
import time
import datetime

# Cleaned Known Stocks list extracted directly from Streamlit code
KNOWN_STOCKS = [
    'MMM', 'PM', 'HSY', 'KHC', 'CMCSA', 'YUM', 'DG', 'ULTA', 'ORLY', 'AZO', 'AIG', 'PGR', 'FIG', 'HUBS', 'TLN', 'H', 'SN', 'NTSK', 'ANT', 'XTN', 'JBHT', 'KBWB', 'ICHR', 'RBRK', 'LYTE', 'LEN', 'PEJ', 'SOLT', 'ETHA', 'XXRP', 'BMNR', 'TWST', 'TEM', 'SMR', 'USAR', 'QBTS', 'QUBT', 'RGTI', 'FN', 'ZETA', 'ONON', 'TQQQ', 'RSP', 'BBY', 'AMPX', 'CBRS',
    'CME', 'ICE', 'NCLD', 'PALL', 'PLTM', 'IHF', 'ESTC', 'PRU', 'RGEN', 'UBS', 'TRV', 'WEN', 'OKLO', 'IBB', 'Q', 'OUST', 'VPG', 'WOLF', 'NOK', 'HSBC', 'DLTR', 'SKHY', 'RDDT', 'RL', 'CROX', 'LEVI', 'FOTO', 'GNRC', 'KLIC', 'IWM', 'HBMX', 'PWR', 'EUV', 'GRID', 'MAGS', 'SPCX', 'IBM', 'ELV', 'OSCR', 'QNT', 'HYDR', 'ALGM', 'LGN', 'IESC', 'AEHR', 'ACLS', 'MKSI', 'SMTC', 'AMKR', 
    'LSCC', 'DIOD', 'POWI', 'AA', 'ABBV', 'ALAB', 'AMGN', 'APO', 'BOTZ', 'CRCL', 'CRWV', 'D', 'DRAM', 'DUK', 'EEM', 'EWJ', 'EWY', 'EXC', 'FIGR', 
    'GEV', 'GILD', 'GXC', 'JEF', 'KMI', 'KRMN', 'LIN', 'MNST', 'NASA', 'NEM', 'NTR', 'OR', 
    'OWL', 'Q', 'QQQ', 'RNG', 'RKT', 'SCCO', 'SHLD', 'SO', 'SOLS', 'SPMO', 'SPY', 'SPHB', 'UNP', 'VTV', 
    'VUG', 'WGMI', 'WMB', 'XEL', 'XMAG', 'XYZ', 'ZIM', 'VICR', 'SLX', 'CBOE', 'SIMO', 'FLEX', 'POWL', 'VLO', 'DOCN', 
    'IYZ', 'LNG', 'AAOI', 'AXTI', 'TSEM', 'USO', 'JNJ', 
    'HP', 'GLD', 'ALB', 'BUG', 'BX', 'DOW', 'VZ', 'REMX', 'GDX', 'SIL', 'VEEV', 'SNDK', 'TLT', 'APH', 'ARM', 'FANG', 
    'NBIS', 'NVT', 'OXY', 'FORM', 'IBIT', 'QTUM', 'IAI', 'KWEB', 'IHI', 'UFO', 'ITA', 'IYT', 'CVS', 'HUM', 'NEE', 
    'HPE', 'PLAB', 'INOD', 'TTMI', 'CCJ', 'BE', 'SLV', 'PICK', 'COPX', 'MAR', 'XAR', 'VSXY', 'GLW', 'ANF', 'AEO', 
    'AEP', 'GH', 'SANM', 'ROK', 'PSN', 'IAT', 'HROW', 'PL', 'AVAV', 'CIEN', 'COHR', 'NU', 'WULF', 'IREN', 'CIFR', 
    'RDW', 'PH', 'LITE', 'ACHR', 'CACI', 'CRS', 'URA', 'NVO', 'NLR', 'ITB', 'EOSE', 'APP', 'RKLB', 'ASTS', 
    'IONQ', 'RMBS', 'RTX', 'NOC', 'LMT', 'HON', 'ONDS', 'CLS', 'LEU', 'VRT', 'VST', 'NRG', 'CEG', 'SMCI', 'CRDO', 
    'SOFI', 'XLP', 'XLE', 'HIMS', 'HOOD', 'XLV', 'HACK', 'XOP', 'CIBR', 'ICLN', 'XLB', 'XLU', 'XLRE', 'IGV', 
    'XLF', 'IPAY', 'XLC', 'XLI', 'KRE', 'XLK', 'CLOU', 'KBE', 'XME', 'XTL', 'JETS', 'SMH', 'XLY', 'XHB', 
    'XBI', 'XRT', 'MJ', 'META', 'MSFT', 'AAPL', 'AMZN', 'GOOGL', 'NVDA', 'TSLA', 'ARKX', 'ARKQ', 'ARKF', 
    'ARKW', 'ARKK', 'ARKG', 'CCL', 'RCL', 'UAL', 'BA', 'DAL', 'NCLH', 'AAL', 'LUV', 'PINS', 'SNAP', 
    'IBKR', 'SCHW', 'JPM', 'MS', 'GS', 'BAC', 'WFC', 'SPGI', 'BLK', 'NDAQ', 'C', 'LI', 'BIDU', 'NIO', 'XPEV', 
    'BABA', 'PDD', 'JD', 'DQ', 'JKS', 'ENPH', 'FSLR', 'TAN', 'SEDG', 'CSIQ', 'SPWR', 'RUN', 'PBW', 'CLX', 'PG', 
    'EL', 'LULU', 'SBUX', 'NKE', 'MELI', 'EBAY', 'FDX', 'UPS', 'SE', 'JMIA', 'ETSY', 'SHOP', 
    'Z', 'OPEN', 'CHWY', 'CVNA', 'BARK', 'GM', 'BLNK', 'QS', 'F', 'RIVN', 'FCEL', 'CHPT', 'LCID', 
    'UPST', 'PYPL', 'AFRM', 'V', 'MA', 'AXP', 'BITO', 'COIN', 'RIOT', 'MARA', 'MSTR',
    'DKNG', 'PENN', 'BETZ', 'REGN', 'VRTX', 'MRK', 'UNH', 'TMO', 'ISRG', 'ABT', 'IDXX', 'TDOC', 'CRSP', 
    'BRK-B', 'ETN', 'CAT', 'U', 'RBLX', 'SKLZ', 'FSLY', 'TRIP', 'EXPE', 'BKNG', 'ABNB', 'DIS', 'WMT', 
    'COST', 'TGT', 'LOW', 'HD', 'DT', 'SNPS', 'CDNS', 'MDB', 'ORCL', 'NOW', 'ADP', 'SNOW', 'DDOG', 
    'FROG', 'ADSK', 'INTU', 'TEAM', 'WDAY', 'CRM', 'PAYC', 'ANET', 'ADBE', 'ACN', 'EPAM', 'ZM', 'TTD', 'TWLO', 
    'DASH', 'APPS', 'DOCU', 'AI', 'AKAM', 'QLYS', 'PANW', 'FTNT', 'CRWD', 'TENB', 'OKTA', 'ZS', 
    'NET', 'S', 'UMC', 'ASML', 'KEYS', 'CRUS', 'AMD', 'AVGO', 'MU', 'KLAC', 'TXN', 'QRVO', 'TSM', 'SWKS', 'AMBA', 
    'STM', 'MCHP', 'ON', 'QCOM', 'SOXX', 'MRVL', 'ADI', 'LRCX', 'AMAT', 'WDC', 'NXPI', 'TER', 'MPWR', 'INTC', 
    'GFS', 'STX', 'A', 'ZBRA', 'ENTG', 'ONTO', 'TRMB', 'BNTX', 'PFE', 'MRNA', 'NVAX', 'FCX', 'CF', 'DRI', 
    'PEP', 'XOM', 'LLY', 'CL', 'MCD', 'KO', 'GE', 'CVX', 'FISV', 'DE', 'WM', 'HLT', 'FUTU', 'UBER', 
    'TIGR', 'EQIX', 'DPZ', 'CSCO', 'COKE', 'SONY', 'FDS', 'MCO', 'GRAB', 'PTON', 'AMT', 'LIT', 'CMG', 'IPO', 
    'INMD', 'NNDM', 'MP', 'FUBO', 'SPOT', 'ALGN', 'PZZA', 'LOVE', 'LMND', 'POOL', 'PLTR', 
    'CELH', 'NFLX', 'DHI', 'DELL'
]

KNOWN_STOCKS = list(dict.fromkeys(KNOWN_STOCKS))

MARKET_TZ = ZoneInfo("America/New_York")

def get_rvol_threshold() -> float:
    """Pick the RVol threshold based on the time of day (ET).
    Before 10:15 ET -> early run (lower threshold).
    10:15 ET onward -> later run (higher threshold)."""
    # Optional override for manual testing: RVOL_MIN=60 python screener.py
    override = os.environ.get("RVOL_MIN")
    if override:
        return float(override)

    now_et = datetime.datetime.now(MARKET_TZ)
    minutes = now_et.hour * 60 + now_et.minute
    cutoff = 10 * 60 + 15  # 10:15 ET, halfway between your two runs

    return 25.0 if minutes < cutoff else 40.0   # adjust 40.0 to taste

def is_market_open_now() -> bool:
    """True on NYSE trading hours (weekday 9:30am-4:00pm ET).
    Does NOT account for market holidays."""
    now_et = datetime.datetime.now(MARKET_TZ)
    if now_et.weekday() >= 5:  # Sat=5, Sun=6
        return False
    open_t = now_et.replace(hour=9, minute=30, second=0, microsecond=0)
    close_t = now_et.replace(hour=16, minute=0, second=0, microsecond=0)
    return open_t <= now_et <= close_t
    
def run_screener(rvol_min: float = 25.0):
    print(f"Downloading historical data for {len(KNOWN_STOCKS)} stocks...")
    # Increase period to 1 year so SMA200 and 20-day ADR can be calculated
    raw_data = yf.download(KNOWN_STOCKS, period="1y", interval="1d", auto_adjust=True, progress=False)

    matching_stocks = []

    for ticker in KNOWN_STOCKS:
        try:
            if isinstance(raw_data.columns, pd.MultiIndex):
                if ticker not in raw_data.columns.levels[1]:
                    continue
                df = pd.DataFrame({
                    'Open': raw_data['Open'][ticker],
                    'High': raw_data['High'][ticker],
                    'Low': raw_data['Low'][ticker],
                    'Close': raw_data['Close'][ticker],
                    'Volume': raw_data['Volume'][ticker]
                }).dropna()
            else:
                df = raw_data[['Open', 'High', 'Low', 'Close', 'Volume']].dropna()

            # Need enough data to compute indicators (200 for SMA200, 20 for ADR)
            if len(df) < 200:
                continue

            close_ser = df['Close']
            high_ser = df['High']
            low_ser = df['Low']
            vol_ser = df['Volume']

            latest_close = float(close_ser.iloc[-1])
            latest_low = float(low_ser.iloc[-1])
            latest_vol = float(vol_ser.iloc[-1])
            previous_close = float(close_ser.iloc[-2])
            pct_change = ((latest_close - previous_close) / previous_close) * 100

            # Condition 1: Price $20..$3000 (same as KY Indicator: close >= 20 and close < 3000)
            if latest_close < 20 or latest_close >= 3000:
                continue

            sma50_close = close_ser.rolling(window=50).mean().iloc[-1]
            sma50_vol = vol_ser.rolling(window=50).mean().iloc[-1]

            if pd.isna(sma50_close) or pd.isna(sma50_vol) or sma50_vol == 0:
                continue

            # Condition 1b: 50-day avg dollar volume >= $20M
            # (same as KY Indicator: dollarVolM = ta.sma(volume, 50) * close / 1e6 >= 20)
            dollar_vol_m = sma50_vol * latest_close / 1_000_000
            if dollar_vol_m < 20:
                continue

            # ATR(14)
            tr = pd.concat([
                high_ser - low_ser,
                (high_ser - close_ser.shift(1)).abs(),
                (low_ser - close_ser.shift(1)).abs()
            ], axis=1).max(axis=1)

            atr14 = tr.rolling(window=14).mean().iloc[-1]

            if pd.isna(atr14) or atr14 == 0:
                continue

            # Condition 2: LoD <= 70
            lod_dist = 100 * (latest_close - latest_low) / atr14
            if lod_dist > 70:
                continue

            # Condition 3: ATR extension <= 4
            atr_extension = (latest_close - sma50_close) / atr14
            if atr_extension < 0 or atr_extension > 4.0:
                continue

            # Condition 4: Rel Vol >= 25%
            rel_vol = (latest_vol / sma50_vol) * 100
            if rel_vol < rvol_min:
                continue

            # New Condition 5: Price above SMA200
            sma200 = close_ser.rolling(window=200).mean().iloc[-1]
            if pd.isna(sma200):
                continue
            if latest_close <= sma200:
                continue

            # New Condition 6: ADR(20) percent >= 2.45
            # adrPercent = 100 * (ta.sma(high / low, 20) - 1)
            high_low_ratio_sma20 = (high_ser / low_ser).rolling(window=20).mean().iloc[-1]
            if pd.isna(high_low_ratio_sma20):
                continue
            adrPercent = 100 * (high_low_ratio_sma20 - 1)
            cond1 = adrPercent >= 2.45
            if not cond1:
                continue

            matching_stocks.append({
                'ticker': ticker,
                'price': round(latest_close, 2),
                'pct_change': round(pct_change, 2),
                'lod_dist': round(lod_dist, 1),
                'atr_extension': round(atr_extension, 2),
                'rel_vol': round(rel_vol, 1),
                'adr_percent': round(adrPercent, 2)
            })

        except Exception:
            continue

    return matching_stocks


def send_telegram_notification(matches):
    bot_token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")

    if not bot_token or not chat_id:
        print("Error: Missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID in environment variables.")
        sys.exit(1)

    today_str = datetime.datetime.now().strftime("%Y-%m-%d")

    if not matches:
        messages = [f"📊 *Stock Screener Alert {today_str}*\n\nNo tickers fulfilled all criteria today."]
    else:
        header = (
            f"📊 *{today_str}*\n"
            #f"*{len(matches)}* stocks:\n"
            f"• RVol ≥ 25% or 35%\n• ATR Extension < 4x\n• LoD < 70%\n"
            f"----------------------------------------\n\n"
        )

        # Display order (this exact order is reused for the ticker summary at the top)
        ordered_matches = sorted(matches, key=lambda x: x['ticker'])

        stock_lines = []
        for stock in ordered_matches:
            line = (
                f"• *{stock['ticker']}* ({stock['pct_change']:+.2f}%)\n"
                f"   └ RVol: `{stock['rel_vol']}%` | ATR Ext: `{stock['atr_extension']}x` | LoD: `{stock['lod_dist']}%`\n\n"
            )
            stock_lines.append(line)

        # Ticker summary placed at the very top, in display sequence
        ticker_list = ", ".join(stock['ticker'] for stock in ordered_matches)
        summary_block = (
            f"*🧾ALL TICKERS ({len(ordered_matches)}):*\n"
            f"`{ticker_list}`\n\n"
            f"----------------------------------------\n\n"
        )

        # Chunk messages to stay safely under Telegram's 4096 character limit
        messages = []

        top_block = header + summary_block
        if len(top_block) <= 3800:
            # Header + full ticker list fit together as the first message
            current_msg = top_block
        else:
            # Ticker list too long to sit with the header — send the header,
            # then the ticker list split across as many messages as needed,
            # before any of the per-stock detail lines.
            messages.append(header)

            tickers = [stock['ticker'] for stock in ordered_matches]
            chunks = []
            current_chunk = []
            current_len = 0
            for t in tickers:
                add_len = len(t) + 2  # ", "
                if current_chunk and current_len + add_len > 3500:
                    chunks.append(current_chunk)
                    current_chunk = [t]
                    current_len = len(t)
                else:
                    current_chunk.append(t)
                    current_len += add_len
            if current_chunk:
                chunks.append(current_chunk)

            for i, chunk in enumerate(chunks):
                part_header = (
                    f"*Tickers ({len(ordered_matches)}) part {i + 1}/{len(chunks)}:*\n"
                )
                messages.append(part_header + "`" + ", ".join(chunk) + "`")

            current_msg = ""

        for line in stock_lines:
            if len(current_msg) + len(line) > 3800:
                if current_msg:
                    messages.append(current_msg)
                current_msg = line
            else:
                current_msg += line

        if current_msg:
            messages.append(current_msg)

    telegram_url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    for idx, msg_text in enumerate(messages):
        payload = {
            "chat_id": chat_id,
            "text": msg_text,
            "parse_mode": "Markdown"
        }
        response = requests.post(telegram_url, json=payload, timeout=20)

        if response.status_code != 200:
            print(f"Failed to send Telegram message part {idx + 1}/{len(messages)}. Response {response.status_code}: {response.text}")
            sys.exit(1)

    print(f"Successfully sent {len(messages)} message(s) to Telegram for {len(matches)} matching stock(s).")


# ---------------- Finviz heatmap (same approach as screenshot_and_send.py) ----------------
FINVIZ_MAP_URL = "https://finviz.com/map"
HEATMAP_VIEWPORT = {"width": 1600, "height": 1200}
HEATMAP_SETTLE_SECONDS = 12
HEATMAP_LOAD_TIMEOUT_MS = 30000

STEALTH_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)
STEALTH_INIT_SCRIPT = "Object.defineProperty(navigator, 'webdriver', { get: () => undefined });"


def send_finviz_heatmap():
    """Screenshot the Finviz S&P 500 map and send it as a Telegram photo.
    Never fails the job: the RVol list has already been sent by this point."""
    bot_token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")
    if not bot_token or not chat_id:
        print("Skipping heatmap: missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID.")
        return

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Skipping heatmap: playwright is not installed.")
        return

    img_bytes = None
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(
                viewport=HEATMAP_VIEWPORT,
                user_agent=STEALTH_USER_AGENT,
                locale="en-US",
            )
            page.add_init_script(STEALTH_INIT_SCRIPT)
            page.goto(FINVIZ_MAP_URL, wait_until="domcontentloaded",
                      timeout=HEATMAP_LOAD_TIMEOUT_MS)
            time.sleep(HEATMAP_SETTLE_SECONDS)  # map keeps rendering after DOM load
            img_bytes = page.screenshot()
            browser.close()
    except Exception as e:
        print(f"Finviz heatmap capture failed: {e} -- skipping.")
        return

    if not img_bytes:
        print("Finviz heatmap screenshot was empty -- skipping.")
        return

    now_et = datetime.datetime.now(MARKET_TZ).strftime("%Y-%m-%d %H:%M ET")
    try:
        resp = requests.post(
            f"https://api.telegram.org/bot{bot_token}/sendPhoto",
            data={"chat_id": chat_id, "caption": f"🗺️ S&P 500 Map {now_et}"},
            files={"photo": ("finviz_map.png", img_bytes, "image/png")},
            timeout=60,
        )
        if resp.status_code != 200:
            print(f"Telegram heatmap send FAILED: {resp.status_code} {resp.text}")
        else:
            print("Sent Finviz heatmap to Telegram.")
    except Exception as e:
        print(f"Telegram heatmap send raised an exception: {e}")


if __name__ == "__main__":
    if not is_market_open_now():
        print("Market closed right now (ET) — skipping.")
        sys.exit(0)

    rvol_min = get_rvol_threshold()
    #print(f"Using RVol threshold: {rvol_min}%")

    results = run_screener(rvol_min)
    send_telegram_notification(results)
    send_finviz_heatmap()
