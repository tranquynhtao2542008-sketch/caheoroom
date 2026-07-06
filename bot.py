# ============================================
# 🐊 CÁ XẤU ROOM v6 - ULTIMATE CASINO KING
# 👑 TOKEN MỚI CẬP NHẬT
# ============================================
import random, json, os, logging, threading, time, math
from datetime import datetime, timedelta
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ⚙️ TOKEN MỚI (ĐÃ CẬP NHẬT)
ADMIN_TOKEN = "8761162856:AAELfJKm4ckNW4C32MpOe2OUNx4P9_UiHDc"
ROOM_TOKEN = "8822159116:AAEkhNoHGu9972PGXOhzHG3PVlb1P6SeBk8"
PROFILE_TOKEN = "8960791252:AAH0j9CC92eSkSgbJYuJDtoWzuzrjshX7AE"

# 🔑 ADMIN ID MỚI
ADMIN_IDS = ["8994885450"]

# 📁 Files
DATA_FILE = "caxau_v6_data.json"
ROOMS_FILE = "caxau_v6_rooms.json"
PENDING_FILE = "pending.json"
SHOP_FILE = "shop.json"
MISSIONS_FILE = "missions.json"
ACHIEVEMENTS_FILE = "achievements.json"
EVENTS_FILE = "events.json"
NEWS_FILE = "news.json"
BANK_FILE = "bank.json"
LOTTERY_FILE = "lottery.json"
JACKPOT_FILE = "jackpot.json"
TOURNAMENT_FILE = "tournament.json"
CLAN_FILE = "clan.json"
TRADE_FILE = "trade.json"
AUCTION_FILE = "auction.json"
RANKING_FILE = "ranking.json"
VIP_FILE = "vip_system.json"
CASINO_FILE = "casino_stats.json"
CRAFT_FILE = "craft.json"
PET_FILE = "pet.json"
MARRIAGE_FILE = "marriage.json"
MAFIA_FILE = "mafia.json"
STOCK_FILE = "stock.json"
MINING_FILE = "mining.json"
FARM_FILE = "farm.json"
SEASON_FILE = "season_pass.json"

# ========== DATABASE ==========
def load_json(f): return json.load(open(f,'r',encoding='utf-8')) if os.path.exists(f) else {}
def save_json(data, f): json.dump(data, open(f,'w',encoding='utf-8'), ensure_ascii=False, indent=2)

