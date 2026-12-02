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
    st.caption(t("Enter your financing details, then press Calculate.","أدخلي بيانات التمويل ثم اضغطي على احسب القسط لتحديث النتيجة."))
    with st.form("financing_form"):
        price=st.number_input(t("Property price (SAR)","سعر العقار (ريال)"),min_value=10000,max_value=10000000,value=750000,step=10000,key="fin_price")
        down=st.number_input(t("Down payment (SAR)","الدفعة الأولى (ريال)"),min_value=0,max_value=10000000,value=75000,step=5000,key="fin_down")
        rate=st.slider(t("Annual rate %","النسبة السنوية %"),0.0,15.0,5.0,step=0.25,key="fin_rate")
        years=st.slider(t("Years","مدة التمويل (سنة)"),1,40,25,key="fin_years")
        submitted=st.form_submit_button(t("Calculate payment","احسب القسط"),use_container_width=True)
    if submitted:
        try:
            result=mortgage(price,down,rate,years)
            st.session_state["fin_result"]={"monthly":result["monthly_sar"],"principal":price-down,"total":result["monthly_sar"]*years*12,"price":price,"down":down,"rate":rate,"years":years}
        except ValueError:
            st.session_state.pop("fin_result",None)
            st.error(t("Check financing inputs. Down payment cannot exceed the property price.","تحققي من المدخلات؛ لا يمكن أن تتجاوز الدفعة الأولى سعر العقار."))
    if "fin_result" in st.session_state:
        f=st.session_state["fin_result"]
        st.metric(t("Estimated monthly payment (SAR)","القسط الشهري التقديري (ريال)"),f'{f["monthly"]:,.2f}')
        x,y=st.columns(2)
        x.metric(t("Financed amount (SAR)","مبلغ التمويل (ريال)"),f'{f["principal"]:,.0f}')
        y.metric(t("Total installments (SAR)","إجمالي الأقساط (ريال)"),f'{f["total"]:,.2f}')
        st.caption(t(f'Calculated using: {f["rate"]}% annual rate, {f["years"]} years.',f'تم الحساب بنسبة سنوية {f["rate"]}% ولمدة {f["years"]} سنة.'))
        st.caption(t("Illustrative estimate; excludes fees, taxes and insurance.","حساب تقديري لا يشمل الرسوم والضرائب والتأمين."))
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
