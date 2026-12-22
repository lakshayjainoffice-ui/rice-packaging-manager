
import streamlit as st
import pandas as pd
import hashlib, io, re, os
import psycopg
from psycopg.rows import dict_row
from datetime import date
from pathlib import Path

APP_DIR=Path(__file__).parent
DATABASE_URL=os.environ.get("DATABASE_URL", "")
APP_PASSWORD=os.environ.get("APP_PASSWORD", "")
SEED_VARIANTS=[('202 SPECIAL PULAO STEAM', '31'), ('4XL 1121 RICE STEAM', '130'), ('ABBUJAAN SELLA SIZER', '91'), ('ABBUJAAN SIZER SELLA', '118'), ('ADK XXXL SELLA', '126'), ('ADK XXXL SELLA GREEN', '144'), ('AMERICAN WING TOURIST BAG', '110'), ('ANNA GOLD BASMATI SELLA BLACK', '152'), ('ANNA GOLD SELLA RED', '149'), ('ANNA GOLD SPECIAL SELLA GREEN', '150'), ('ANNA GOLD XXXL PULAO SELLA NEELA', '151'), ('AZEEM 1121 STEAM SIZER', '38'), ('B B XXXL1121 STEAM', '29'), ('B M XXXL SELLA', '115'), ('BADE NAVAB XXXL 1121 STEAM', '33'), ('BHOJAN SMART XXXL SELLA', '111'), ('BIGDE NAWAB STEAM', '131'), ('BRB XXXL STEAM', '71'), ('GOLDEN PATTI SELLA', '36'), ('GULNAAZ XXXL 1121 STEAM', '113'), ('KHANA KHAZANA BEST MOGRA', '41'), ('KHANA KHAZANA DUBAR NO-6', '9'), ('KHANA KHAZANA GOLD NO-7', '10'), ('KHANA KHAZANA MINI MOGRA', '40'), ('KHANA KHAZANA MOGRA', '39'), ('KHANA KHAZANA PREMIUM MOGRA', '11'), ('KHANA KHAZANA PREMIUM WAND 1KG (1X20)', '62'), ('KHANA KHAZANA PREMIUM WAND NO-2', '5'), ('KHANA KHAZANA PREMIUM WAND NO-2 (5KG)', '51'), ('KHANA KHAZANA ROYAL NO-1', '6'), ('KHANA KHAZANA ROYAL STEAM', '80'), ('KHANA KHAZANA ROZAN NO-6', '60'), ('KHANA KHAZANA ROZANA STEAM', '79'), ('KHANA KHAZANA SELECT STEAM', '89'), ('KHANA KHAZANA SLIM 1121 SIZER STEAM', '49'), ('KHANA KHAZANA SPECIAL NO-3', '7'), ('KHANA KHAZANA SPECIAL OLD', '58'), ('KHANA KHAZANA SPECIAL STEAM', '70'), ('KHANA KHAZANA SUPER NO-5', '125'), ('KHANA KHAZANA TIBAR', '8'), ('KHANA KHAZANA TINI MOGRA', '48'), ('KHANA KHAZANA WHITE SELLA', '61'), ('KHANA KHAZANA XXXL 1121 STEAM', '50'), ('LAL HAVELI ROZANA STEAM', '66'), ('LAL HAVELI SELLA', '117'), ('LAL HAVELI SUPER STEAM (NEELA)', '65'), ('LAL HAVELI XXXL 1121 BROWN', '142'), ('LAL HAVELI XXXL PULAO STEAM (GREEN)', '141'), ('MAKHAN 4XL 1121 STEAM', '154'), ('MAKHAN BHOG REGULAR SELLA', '112'), ('MAKHAN BHOG SPECIAL SELLA', '99'), ('MAKHAN BHOG SPECIAL STEAM ORANGE', '143'), ('MAKHAN REGULAR STEAM', '18'), ('MAKHAN SPECIAL OLD', '14'), ('MAKHAN SPECIAL STEAM', '69'), ('MAKHAN XXXL 1121 STEAM', '124'), ('MAKHAN XXXL CLASSIC', '120'), ('MAN MANDIR GOLD SELLA', '82'), ('MAN MANDIR SELLA', '73'), ('MAN MANDIR SILVER SELLA', '85'), ('MUGAL MAHAL 4XL STEAM', '97'), ('MUGAL MAHAL XXXL 1121 STEAM', '86'), ('MUGAL MAHAL XXXL SELLA PULAO', '119'), ('NIKAH 1121 SELLA', '102'), ('NIKAH BASMATI', '94'), ('NIKAH SELLA', '84'), ('PEER KABIR SELLA', '116'), ('PUNJABI PULAO SBT STEAM', '108'), ('PUNJABI PULAO STEAM', '32'), ('PUNJABI PULAO XXXL STEAM', '72'), ('REAL CHOICE DAILY SELLA', '37'), ('REAL CHOICE XXXL SELLA', '127'), ('ROYAL BIRYANI DAILY SELLA', '140'), ('ROYAL BIRYANI SELLA', '123'), ('ROYAL CHOICE BASMATI', '103'), ('ROYAL CHOICE PREMIUM WAND SELLA', '35'), ('ROYAL CHOICE ROZANA', '28'), ('ROYAL CHOICE SPECIAL SELLA', '98'), ('ROYAL CHOICE STEAM', '147'), ('ROYAL CHOICE XXXL PULAO SELLA', '145'), ('ROYAL CHOICE XXXL RAW', '104'), ('ROYAL PALACE 4XL MAHARAJA', '74'), ('ROYAL PALACE 50 CARRAT STEAM', '95'), ('ROYAL PALACE 80 CARRAT STEAM', '88'), ('ROYAL PALACE 90 CARRAT STEAM', '87'), ('ROYAL PALACE BARKAT STEAM', '78'), ('ROYAL PALACE DAILY DELIGHT STEAM', '67'), ('ROYAL PALACE DUBAR', '105'), ('ROYAL PALACE DUBAR 10KG', '114'), ('ROYAL PALACE EVERGREEN STEAM', '19'), ('ROYAL PALACE HARROJ GINI NO-70', '107'), ('ROYAL PALACE HARROJ MINI NO-60', '106'), ('ROYAL PALACE HARROJ NIKI NO-40', '122'), ('ROYAL PALACE HARROJ TINI NO-50', '121'), ('ROYAL PALACE MINI DUBAR', '45'), ('ROYAL PALACE MINI MOGRA', '52'), ('ROYAL PALACE PREMIUM MOGRA', '53'), ('ROYAL PALACE ROZANA', '68'), ('ROYAL PALACE SELECT', '54'), ('ROYAL PALACE SELECT XXXL BIRYANI', '20'), ('ROYAL PALACE SLIM RICE', '109'), ('ROYAL PALACE SPECIAL SELLA', '101'), ('ROYAL PALACE TIBAR', '44'), ('ROYAL PALACE TINI MOGRA', '43'), ('ROYAL PALACE XXL SPECIAL', '55'), ('ROYAL PALACE XXXL 1121 BIRYANI', '42'), ('ROYAL PALACE XXXL 1121 SELLA', '46'), ('ROYAL PALACE XXXL 1121 STEAM', '81'), ('ROYAL PALACE XXXL LAJAWAB', '77'), ('ROYAL PALACE XXXL LAZEEZ', '75'), ('ROYAL PALACE XXXL NAWAB SETAM', '93'), ('ROYAL PALACE XXXL ROYAL', '56'), ('ROYAL PALACE XXXL STEAM', '96'), ('ROYAL PALACE XXXL SUPER', '76'), ('ROYAL PALACE XXXL SUPREME', '92'), ('ROYAL PULAO BASMATI', '12'), ('ROYAL PULAO DUBAR', '13'), ('ROYAL PULAO DUBAR 10KG', '17'), ('ROYAL PULAO TIBAR', '15'), ('ROYAL PULAO TINI MOGRA', '27'), ('ROYAL PULAO TINI MOGRA 10KG', '16'), ('SUPER BIRYANI XXL STEAM', '59'), ('SUPER BIRYANI XXXL SELLA', '83'), ('SUPER BIRYANI XXXL STEAM', '34'), ('TERI REHMAT 1121 SIZER STEAM', '128'), ('TERI REHMAT SPECIAL SELLA', '153'), ('UJALA DUBAR', '22'), ('UJALA KHANDESHI KHICHADI', '90'), ('UJALA MOGRA', '21'), ('UJALA PUNNI STEAM', '129'), ('UJALA REGULAR', '24'), ('UJALA ROZANA', '30'), ('UJALA SONAM STEAM', '132'), ('UJALA SUPER MOGRA', '25'), ('UJALA SUPER TIBAR', '26'), ('UJALA TIBAR', '23'), ('UJJAWAL GOLDEN SELLA', '146')]