class DB:
    def __init__(self):
        self.players = load_json(DATA_FILE)
        self.rooms = load_json(ROOMS_FILE) or self.default_rooms()
        self.pending = load_json(PENDING_FILE)
        self.shop = load_json(SHOP_FILE) or self.default_shop()
        self.missions = load_json(MISSIONS_FILE) or self.default_missions()
        self.achievements = load_json(ACHIEVEMENTS_FILE) or {}
        self.events = load_json(EVENTS_FILE) or {}
        self.news = load_json(NEWS_FILE) or []
        self.bank = load_json(BANK_FILE) or {}
        self.lottery = load_json(LOTTERY_FILE) or self.default_lottery()
        self.jackpot = load_json(JACKPOT_FILE) or {"total":0,"history":[]}
        self.tournament = load_json(TOURNAMENT_FILE) or {}
        self.clans = load_json(CLAN_FILE) or {}
        self.trades = load_json(TRADE_FILE) or {}
        self.auctions = load_json(AUCTION_FILE) or {}
        self.ranking = load_json(RANKING_FILE) or {"daily":{},"weekly":{},"monthly":{},"alltime":{}}
        self.vip_system = load_json(VIP_FILE) or self.default_vip()
        self.casino_stats = load_json(CASINO_FILE) or {}
        self.craft = load_json(CRAFT_FILE) or self.default_craft()
        self.pets = load_json(PET_FILE) or {}
        self.marriages = load_json(MARRIAGE_FILE) or {}
        self.mafia = load_json(MAFIA_FILE) or {}
        self.stocks = load_json(STOCK_FILE) or self.default_stocks()
        self.mining = load_json(MINING_FILE) or {}
        self.farms = load_json(FARM_FILE) or {}
        self.season_pass = load_json(SEASON_FILE) or self.default_season()

    def default_rooms(self):
        return {
            "main":{"id":"main","name":"🏠 Sảnh Chính","type":"public","members":[],"settings":{"bet":10000,"duration":30}},
            "vip":{"id":"vip","name":"👑 Sảnh VIP","type":"vip","members":[],"settings":{"bet":100000,"duration":30}},
            "highroller":{"id":"highroller","name":"💎 High Roller","type":"highroller","members":[],"settings":{"bet":1000000,"duration":30}},
        }

    def default_shop(self):
        return [
            {"id":"vip1","name":"🌟 VIP Bạc","price":50000,"type":"vip","level":1,"category":"vip"},
            {"id":"vip2","name":"💎 VIP Vàng","price":200000,"type":"vip","level":2,"category":"vip"},
            {"id":"vip3","name":"👑 VIP Kim Cương","price":500000,"type":"vip","level":3,"category":"vip"},
            {"id":"vip4","name":"💫 VIP Bạch Kim","price":1000000,"type":"vip","level":4,"category":"vip"},
            {"id":"vip5","name":"🌟 VIP Legend","price":5000000,"type":"vip","level":5,"category":"vip"},
            {"id":"double_xp","name":"⚡ Nhân đôi XP","price":15000,"type":"item","effect":"double_xp","category":"item"},
            {"id":"shield","name":"🛡️ Khiên bảo vệ","price":30000,"type":"item","effect":"shield","category":"item"},
            {"id":"lucky_charm","name":"🍀 Bùa may mắn","price":20000,"type":"item","effect":"lucky","category":"item"},
            {"id":"bet_boost","name":"🚀 Boost cược x2","price":25000,"type":"item","effect":"bet_boost","category":"item"},
            {"id":"lottery_ticket","name":"🎫 Vé số","price":10000,"type":"lottery","category":"lottery"},
            {"id":"pet_dog","name":"🐕 Chó Bảo Vệ","price":50000,"type":"pet","pet_type":"dog","category":"pet"},
            {"id":"pet_cat","name":"🐱 Mèo May Mắn","price":50000,"type":"pet","pet_type":"cat","category":"pet"},
            {"id":"pet_dragon","name":"🐉 Rồng Lửa","price":500000,"type":"pet","pet_type":"dragon","category":"pet"},
            {"id":"mat_gold","name":"🪙 Vàng nguyên liệu","price":5000,"type":"material","category":"craft"},
            {"id":"mat_diamond","name":"💠 Kim cương thô","price":20000,"type":"material","category":"craft"},
        ]

    def default_missions(self):
        return {
            "daily":[
                {"id":"d_login","name":"Đăng nhập","reward":1000,"xp":10,"target":1,"category":"basic"},
                {"id":"d_bet_50k","name":"Cược 50K","reward":5000,"xp":50,"target":50000,"category":"betting"},
                {"id":"d_win_5","name":"Thắng 5 ván","reward":10000,"xp":100,"target":5,"category":"winning"},
                {"id":"d_slot","name":"Chơi Slot 3 lần","reward":2000,"xp":20,"target":3,"category":"game"},
            ],
            "weekly":[
                {"id":"w_bet_500k","name":"Cược 500K","reward":50000,"xp":500,"target":500000},
                {"id":"w_win_20","name":"Thắng 20 ván","reward":30000,"xp":300,"target":20},
                {"id":"w_refer","name":"Mời 3 bạn","reward":20000,"xp":200,"target":3},
            ],
        }

    def default_vip(self):
        return {
            0: {"name":"Member","bonus":0,"daily_reward":0,"room_access":["main"]},
            1: {"name":"VIP Bạc","bonus":5,"daily_reward":1000,"room_access":["main","vip"]},
            2: {"name":"VIP Vàng","bonus":10,"daily_reward":5000,"room_access":["main","vip"]},
            3: {"name":"VIP Kim Cương","bonus":20,"daily_reward":10000,"room_access":["main","vip","highroller"]},
            4: {"name":"VIP Bạch Kim","bonus":30,"daily_reward":50000,"room_access":["main","vip","highroller"]},
            5: {"name":"VIP Legend","bonus":50,"daily_reward":100000,"room_access":["main","vip","highroller"]},
        }

    def default_lottery(self):
        return {"ticket_price":10000,"draw_time":"20:00","prizes":{"1":1000000,"2":500000,"3":200000,"4":50000,"5":10000},"current_pool":0,"tickets":{},"history":[]}

    def default_craft(self):
        return {
            "recipes":[
                {"id":"craft_lucky","name":"🍀 Bùa May Mắn Cao Cấp","materials":{"mat_gold":10,"mat_diamond":5},"result":"lucky_charm_premium"},
                {"id":"craft_shield","name":"🛡️ Khiên Cao Cấp","materials":{"mat_gold":15,"mat_diamond":3},"result":"shield_premium"},
                {"id":"craft_ring","name":"💍 Nhẫn Cưới","materials":{"mat_diamond":20,"mat_gold":10},"result":"wedding_ring"},
            ]
        }

    def default_stocks(self):
        return {
            "CASINO": {"price":1000,"history":[],"volatility":0.1},
            "GAME": {"price":500,"history":[],"volatility":0.15},
            "VIP": {"price":5000,"history":[],"volatility":0.05},
            "LOTTERY": {"price":100,"history":[],"volatility":0.2},
        }

    def default_season(self):
        return {
            "current":1,
            "start_date":datetime.now().isoformat(),
            "end_date":(datetime.now()+timedelta(days=30)).isoformat(),
            "levels":[
                {"level":1,"xp_required":0,"reward_free":1000,"reward_premium":5000},
                {"level":5,"xp_required":500,"reward_free":5000,"reward_premium":20000},
                {"level":10,"xp_required":1000,"reward_free":10000,"reward_premium":50000},
                {"level":20,"xp_required":2000,"reward_free":20000,"reward_premium":100000},
                {"level":30,"xp_required":3000,"reward_free":50000,"reward_premium":200000},
                {"level":50,"xp_required":5000,"reward_free":100000,"reward_premium":500000},
                {"level":100,"xp_required":10000,"reward_free":500000,"reward_premium":2000000},
            ],
            "players":{}
        }

    def save_all(self):
        for d,f in [
            (self.players,DATA_FILE),(self.rooms,ROOMS_FILE),(self.pending,PENDING_FILE),
            (self.shop,SHOP_FILE),(self.missions,MISSIONS_FILE),(self.achievements,ACHIEVEMENTS_FILE),
            (self.events,EVENTS_FILE),(self.news,NEWS_FILE),(self.bank,BANK_FILE),
            (self.lottery,LOTTERY_FILE),(self.jackpot,JACKPOT_FILE),(self.tournament,TOURNAMENT_FILE),
            (self.clans,CLAN_FILE),(self.trades,TRADE_FILE),(self.auctions,AUCTION_FILE),
            (self.ranking,RANKING_FILE),(self.vip_system,VIP_FILE),(self.casino_stats,CASINO_FILE),
            (self.craft,CRAFT_FILE),(self.pets,PET_FILE),(self.marriages,MARRIAGE_FILE),
            (self.mafia,MAFIA_FILE),(self.stocks,STOCK_FILE),(self.mining,MINING_FILE),
            (self.farms,FARM_FILE),(self.season_pass,SEASON_FILE)
        ]:
            save_json(d,f)

