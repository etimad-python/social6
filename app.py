import streamlit as st
import streamlit.components.v1 as components
import lesson_01 as lesson1
import unit3_lesson2 as lesson2
import unit3_lesson3 as lesson3

st.set_page_config(page_title="مغامرة الدراسات الاجتماعية", page_icon="🌈", layout="centered")
st.markdown("""<style>
.stApp{background:linear-gradient(135deg,#e4f8ff,#fff3d6,#ffe7f5)!important;color:#172b4d!important}
.block-container{max-width:900px;direction:rtl;padding-top:1rem}
h1,h2,h3,p,label,[data-testid="stMarkdownContainer"]{direction:rtl;text-align:right;color:#172b4d!important;font-family:Tahoma,Arial,sans-serif!important}
h1{font-size:2.4rem!important}h2,h3{font-size:1.7rem!important}
[data-testid="stRadio"]{direction:rtl;background:white!important;border:2px solid #a0d9f2;border-radius:18px;padding:15px}
[data-testid="stRadio"] label,[data-testid="stRadio"] label p{font-size:1.3rem!important;font-weight:800!important;color:#172b4d!important}
[data-testid="stRadio"] [role="radiogroup"]{gap:12px}
[data-testid="stRadio"] [role="radiogroup"] label{background:#f4faff!important;border:2px solid #a4d2ec;border-radius:12px;padding:12px;min-height:48px}
[data-testid="stRadio"] [role="radiogroup"] label:has(input:checked){background:#d4f8dd!important;border-color:#168c45}
[data-testid="stTextInput"] input{background:white!important;color:#172b4d!important;font-size:1.4rem!important;direction:rtl}
div.stButton>button{width:100%;min-height:55px;background:#ffcc42!important;color:#172b4d!important;border:2px solid #d99812!important;border-radius:16px;font-size:1.25rem!important;font-weight:800!important}
div.stButton>button p{color:#172b4d!important;font-size:1.25rem!important}
.card{direction:rtl;text-align:right;background:white;border:3px solid #80cde5;border-radius:22px;padding:24px;font-size:1.5rem;line-height:2;color:#172b4d;box-shadow:0 5px 15px #8cb9d444}
.card h2{color:#6536ae!important}
[data-testid="stAlert"] *{color:#172b4d!important}
</style>""",unsafe_allow_html=True)

st.title("🌈 مغامرة الدراسات الاجتماعية")
st.subheader("🎓 الصف السادس الابتدائي | مراجعة قبل الامتحان")
st.markdown("### 📙 الوحدة الثالثة: وطننا العربي والتنمية الاقتصادية")
lessons={
    "🌾 الدرس الأول: النشاط الزراعي":lesson1,
    "🐄 الدرس الثاني: الثروة الحيوانية والسمكية":lesson2,
    "⛏️ الدرس الثالث: المعادن ومصادر الطاقة":lesson3,
}
selected=st.selectbox("اختار الدرس:",list(lessons))
lesson=lessons[selected]
if st.session_state.get("active_lesson")!=selected:
    st.session_state.active_lesson=selected
    st.session_state.slide=0
    st.session_state.index=0
    st.session_state.score=0
    st.session_state.answered=False
    st.session_state.correct=None
for key,value in {"slide":0,"index":0,"score":0,"answered":False,"correct":None}.items():
    if key not in st.session_state:st.session_state[key]=value
st.info("📗 "+lesson.TITLE)
mode=st.radio("اختار القسم:",["📚 شرائح المراجعة","🧠 الاختبار الشامل"],horizontal=True)

def celebrate():
    st.balloons()
    components.html('''<div style="text-align:center;font-size:44px">🎈👏🎉👏🎈</div><script>
try{let a=new (window.AudioContext||window.webkitAudioContext)();for(let i=0;i<6;i++){let b=a.createBuffer(1,3000,a.sampleRate),d=b.getChannelData(0);for(let j=0;j<d.length;j++)d[j]=(Math.random()*2-1)*(1-j/d.length);let s=a.createBufferSource(),g=a.createGain();s.buffer=b;g.gain.value=.09;s.connect(g);g.connect(a.destination);s.start(a.currentTime+i*.12)}}catch(e){}
</script>''',height=75)

if mode.startswith("📚"):
    i=st.session_state.slide
    st.progress((i+1)/len(lesson.SLIDES))
    st.markdown(f"### الشريحة {i+1} من {len(lesson.SLIDES)}")
    title,body=lesson.SLIDES[i]
    st.markdown(f'<div class="card"><h2>{title}</h2>{body}</div>',unsafe_allow_html=True)
    a,b=st.columns(2)
    with a:
        if st.button("التالي ➡️",disabled=i==len(lesson.SLIDES)-1):
            st.session_state.slide+=1;st.rerun()
    with b:
        if st.button("⬅️ السابق",disabled=i==0):
            st.session_state.slide-=1;st.rerun()
else:
    i=st.session_state.index;n=len(lesson.QUESTIONS)
    if i>=n:
        graded=sum(q[0] not in ("explain","result") for q in lesson.QUESTIONS)
        st.success(f"🏆 انتهى الاختبار! نتيجتك {st.session_state.score} من {graded} (الأسئلة المقالية للمراجعة ولا تدخل في الدرجة)")
        if st.button("🔄 إعادة الاختبار"):
            st.session_state.update(index=0,score=0,answered=False,correct=None);st.rerun()
    else:
        typ,q,opts,answer,reason=lesson.QUESTIONS[i]
        st.progress(i/n)
        st.markdown(f"### السؤال {i+1} من {n} | ⭐ النقاط: {st.session_state.score}")
        st.markdown(f'<div class="card">{q}</div>',unsafe_allow_html=True)
        key=f"answer_{selected}_{i}"
        if typ in ("explain","result"):
            st.markdown(f'<div class="card"><strong>✅ الإجابة النموذجية:</strong><br>{answer}</div>',unsafe_allow_html=True)
            if st.button("السؤال التالي ➡️",key=f"essay_next_{i}"):
                st.session_state.index+=1;st.session_state.answered=False;st.rerun()
        else:
            if typ in ("choice","truefalse"):
                value=st.radio("اختار الإجابة:",opts,index=None,key=key,disabled=st.session_state.answered)
            else:
                value=st.text_input("أكمل العبارة:",key=key,disabled=st.session_state.answered)
            if not st.session_state.answered:
                if st.button("✅ تحقق من الإجابة",disabled=not bool(value and value.strip())):
                    normalize=lambda s:''.join(c for c in s.strip().lower() if c not in 'ًٌٍَُِّْـ.,،')
                    st.session_state.correct=normalize(value)==normalize(answer)
                    if st.session_state.correct:st.session_state.score+=1
                    st.session_state.answered=True;st.rerun()
            else:
                if st.session_state.correct:st.success("👏 برافو! إجابة صحيحة!");celebrate()
                else:st.warning("💪 حاول تراجع الإجابة")
                st.markdown("**الإجابة الصحيحة:** "+answer)
                st.caption(reason)
                if st.button("السؤال التالي ➡️"):
                    st.session_state.index+=1;st.session_state.answered=False;st.rerun()