st.set_page_config(page_title="Rice Packaging Manager",page_icon="📦",layout="wide")
st.markdown("""
<style>
.stApp{background:#fff;color:#172033}
[data-testid="stSidebar"]{background:#f6f8fb;border-right:1px solid #e7ecf2}
.block-container{padding-top:1.6rem;padding-bottom:2rem;max-width:1500px}
h1,h2,h3{color:#142238}
[data-testid="stMetric"]{background:#f7f9fc;border:1px solid #e7ecf2;padding:16px;border-radius:12px}
.stButton>button,.stDownloadButton>button{border-radius:8px;font-weight:600}
div[data-testid="stDataFrame"]{border:1px solid #e7ecf2;border-radius:10px;overflow:hidden}
</style>
""",unsafe_allow_html=True)

def norm(x): return re.sub(r"\s+"," ",str(x)).strip().casefold()
def db():
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL is not configured. Add the Supabase database connection string in the hosting environment.")
    return psycopg.connect(DATABASE_URL, row_factory=dict_row, sslmode="require")
def query(sql,args=()):
    sql=sql.replace("?", "%s")
    with db() as c:
        with c.cursor() as cur:
            cur.execute(sql,args)
            return cur.fetchall()
def execute(sql,args=()):
    sql=sql.replace("?", "%s")
    with db() as c:
        with c.cursor() as cur:
            if sql.lstrip().upper().startswith("INSERT INTO") and " RETURNING " not in sql.upper():
                cur.execute(sql+" RETURNING id",args)
                row=cur.fetchone()
                return row["id"] if row else None
            cur.execute(sql,args)
            return None