db = DB()

def get_player(uid):
    if uid not in db.players:
        db.players[uid] = {
            "id":uid,"username":"","balance":100000,"total_deposit":0,"daily_bet":0,
            "vip":0,"xp":0,"level":1,"last_daily":"","wins":0,"losses":0,
            "streak_win":0,"streak_lose":0,"inventory":[],"missions_completed":[],
            "achievements":[],"referrals":[],"last_login":"","login_streak":0,
            "total_bet":0,"total_win":0,"lucky_charm":1.0,"shield_active":False,
            "double_active":False,"bet_boost":1,"clan":"","cosmetics":{
                "nickname_color":"white","badge":"","frame":""
            },"bank_balance":0,"bank_interest":0,"lottery_tickets":0,
            "tournament_points":0,"trade_rep":0,"created_at":datetime.now().isoformat(),
            "jackpot_wins":0,"is_clan_leader":False,"is_married":False,
            "spouse":"","pet":"","stocks":{},"materials":{},"season_xp":0,
            "season_premium":False,"mining_level":1,"farm_level":1
        }
        db.save_all()
    return db.players[uid]

# ========== GIAO DIỆN ==========
def create_header(text, emoji="🐊"):
    return f"{emoji} <b>{text}</b> {emoji}\n{'═'*35}\n"

def create_table(headers, rows, title=None):
    t = f"<b>{title}</b>\n" if title else ""
    t += "<pre>"
    t += "┌" + "┬".join(["─"*(len(h)+2) for h in headers]) + "┐\n"
    t += "│" + "│".join([f" {h} " for h in headers]) + "│\n"
    t += "├" + "┼".join(["─"*(len(h)+2) for h in headers]) + "┤\n"
    for row in rows:
        cells = [f" {str(c).ljust(len(headers[i]))} " for i,c in enumerate(row)]
        t += "│" + "│".join(cells) + "│\n"
    t += "└" + "┴".join(["─"*(len(h)+2) for h in headers]) + "┘</pre>"
    return t

def create_progress_bar(current, total, length=15):
    if total == 0: total = 1
    filled = min(int(current / total * length), length)
    bar = "█" * filled + "░" * (length - filled)
    return f"[{bar}] {current}/{total}"

def format_number(n):
    if n >= 1000000000: return f"{n/1000000000:.1f}B"
    elif n >= 1000000: return f"{n/1000000:.1f}M"
    elif n >= 1000: return f"{n/1000:.1f}K"
    return str(n)

def emoji_dice(d): return ['⚀','⚁','⚂','⚃','⚄','⚅'][d-1]
def emoji_bc(v): return ['🫙','🦀','🦐','🐟','🐔','🦌'][v]
def emoji_vip(level): return {0:"⚪",1:"🥈",2:"🥇",3:"💎",4:"👑",5:"🌟"}.get(level,"⚪")

# ========== GAME ENGINE ==========
class Games:
    @staticmethod
    def taixiu(): d=[random.randint(1,6) for _ in range(3)]; return d,sum(d),sum(d)>=11
    @staticmethod
    def chanle(): d=[random.randint(1,6) for _ in range(3)]; return d,sum(d),sum(d)%2==0
    @staticmethod
    def bau_cua(): return [random.randint(0,5) for _ in range(3)]
    @staticmethod
    def xoc_dia(): return [random.choice(['sấp','ngửa']) for _ in range(4)]
    @staticmethod
    def slot(): return [random.choice(['🍒','🍋','🍊','🍇','💎','7️⃣']) for _ in range(3)]
    @staticmethod
    def kbb(player):
        bot=random.choice(['kéo','búa','bao'])
        if player==bot: return bot,'draw'
        return bot,'win' if {'kéo':'bao','búa':'kéo','bao':'búa'}[player]==bot else 'lose'
    @staticmethod
    def number_game(): return random.randint(0,99)
    @staticmethod
    def hilo(): return random.randint(1,13)
    @staticmethod
    def blackjack(): return [random.randint(1,11) for _ in range(2)], sum([random.randint(1,11) for _ in range(2)])
    @staticmethod
    def roulette(): return random.randint(0,36)
    @staticmethod
    def crash(): return min(round(random.expovariate(1) + 1, 2), 100)
    @staticmethod
    def wheel_of_fortune():
        prizes = [("💩",0),("😢",1000),("😐",5000),("🙂",10000),("😊",20000),("😄",50000),("😍",100000),("🤩",200000),("🤑",500000),("👑",1000000)]
        return random.choice(prizes)

# ========== STOCK MARKET ==========
class StockMarket:
    @staticmethod
    def update_prices():
        for symbol, data in db.stocks.items():
            change = random.uniform(-data['volatility'], data['volatility'])
            new_price = max(1, int(data['price'] * (1 + change)))
            data['history'].append({"price":new_price,"time":datetime.now().isoformat()})
            data['price'] = new_price
        db.save_all()

    @staticmethod
    def buy_stock(uid, symbol, amount):
        p = get_player(uid)
        if symbol not in db.stocks: return False
        price = db.stocks[symbol]['price']
        total_cost = price * amount
        if p['balance'] < total_cost: return False
        p['balance'] -= total_cost
        p['stocks'][symbol] = p['stocks'].get(symbol,0) + amount
        db.save_all()
        return True

    @staticmethod
    def sell_stock(uid, symbol, amount):
        p = get_player(uid)
        if symbol not in db.stocks: return False
        if p['stocks'].get(symbol,0) < amount: return False
        price = db.stocks[symbol]['price']
        p['balance'] += price * amount
        p['stocks'][symbol] -= amount
        if p['stocks'][symbol] == 0: del p['stocks'][symbol]
        db.save_all()
        return True

