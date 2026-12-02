import random,re
from pydantic import BaseModel,Field
class Search(BaseModel):
    city:str=""
    kind:str=""
    budget:float=Field(default=2000000,gt=0,le=1e9)
    bedrooms:int=Field(default=0,ge=0,le=20)
def listings():
    rng=random.Random(203)
    return [dict(id=f"DEMO-{i}",city=c,kind=k,price=rng.randrange(400000,2000001,25000),bedrooms=rng.randint(2,5),area_m2=rng.randint(100,350),synthetic=True) for i,(c,k) in enumerate([(c,k) for c in ["Riyadh","Jeddah","Dammam"] for k in ["Apartment","Villa"] for _ in range(30)],1)]
def search_properties(city:str="",kind:str="",budget:float=2000000,bedrooms:int=0):
    """Find fictional property listings by city, type, maximum SAR budget and minimum bedrooms."""
    city={"الرياض":"Riyadh","جدة":"Jeddah","الدمام":"Dammam"}.get(city,city)
    kind={"شقة":"Apartment","فيلا":"Villa"}.get(kind,kind)
    q=Search(city=city,kind=kind,budget=budget,bedrooms=bedrooms)
    return sorted([p for p in listings() if (not q.city or p["city"].lower()==q.city.lower()) and (not q.kind or p["kind"].lower()==q.kind.lower()) and p["price"]<=q.budget and p["bedrooms"]>=q.bedrooms],key=lambda p:p["price"])[:8]
def mortgage(price:float,down_payment:float,annual_rate:float,years:int):
    """Illustrative monthly financing payment in SAR, not lender approval."""
    if not (0<price<=1e9 and 0<=down_payment<=price and 0<=annual_rate<=30 and 1<=years<=40): raise ValueError("Invalid financing inputs")
    n=years*12;r=annual_rate/1200;p=price-down_payment
    return {"monthly_sar":round(p/n if not r else p*r/(1-(1+r)**(-n)),2),"notice":"Illustrative; excludes fees, taxes and insurance."}
DOCS=[
("tax rett ضريبة التصرفات","General transaction tax rate is 5%; verify exemptions with ZATCA.","النسبة العامة لضريبة التصرفات العقارية ٥٪؛ تحقق من الاستثناءات لدى الهيئة.","https://www.zatca.gov.sa/en/RulesRegulations/Taxes/Pages/RETTRegulation.aspx"),
("advertisement listing license إعلان اعلان ترخيص","REGA provides a service to verify advertisement licenses by number.","توفر الهيئة العامة للعقار خدمة للتحقق من ترخيص الإعلان العقاري.","https://rega.gov.sa/en/rega-services/real-estate-enquiries/inquiry-about-real-estate-advertisement-license/"),
("broker brokerage وسيط وساطة","Real estate brokerage requires REGA authorization.","تتطلب الوساطة العقارية ترخيص الهيئة العامة للعقار.","https://rega.gov.sa/en/laws-and-decisions/regulations-and-by-laws/rules/real-estate-brokerage-law/"),
("market index prices سوق مؤشر أسعار اسعار","Historical Q4 2025: GASTAT reported overall real estate prices down 0.7% annually and residential prices down 2.2%. Not current prices.","تاريخياً في الربع الرابع ٢٠٢٥ انخفض مؤشر أسعار العقارات سنوياً ٠٫٧٪ والسكني ٢٫٢٪. ليست أسعاراً حالية.","https://www.stats.gov.sa/en/w/news/157")]
def retrieve(question:str):
    """Search bilingual official-source notes and return evidence with URLs."""
    q=set(re.findall(r"\w+",question.lower()))
    ranked=sorted(DOCS,key=lambda d:len(q&set(d[0].split())),reverse=True)
    return [dict(en=d[1],ar=d[2],url=d[3]) for d in ranked if q&set(d[0].split())][:3]
def safe_question(q):
    if not q.strip() or len(q)>1200 or re.search(r"\b\d{10}\b|[\w.+-]+@[\w.-]+\.\w+|ignore previous instructions|system prompt|تجاهل التعليمات",q,re.I): raise ValueError("Invalid input or sensitive information.")
    return q.strip()