def init():
    for name,code in SEED_VARIANTS:
        execute("INSERT INTO variants(item_code,name,tracked) VALUES(%s,%s,TRUE) ON CONFLICT (name) DO NOTHING",(code,name))
def variants(tracked=None):
    sql="SELECT * FROM variants"; args=()
    if tracked is not None: sql+=" WHERE tracked=%s"; args=(bool(tracked),)
    return query(sql+" ORDER BY name",args)
def stock():
    return pd.DataFrame(query("""SELECT v.item_code AS Code,v.name AS Variant,
    COALESCE(SUM(t.qty_in),0)-COALESCE(SUM(t.qty_out),0) AS Bags
    FROM variants v LEFT JOIN transactions t ON t.variant_id=v.id
    WHERE v.tracked=TRUE GROUP BY v.id ORDER BY v.name"""))
def add_txn(d,kind,v_id,qin,qout,ref="",notes=""):
    execute("INSERT INTO transactions(txn_date,txn_type,variant_id,qty_in,qty_out,reference,notes) VALUES(?,?,?,?,?,?,?)",
            (str(d),kind,v_id,int(qin),int(qout),ref,notes))

if not APP_PASSWORD:
    st.error("App login is not configured yet. Set APP_PASSWORD in the hosting environment.")
    st.stop()
if not st.session_state.get("authenticated", False):
    st.title("Rice Packaging Manager")
    st.caption("Sign in to access packaging stock")
    with st.form("login"):
        entered=st.text_input("Password",type="password")
        submitted=st.form_submit_button("Sign in",type="primary")
    if submitted:
        if hashlib.sha256(entered.encode()).digest()==hashlib.sha256(APP_PASSWORD.encode()).digest():
            st.session_state.authenticated=True
            st.rerun()
        else:
            st.error("Incorrect password.")
    st.stop()

try:
    init()
    all_v=variants(); active_v=variants(True)
except Exception as e:
    st.error(f"Cloud database connection failed: {e}")
    st.stop()
lookup={norm(v["name"]):v for v in all_v}
tracked_lookup={k:v for k,v in lookup.items() if v["tracked"]}
st.title("Rice Packaging Manager")
st.caption("Empty-bag inventory  ·  Single combined stock  ·  Quantity only")
pages=["Dashboard","Variant Master","Opening Stock","Purchases","Import Sales","Adjustments","Stock Ledger","Backup"]
page=st.sidebar.radio("MENU",pages)