# ========== PET SYSTEM ==========
class PetSystem:
    @staticmethod
    def adopt_pet(uid, pet_type):
        p = get_player(uid)
        if p['pet']: return False, "Bạn đã có pet!"
        pet_id = f"PET{random.randint(1000,9999)}"
        db.pets[pet_id] = {
            "id":pet_id,"owner":uid,"type":pet_type,"name":f"{pet_type.capitalize()}",
            "level":1,"xp":0,"happiness":100,"hunger":100,"created_at":datetime.now().isoformat()
        }
        p['pet'] = pet_id
        db.save_all()
        return True, pet_id

    @staticmethod
    def feed_pet(uid):
        p = get_player(uid)
        if not p['pet']: return False
        pet = db.pets.get(p['pet'])
        if not pet: return False
        if p['balance'] < 1000: return False
        p['balance'] -= 1000
        pet['hunger'] = min(100, pet['hunger']+20)
        pet['happiness'] = min(100, pet['happiness']+10)
        pet['xp'] += 5
        if pet['xp'] >= pet['level'] * 100:
            pet['xp'] = 0
            pet['level'] += 1
        db.save_all()
        return True

# ========== MARRIAGE SYSTEM ==========
class MarriageSystem:
    @staticmethod
    def propose(uid, target_uid):
        p1 = get_player(uid)
        p2 = get_player(target_uid)
        if p1['is_married'] or p2['is_married']:
            return False, "Một trong hai đã kết hôn!"
        if 'wedding_ring' not in p1.get('inventory',[]):
            return False, "Cần Nhẫn Cưới! Craft hoặc mua shop."
        p1['inventory'].remove('wedding_ring')
        p1['is_married'] = True; p1['spouse'] = target_uid
        p2['is_married'] = True; p2['spouse'] = uid
        db.marriages[f"{uid}_{target_uid}"] = {
            "player1":uid,"player2":target_uid,"date":datetime.now().isoformat()
        }
        db.save_all()
        return True, "Kết hôn thành công!"

# ========== ADMIN BOT ==========
class AdminBot:
    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if str(update.effective_user.id) not in ADMIN_IDS: return
        tp = len(db.players); tb = sum(p.get('balance',0) for p in db.players.values())
        text = create_header("ADMIN DASHBOARD") + create_table(
            ["📊 CHỈ SỐ","GIÁ TRỊ"],
            [["👥 Người chơi",tp],["💰 Tổng dư",f"{format_number(tb)}đ"],["🏠 Phòng",len(db.rooms)],
             ["⏳ Chờ",len(db.pending)],["🎫 Lottery",f"{len(db.lottery['tickets'])} vé"],
             ["💎 Jackpot",f"{format_number(db.jackpot['total'])}đ"],["💍 Kết hôn",len(db.marriages)],
             ["🐉 Pet",len(db.pets)],["📈 Stock",len(db.stocks)]])
        await update.message.reply_text(text, reply_markup=self.menu(), parse_mode='HTML')

    def menu(self):
        kb = [
            [InlineKeyboardButton("👥 Player", callback_data="ad_players"), InlineKeyboardButton("💰 Duyệt GD", callback_data="ad_pending")],
            [InlineKeyboardButton("🎁 Giftcode", callback_data="ad_gift"), InlineKeyboardButton("📢 Tin tức", callback_data="ad_news")],
            [InlineKeyboardButton("📊 Thống kê", callback_data="ad_stats"), InlineKeyboardButton("⚙️ Settings", callback_data="ad_settings")],
        ]
        return InlineKeyboardMarkup(kb)

    async def button(self, update, context):
        q = update.callback_query; await q.answer()
        if str(update.effective_user.id) not in ADMIN_IDS: return
        d = q.data
        if d == "ad_players":
            rows = [[uid,p.get('username','?'),format_number(p.get('balance',0)),f"{emoji_vip(p.get('vip',0))} VIP{p.get('vip',0)}",f"Lv{p.get('level',1)}"] for uid,p in list(db.players.items())[:10]]
            await q.edit_message_text(create_table(["ID","User","Số dư","VIP","Level"],rows,"👥 Top 10"), reply_markup=self.menu(), parse_mode='HTML')
        elif d == "ad_gift":
            code = f"CAXAU-{random.randint(1000,9999)}"
            db.events[f"gift_{code}"] = {"type":"giftcode","code":code,"amount":50000,"uses":0,"max_uses":10}
            db.save_all()
            await q.edit_message_text(f"🎁 Giftcode: <code>{code}</code> (50K, 10 lượt)", parse_mode='HTML', reply_markup=self.menu())

    def run(self):
        app = Application.builder().token(ADMIN_TOKEN).build()
        app.add_handler(CommandHandler("start", self.start))
        app.add_handler(CallbackQueryHandler(self.button))
        app.run_polling()

