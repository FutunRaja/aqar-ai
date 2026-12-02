import streamlit as st
import os
from core import search_properties,mortgage
from engine import answer
st.set_page_config(page_title="AQAR AI | عقار",page_icon="🏠",layout="wide")
ar=st.sidebar.radio("Language / اللغة",["English","العربية"])=="العربية"
def t(en,a): return a if ar else en
if ar: st.markdown("<style>.stApp {direction:rtl;text-align:right}</style>",unsafe_allow_html=True)
st.title("AQAR AI | عقار")
st.caption(t("Saudi real estate decision support","مساعد القرار العقاري السعودي"))
st.warning(t("Fictional listings. Estimates are illustrative. Do not enter personal identifiers.","العقارات افتراضية والحسابات تقديرية. لا تدخل معلومات شخصية."))
a,b,c=st.tabs([t("Property finder","البحث عن عقار"),t("Financing","التمويل"),t("AI assistant","المساعد الذكي")])
with a:
    city=st.selectbox(t("City","المدينة"),["","Riyadh","Jeddah","Dammam"])
    kind=st.selectbox(t("Type","النوع"),["","Apartment","Villa"])
    budget=st.number_input(t("Budget SAR","الميزانية"),10000,10000000,800000,25000)
    beds=st.slider(t("Minimum bedrooms","عدد الغرف"),0,5,2)
    for p in search_properties(city,kind,budget,beds):
        with st.container(border=True):
            st.subheader(p["id"]+" • "+p["city"]+" • "+p["kind"])
            st.metric("SAR",f'{p["price"]:,}')
            st.write(f'{p["area_m2"]} m² | {p["bedrooms"]} '+t("bedrooms","غرف"))
with b:
    price=st.number_input(t("Price","السعر"),10000,10000000,750000,10000)
    down=st.number_input(t("Down payment","الدفعة الأولى"),0,price,min(75000,price),5000)
    rate=st.slider(t("Annual rate %","النسبة السنوية"),0.0,15.0,5.0)
    years=st.slider(t("Years","السنوات"),1,40,25)
    st.metric(t("Estimated monthly SAR","القسط الشهري التقديري"),mortgage(price,down,rate,years)["monthly_sar"])
with c:
    key=os.getenv("GEMINI_API_KEY")
    if not key:
        try: key=st.secrets.get("GEMINI_API_KEY")
        except Exception: pass
    st.caption(t("Gemini enabled" if key else "Offline source search","Gemini متاح" if key else "بحث المصادر دون مفتاح"))
    q=st.text_area(t("Ask a question","اسأل عن العقار"),max_chars=1200)
    if st.button(t("Ask","اسأل")):
        try: st.markdown(answer(q,key))
        except ValueError as e: st.warning(str(e))
        except Exception: st.error(t("AI unavailable; try again.","الخدمة غير متاحة."))