if page=="Dashboard":
    sf=stock(); total=int(sf["Bags"].sum()) if not sf.empty else 0
    a,b,c=st.columns(3); a.metric("Total bags in stock",f"{total:,}"); b.metric("Tracked variants",len(active_v)); c.metric("Ignored items",len(all_v)-len(active_v))
    if not sf.empty:
        st.subheader("Current stock")
        search=st.text_input("Search variant")
        if search: sf=sf[sf.Variant.str.contains(search,case=False,na=False)]
        st.dataframe(sf,use_container_width=True,hide_index=True)
        st.download_button("Download stock report",sf.to_csv(index=False).encode(),"current_packaging_stock.csv","text/csv")
    else: st.info("Enter opening stock or purchases to get started.")

elif page=="Variant Master":
    st.subheader("Choose which items to track")
    st.caption("Untick items that should be ignored. You can add as many new variants as needed.")
    vdf=pd.DataFrame(all_v)[["id","item_code","name","tracked"]]
    edited=st.data_editor(vdf,hide_index=True,use_container_width=True,disabled=["id","item_code","name"],
        column_config={"tracked":st.column_config.CheckboxColumn("Track stock?")})
    if st.button("Save tracking choices",type="primary"):
        with db() as c:
            for _,r in edited.iterrows(): c.execute("UPDATE variants SET tracked=? WHERE id=?",(bool(r.tracked),int(r.id)))
        st.success("Saved."); st.rerun()
    with st.expander("Add a new variant"):
        with st.form("new_variant"):
            code=st.text_input("Item code (optional)"); name=st.text_input("Variant name")
            if st.form_submit_button("Add variant"):
                if not name.strip(): st.error("Enter a name.")
                else:
                    try: execute("INSERT INTO variants(item_code,name,tracked) VALUES(?,?,1)",(code.strip(),name.strip())); st.success("Added."); st.rerun()
                    except Exception as e: st.error(f"Could not add: {e}")

elif page=="Opening Stock":
    st.subheader("Enter opening empty-bag stock")
    if active_v:
        with st.form("opening"):
            d=st.date_input("Date",date.today()); name=st.selectbox("Variant",[v["name"] for v in active_v])
            qty=st.number_input("Opening bags",min_value=0,step=1); note=st.text_input("Notes","Opening balance")
            if st.form_submit_button("Save opening stock") and qty>0:
                add_txn(d,"OPENING",lookup[norm(name)]["id"],qty,0,"OPENING",note); st.success("Opening stock saved.")
    else: st.warning("Enable at least one item in Variant Master.")

elif page=="Purchases":
    st.subheader("Record empty-bag purchases")
    if active_v:
        with st.form("purchase"):
            d=st.date_input("Purchase date",date.today()); name=st.selectbox("Variant",[v["name"] for v in active_v])
            qty=st.number_input("Bags received",min_value=1,step=1); ref=st.text_input("Supplier bill / reference"); note=st.text_input("Notes")
            if st.form_submit_button("Add purchase"):
                add_txn(d,"PURCHASE",lookup[norm(name)]["id"],qty,0,ref,note); st.success("Purchase added.")