# ========== ROOM BOT ==========
class RoomBot:
    def __init__(self):
        self.active = {}

    async def start(self, update, context):
        uid = str(update.effective_user.id); p = get_player(uid)
        today = datetime.now().strftime("%Y-%m-%d")
        if p.get('last_login') != today:
            p['last_login'] = today; p['login_streak'] += 1
            if p['login_streak'] >= 7: p['balance'] += 10000
            db.save_all()
        if p.get('bank_balance',0) > 0:
            interest = int(p['bank_balance'] * 0.05)
            p['bank_interest'] += interest; p['bank_balance'] += interest
        vip_data = db.vip_system.get(p['vip'],{})
        if vip_data.get('daily_reward',0) > 0: p['balance'] += vip_data['daily_reward']

        my_rooms = [r for r in db.rooms.values() if uid in r['members'] or r['type']=='public']
        if not my_rooms:
            db.rooms["main"]['members'].append(uid); db.save_all()
            my_rooms = [db.rooms["main"]]

        text = create_header("CASINO SẢNH") + f"""
👤 <b>{p['username'] or 'Player'}</b> {emoji_vip(p['vip'])}
💰 Balance: <b>{format_number(p['balance'])}đ</b>
🏦 Bank: <b>{format_number(p.get('bank_balance',0))}đ</b>
⭐ Level: <b>{p['level']}</b> {create_progress_bar(p['xp'], p['level']*1000)}
🔥 Streak: <b>{p['login_streak']}</b> ngày | 🏆 Wins: <b>{p['wins']}</b>
"""
        kb = [[InlineKeyboardButton(f"{r['name']}", callback_data=f"enter_{r['id']}")] for r in my_rooms[:5]]
        kb += [
            [InlineKeyboardButton("🛒 Shop", callback_data="shop"), InlineKeyboardButton("📋 Nhiệm vụ", callback_data="missions")],
            [InlineKeyboardButton("🏦 Bank", callback_data="bank"), InlineKeyboardButton("🎫 Lottery", callback_data="lottery")],
            [InlineKeyboardButton("📊 BXH", callback_data="ranking"), InlineKeyboardButton("💎 Jackpot", callback_data="jackpot")],
            [InlineKeyboardButton("📈 Stocks", callback_data="stocks"), InlineKeyboardButton("🐉 Pet", callback_data="pet")],
            [InlineKeyboardButton("💍 Kết hôn", callback_data="marriage"), InlineKeyboardButton("⚒️ Craft", callback_data="craft")],
            [InlineKeyboardButton("🎖 Season Pass", callback_data="season"), InlineKeyboardButton("⛏ Mining", callback_data="mining")],
        ]
        await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(kb), parse_mode='HTML')

    async def button(self, update, context):
        q = update.callback_query; await q.answer()
        uid = str(update.effective_user.id); d = q.data; p = get_player(uid)
        
        if d == "shop":
            cats = {"vip":"🌟 VIP","item":"⚡ Items","lottery":"🎫 Lottery","pet":"🐉 Pets","craft":"⚒️ Craft"}
            text = "🛒 <b>CỬA HÀNG</b>\n"
            for cat_key, cat_name in cats.items():
                items = [i for i in db.shop if i['category']==cat_key]
                if items:
                    text += f"\n<b>{cat_name}</b>\n"
                    for i in items[:3]:
                        text += f"  {i['name']} - {format_number(i['price'])}đ\n  /buy {i['id']}\n"
            await q.edit_message_text(text, parse_mode='HTML')
        
        elif d == "stocks":
            StockMarket.update_prices()
            text = "📈 <b>THỊ TRƯỜNG CHỨNG KHOÁN</b>\n"
            for sym, data in db.stocks.items():
                text += f"\n{sym}: <b>{format_number(data['price'])}đ</b>"
                if p['stocks'].get(sym,0) > 0: text += f" | Bạn có: {p['stocks'][sym]}"
            text += "\n\n/muastock [symbol] [số lượng]\n/banstock [symbol] [số lượng]"
            await q.edit_message_text(text, parse_mode='HTML')
        
        elif d == "pet":
            if not p.get('pet'):
                await q.edit_message_text("🐉 <b>PET</b>\nBạn chưa có pet!\nMua pet trong shop: /buy pet_dog, pet_cat, pet_dragon\nHoặc /nhanpet [dog/cat/dragon]", parse_mode='HTML')
            else:
                pet = db.pets.get(p['pet'])
                if pet:
                    await q.edit_message_text(f"🐉 <b>{pet['name']}</b>\n⭐ Level: {pet['level']}\n✨ XP: {create_progress_bar(pet['xp'], pet['level']*100)}\n🍖 Hunger: {pet['hunger']}%\n😊 Happiness: {pet['happiness']}%\n\n/chopet - Cho ăn (1K)", parse_mode='HTML')
        
        elif d == "marriage":
            if not p['is_married']:
                await q.edit_message_text("💍 <b>KẾT HÔN</b>\nBạn chưa kết hôn!\nCần Nhẫn Cưới (craft hoặc mua)\n/cauhon [ID] - Cầu hôn", parse_mode='HTML')
            else:
                spouse = get_player(p['spouse'])
                await q.edit_message_text(f"💍 <b>ĐÃ KẾT HÔN</b>\n👤 Vợ/Chồng: {spouse.get('username','?')}", parse_mode='HTML')
        
        elif d == "craft":
            text = "⚒️ <b>CRAFT</b>\nCông thức:\n"
            for r in db.craft['recipes'][:5]:
                mats = ", ".join([f"{v}x {k}" for k,v in r['materials'].items()])
                text += f"\n{r['name']}: {mats}\n/craft {r['id']}"
            text += f"\n\nNguyên liệu của bạn:\n"
            for mat, amount in p.get('materials',{}).items():
                text += f"  {mat}: {amount}\n"
            await q.edit_message_text(text, parse_mode='HTML')
        
        elif d == "bank":
            await q.edit_message_text(f"🏦 <b>NGÂN HÀNG</b>\n💰 Balance: {format_number(p['balance'])}đ\n💳 Bank: {format_number(p.get('bank_balance',0))}đ\n📈 Lãi suất: 5%/ngày\n\n/gui [số] - Gửi tiền\n/rutbank [số] - Rút tiền", parse_mode='HTML')
        
        elif d == "ranking":
            sorted_players = sorted(db.players.items(), key=lambda x: x[1].get('total_win',0), reverse=True)[:10]
            rows = [[str(i+1),p.get('username','?'),format_number(p.get('total_win',0)),f"Lv{p.get('level',1)}"] for i,(_,p) in enumerate(sorted_players)]
            await q.edit_message_text(create_table(["#","Player","Tổng thắng","Level"],rows,"📊 BẢNG XẾP HẠNG"), parse_mode='HTML')
        
        elif d == "jackpot":
            await q.edit_message_text(f"💎 <b>JACKPOT</b>\n💰 Tổng: {format_number(db.jackpot['total'])}đ\nMỗi lần chơi Slot, 2% tiền cược được thêm vào Jackpot!\nTrúng 777 = Ăn cả Jackpot!", parse_mode='HTML')
        
        elif d == "season":
            sp = db.season_pass
            player_sp = sp['players'].get(uid,{"xp":0,"premium":False})
            text = f"🎖 <b>SEASON {sp['current']}</b>\n📅 {sp['start_date'][:10]} - {sp['end_date'][:10]}\n✨ XP: {player_sp['xp']}\n💎 Premium: {'Có' if player_sp['premium'] else 'Không'}\n\n/mua premium - Mua Premium (500K)"
            await q.edit_message_text(text, parse_mode='HTML')
        
        elif d == "mining":
            await q.edit_message_text("⛏ <b>MINING</b>\nĐào coin kiếm nguyên liệu!\n/daocoin - Đào coin (tốn 5K, nhận nguyên liệu ngẫu nhiên)", parse_mode='HTML')
        
        elif d.startswith("enter_"):
            rid = d[6:]
            room = db.rooms.get(rid)
            if not room: return
            if uid not in room['members']: room['members'].append(uid); db.save_all()
            await self.lobby(update, context, rid)
        
        elif d.startswith("play_"):
            _, game, rid = d.split('_',2)
            await self.start_game(update, context, rid, game)
        
        elif d.startswith("bet_"):
            await self.resolve_bet(update, context)

    async def lobby(self, update, context, rid):
        room = db.rooms.get(rid)
        if not room: return
        games = [
            [InlineKeyboardButton("🎲 Tài Xỉu", callback_data=f"play_taixiu_{rid}"), InlineKeyboardButton("🎯 Chẵn Lẻ", callback_data=f"play_chanle_{rid}")],
            [InlineKeyboardButton("🦀 Bầu Cua", callback_data=f"play_baucua_{rid}"), InlineKeyboardButton("🥢 Xóc Đĩa", callback_data=f"play_xocdia_{rid}")],
            [InlineKeyboardButton("🎰 Slot", callback_data=f"play_slot_{rid}"), InlineKeyboardButton("✊ KBB", callback_data=f"play_kbb_{rid}")],
            [InlineKeyboardButton("🎯 Number", callback_data=f"play_number_{rid}"), InlineKeyboardButton("🃏 Hi-Lo", callback_data=f"play_hilo_{rid}")],
            [InlineKeyboardButton("🃏 Blackjack", callback_data=f"play_bj_{rid}"), InlineKeyboardButton("🎡 Roulette", callback_data=f"play_roulette_{rid}")],
            [InlineKeyboardButton("🎡 Wheel", callback_data=f"play_wheel_{rid}"), InlineKeyboardButton("📈 Crash", callback_data=f"play_crash_{rid}")],
            [InlineKeyboardButton("🔙 Sảnh chính", callback_data="start_room")],
        ]
        await update.callback_query.edit_message_text(
            f"🏠 <b>{room['name']}</b>\n👥 {len(room['members'])} người chơi\n💰 Mức cược: {format_number(room['settings']['bet'])}đ\n\n<b>🎮 12 GAME CASINO:</b>",
            reply_markup=InlineKeyboardMarkup(games), parse_mode='HTML')

    async def start_game(self, update, context, rid, game):
        room = db.rooms.get(rid)
        if not room: return
        bet = room['settings']['bet']
        if game in ('taixiu','chanle','baucua','xocdia','number','hilo','bj','roulette','wheel','crash'):
            sid = f"{rid}_{game}_{random.randint(1000,9999)}"
            self.active[sid] = {'bets':[], 'bet':bet, 'room':rid, 'game':game}
            kb = []
            if game=='taixiu': kb = [[InlineKeyboardButton("TÀI", callback_data=f"bet_tx_T_{sid}"), InlineKeyboardButton("XỈU", callback_data=f"bet_tx_X_{sid}")]]
            elif game=='chanle': kb = [[InlineKeyboardButton("CHẴN", callback_data=f"bet_cl_C_{sid}"), InlineKeyboardButton("LẺ", callback_data=f"bet_cl_L_{sid}")]]
            elif game=='baucua': faces=['Bầu','Cua','Tôm','Cá','Gà','Nai']; kb = [[InlineKeyboardButton(f, callback_data=f"bet_bc_{i}_{sid}") for i,f in enumerate(faces)]]
            elif game=='xocdia': kb = [[InlineKeyboardButton("Chẵn", callback_data=f"bet_xd_chan_{sid}"), InlineKeyboardButton("Lẻ", callback_data=f"bet_xd_le_{sid}")]]
            elif game=='number': kb = [[InlineKeyboardButton("Lớn (50-99)", callback_data=f"bet_nb_big_{sid}"), InlineKeyboardButton("Nhỏ (0-49)", callback_data=f"bet_nb_small_{sid}")]]
            elif game=='hilo': kb = [[InlineKeyboardButton("Hi (8-13)", callback_data=f"bet_hl_hi_{sid}"), InlineKeyboardButton("Lo (1-6)", callback_data=f"bet_hl_lo_{sid}")]]
            elif game=='bj': kb = [[InlineKeyboardButton("Hit", callback_data=f"bet_bj_hit_{sid}"), InlineKeyboardButton("Stand", callback_data=f"bet_bj_stand_{sid}")]]
            elif game=='roulette': kb = [[InlineKeyboardButton("🔴 Đỏ", callback_data=f"bet_rl_red_{sid}"), InlineKeyboardButton("⚫ Đen", callback_data=f"bet_rl_black_{sid}"), InlineKeyboardButton("🟢 0", callback_data=f"bet_rl_green_{sid}")]]
            elif game=='wheel': kb = [[InlineKeyboardButton("Quay", callback_data=f"bet_wh_spin_{sid}")]]
            elif game=='crash': kb = [[InlineKeyboardButton("Cash Out", callback_data=f"bet_ch_out_{sid}")]]
            await update.callback_query.edit_message_text(
                f"🐊 <b>{game.upper()}</b> - Cược {format_number(bet)}đ\nChọn:",
                reply_markup=InlineKeyboardMarkup(kb), parse_mode='HTML')
        elif game=='slot':
            await self.play_slot(update, context, rid)
        elif game=='kbb':
            await update.callback_query.edit_message_text(f"✊ KBB - Cược {format_number(bet)}đ\n/kbb [kéo/búa/bao]", parse_mode='HTML')

    async def resolve_bet(self, update, context):
        q = update.callback_query; await q.answer()
        uid = str(update.effective_user.id); d = q.data.split('_')
        p = get_player(uid)
        if d[0]!='bet': return
        game = d[1]
        if game in ('tx','cl','bc','xd','nb','hl','bj','rl','wh','ch'):
            choice = d[2]; sid = d[3]
            session = self.active.get(sid)
            if not session: await q.answer("Phiên hết hạn"); return
            if uid in [b['uid'] for b in session['bets']]: await q.answer("Đã cược"); return
            bet_amount = session['bet']
            if p.get('bet_boost',1) > 1: bet_amount *= p['bet_boost']
            if p['balance'] < bet_amount: await q.answer("Không đủ tiền"); return
            p['balance'] -= bet_amount; p['daily_bet'] += bet_amount; p['total_bet'] += bet_amount
            session['bets'].append({'uid':uid, 'choice':choice, 'amount':bet_amount})
            if game == 'wh':
                prize_name, prize_amount = Games.wheel_of_fortune()
                p['balance'] += bet_amount + prize_amount
                p['wins'] += 1 if prize_amount > 0 else 0
                db.save_all()
                await q.edit_message_text(f"🎡 {prize_name} → {'Thắng' if prize_amount > 0 else 'Thua'} {format_number(prize_amount)}đ\n💰 {format_number(p['balance'])}đ", parse_mode='HTML')
                return
            db.save_all()
            await q.answer(f"Đã cược {choice}")
            await q.edit_message_text(f"🐊 Cược {choice}. Chờ kết quả...")
            context.job_queue.run_once(self.resolve_session, 15, data={'sid':sid, 'chat':update.effective_chat.id, 'msg':q.message.message_id})

    async def resolve_session(self, context):
        job = context.job.data; sid = job['sid']; chat = job['chat']; msg = job['msg']
        session = self.active.pop(sid, None)
        if not session: return
        game = session['game']
        txt = ""
        if game=='taixiu':
            d, total, is_tai = Games.taixiu()
            txt = f"🎲 {' '.join(emoji_dice(d))} = {total} ({'TÀI' if is_tai else 'XỈU'})\n"
            for b in session['bets']:
                win = (b['choice']=='T' and is_tai) or (b['choice']=='X' and not is_tai)
                p = get_player(b['uid'])
                if win: p['balance'] += b['amount']*2; p['wins']+=1; txt+=f"✅ +{format_number(b['amount']*2)}đ\n"
                else: p['losses']+=1; txt+=f"❌ -{format_number(b['amount'])}đ\n"
        elif game=='crash':
            crash = Games.crash()
            txt = f"📈 Crash at <b>{crash}x</b>\n"
            for b in session['bets']:
                p = get_player(b['uid'])
                if b['choice']=='out':
                    multiplier = random.uniform(1.1, crash)
                    win_amount = int(b['amount'] * multiplier)
                    p['balance'] += win_amount; p['wins']+=1
                    txt += f"✅ Cash out at {multiplier:.1f}x: +{format_number(win_amount)}đ\n"
                else:
                    p['losses']+=1
                    txt += f"❌ Crashed: -{format_number(b['amount'])}đ\n"
        db.save_all()
        try: await context.bot.edit_message_text(chat_id=chat, message_id=msg, text=txt, parse_mode='HTML')
        except: pass

    async def play_slot(self, update, context, rid):
        uid = str(update.effective_user.id); p = get_player(uid)
        room = db.rooms.get(rid); bet = room['settings']['bet'] if room else 10000
        if p['balance'] < bet: await update.callback_query.answer("Không đủ tiền"); return
        p['balance'] -= bet; p['daily_bet'] += bet; p['total_bet'] += bet
        db.jackpot['total'] += int(bet * 0.02)
        result = Games.slot()
        if result == ['7️⃣','7️⃣','7️⃣']:
            win_amount = db.jackpot['total']
            db.jackpot['total'] = 0
            db.jackpot['history'].append({"winner":uid,"amount":win_amount,"time":datetime.now().isoformat()})
            p['jackpot_wins'] += 1
        elif len(set(result))==1: win_amount = bet*10
        elif result[0]==result[1] or result[1]==result[2]: win_amount = bet*3
        else: win_amount = 0
        p['balance'] += win_amount
        if win_amount: p['wins']+=1
        else: p['losses']+=1
        db.save_all()
        txt = f"🎰 {' '.join(result)}\n"
        if 'jackpot' in locals() and win_amount >= db.jackpot.get('total',0): txt += f"🎉 JACKPOT! +{format_number(win_amount)}đ"
        elif win_amount: txt += f"✅ +{format_number(win_amount)}đ"
        else: txt += f"❌ -{format_number(bet)}đ"
        await update.callback_query.edit_message_text(f"{txt}\n💰 {format_number(p['balance'])}đ | 💎 JP: {format_number(db.jackpot['total'])}đ", parse_mode='HTML')

    async def extra_commands(self, update, context):
        uid = str(update.effective_user.id); p = get_player(uid)
        msg = update.message.text
        
        if msg.startswith('/muastock'):
            parts = msg.split()
            if len(parts) < 3: await update.message.reply_text("/muastock [symbol] [số lượng]"); return
            sym, amount = parts[1], int(parts[2])
            ok = StockMarket.buy_stock(uid, sym, amount)
            await update.message.reply_text(f"{'✅ Mua' if ok else '❌'} {amount} {sym}")
        
        elif msg.startswith('/banstock'):
            parts = msg.split()
            if len(parts) < 3: await update.message.reply_text("/banstock [symbol] [số lượng]"); return
            sym, amount = parts[1], int(parts[2])
            ok = StockMarket.sell_stock(uid, sym, amount)
            await update.message.reply_text(f"{'✅ Bán' if ok else '❌'} {amount} {sym}")
        
        elif msg.startswith('/nhanpet'):
            parts = msg.split()
            if len(parts) < 2: await update.message.reply_text("/nhanpet [dog/cat/dragon]"); return
            pet_type = parts[1]
            ok, msg_text = PetSystem.adopt_pet(uid, pet_type)
            await update.message.reply_text(f"{'✅' if ok else '❌'} {msg_text if not ok else 'Nhận pet thành công!'}")
        
        elif msg.startswith('/chopet'):
            ok = PetSystem.feed_pet(uid)
            await update.message.reply_text(f"{'✅ Cho pet ăn' if ok else '❌'} - Pet no bụng hơn!")
        
        elif msg.startswith('/cauhon'):
            parts = msg.split()
            if len(parts) < 2: await update.message.reply_text("/cauhon [ID]"); return
            target = parts[1]
            ok, msg_text = MarriageSystem.propose(uid, target)
            await update.message.reply_text(f"{'✅' if ok else '❌'} {msg_text}")
        
        elif msg.startswith('/daocoin'):
            if p['balance'] < 5000: await update.message.reply_text("Cần 5,000đ để đào!"); return
            p['balance'] -= 5000
            reward = random.choice(['mat_gold','mat_diamond'])
            amount = random.randint(1,3)
            p.setdefault('materials',{})[reward] = p['materials'].get(reward,0) + amount
            p['mining_level'] += random.randint(1,5)
            db.save_all()
            await update.message.reply_text(f"⛏ Đào được {amount}x {reward}!")

    def run(self):
        app = Application.builder().token(ROOM_TOKEN).build()
        app.add_handler(CommandHandler("start", self.start))
        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.extra_commands))
        app.add_handler(CallbackQueryHandler(self.button))
        app.run_polling()