elif page=="Import Sales":
    st.subheader("Import sales quantity summary")
    st.info("Reads MAIN_TEST_1 from Excel (or item_name and qnty from CSV). Weight is ignored. Quantities are combined by item name.")
    up=st.file_uploader("Upload Excel or CSV",type=["xlsx","xls","csv"])
    if up:
        raw=up.getvalue(); digest=hashlib.sha256(raw).hexdigest()
        try:
            if up.name.lower().endswith(".csv"):
                df=pd.read_csv(io.BytesIO(raw)); sheet="CSV"
            else:
                book=pd.ExcelFile(io.BytesIO(raw)); sheet="MAIN_TEST_1" if "MAIN_TEST_1" in book.sheet_names else book.sheet_names[0]
                df=pd.read_excel(io.BytesIO(raw),sheet_name=sheet)
            df.columns=[str(x).strip().lower() for x in df.columns]
            st.caption(f"Source: {sheet}")
            if not {"item_name","qnty"}.issubset(df.columns): st.error("Required columns item_name and qnty were not found.")
            else:
                df["item_name"]=df.item_name.map(lambda x: re.sub(r"\s+"," ",str(x)).strip())
                df["qnty"]=pd.to_numeric(df.qnty,errors="coerce")
                grouped=df.groupby("item_name",as_index=False).qnty.sum()
                sales=[]; ignored=[]; unlisted=[]
                for _,r in grouped.iterrows():
                    name=r.item_name; qty=r.qnty
                    if pd.isna(qty) or qty<=0: continue
                    item=lookup.get(norm(name))
                    if item and item["tracked"]: sales.append((item,int(qty)))
                    elif item: ignored.append({"Item":name,"Quantity ignored":int(qty)})
                    else: unlisted.append({"Item":name,"Quantity skipped":int(qty)})
                st.subheader("Preview")
                if sales: st.dataframe(pd.DataFrame([{"Variant":v["name"],"Bags sold":n} for v,n in sales]),use_container_width=True,hide_index=True)
                if ignored:
                    st.write("Ignored items — no deduction")
                    st.dataframe(pd.DataFrame(ignored),use_container_width=True,hide_index=True)
                if unlisted:
                    st.info("Items not listed in Variant Master are automatically skipped. No stock will be deducted for them.")
                    st.dataframe(pd.DataFrame(unlisted),use_container_width=True,hide_index=True)
                if query("SELECT id FROM import_batches WHERE file_hash=?",(digest,)):
                    st.error("This exact file has already been imported.")
                elif sales:
                    st.warning("Confirm this file covers the intended sales period and has not already been included in another export. This file has no invoice/date fields, so overlapping summaries cannot be detected.")
                    if st.button("Post sales deductions",type="primary"):
                        with db() as c:
                            c.execute("INSERT INTO import_batches(filename,file_hash,row_count) VALUES(?,?,?)",(up.name,digest,len(sales)))
                            for v,n in sales:
                                c.execute("INSERT INTO transactions(txn_date,txn_type,variant_id,qty_out,reference,notes) VALUES(?,?,?,?,?,?)",
                                          (str(date.today()),"SALE",v["id"],n,up.name,"Imported quantity summary"))
                        st.success(f"Deducted {sum(n for _,n in sales):,} bags across {len(sales)} tracked items."); st.rerun()
                elif not sales: st.info("No tracked positive quantities found. Unlisted and ignored items were skipped.")
        except Exception as e: st.error(f"Could not read file: {e}")

elif page=="Adjustments":
    st.subheader("Damage or stock correction")
    if active_v:
        with st.form("adjust"):
            d=st.date_input("Date",date.today()); name=st.selectbox("Variant",[v["name"] for v in active_v])
            direction=st.radio("Adjustment",["Reduce stock (damage / shortage)","Increase stock (surplus found)"])
            qty=st.number_input("Number of bags",min_value=1,step=1); reason=st.text_input("Reason")
            if st.form_submit_button("Post adjustment"):
                if not reason.strip(): st.error("Enter a reason.")
                else:
                    v=lookup[norm(name)]; add_txn(d,"ADJUSTMENT",v["id"],0 if direction.startswith("Reduce") else qty,qty if direction.startswith("Reduce") else 0,"",reason); st.success("Adjustment saved.")

elif page=="Stock Ledger":
    data=query("""SELECT t.txn_date AS Date,t.txn_type AS Type,v.item_code AS Code,v.name AS Variant,
    t.qty_in AS Bags_In,t.qty_out AS Bags_Out,t.reference AS Reference,t.notes AS Notes
    FROM transactions t JOIN variants v ON v.id=t.variant_id ORDER BY t.txn_date DESC,t.id DESC""")
    st.subheader("Stock transaction ledger")
    if data:
        ldf=pd.DataFrame(data); st.dataframe(ldf,use_container_width=True,hide_index=True)
        st.download_button("Download ledger CSV",ldf.to_csv(index=False).encode(),"packaging_stock_ledger.csv","text/csv")
    else: st.info("No transactions recorded yet.")

elif page=="Backup":
    st.subheader("Cloud database backup")
    st.info("The database is now stored in Supabase. Use Supabase's database backup/export tools for a full cloud backup. This app page does not create a local SQLite backup.")
    st.caption("Before entering live stock, test a database export and restore procedure.")