# ========== PROFILE BOT ==========
class ProfileBot:
    async def start(self, update, context):
        uid = str(update.effective_user.id); p = get_player(uid)
        today = datetime.now().strftime("%Y-%m-%d")
        if p.get('last_login') != today: p['last_login'] = today; p['login_streak'] += 1; db.save_all()
        text = create_header("PROFILE") + f"""
👤 {p['username'] or 'Player'} {emoji_vip(p['vip'])}
💰 {format_number(p['balance'])}đ | 🏦 {format_number(p.get('bank_balance',0))}đ
⭐ Lv{p['level']} {create_progress_bar(p['xp'], p['level']*1000)}
🏆 Wins: {p['wins']} | ❌ Losses: {p['losses']}
"""
        kb = [[InlineKeyboardButton("🎮 CHƠI GAME", callback_data="p_games")],
              [InlineKeyboardButton("🛒 Shop", callback_data="p_shop"), InlineKeyboardButton("💳 Nạp", callback_data="p_nap")]]
        await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(kb), parse_mode='HTML')

    async def button(self, update, context):
        q = update.callback_query; await q.answer()
        uid = str(update.effective_user.id); d = q.data
        if d == "p_games":
            kb = [[InlineKeyboardButton(g, callback_data=f"pg_{c}") for g,c in [("🎲 TX","tx"),("🎯 CL","cl"),("🎰 Slot","slot")]]]
            kb.append([InlineKeyboardButton("🔙 Quay lại", callback_data="p_menu")])
            await q.edit_message_text("🎮 Chọn game:", reply_markup=InlineKeyboardMarkup(kb), parse_mode='HTML')
        elif d == "p_nap":
            tid = f"NAP{random.randint(100000,999999)}"
            db.pending[tid] = {"user_id":uid,"amount":100000,"time":datetime.now().isoformat()}
            db.save_all()
            await q.edit_message_text(f"📤 Yêu cầu nạp 100K, mã <code>{tid}</code>", parse_mode='HTML')

    def run(self):
        app = Application.builder().token(PROFILE_TOKEN).build()
        app.add_handler(CommandHandler("start", self.start))
        app.add_handler(CallbackQueryHandler(self.button))
        app.run_polling()

# ========== MAIN ==========
if __name__ == "__main__":
    print("🐊 CÁ XẤU ROOM v6 - ULTIMATE CASINO KING")
    print("✅ TOKEN MỚI ĐÃ CẬP NHẬT")
    print("👑 Admin ID: 8994885450")
    for bot in [AdminBot(), RoomBot(), ProfileBot()]:
        threading.Thread(target=bot.run, daemon=True).start()
    while True: time.sleep(1)
