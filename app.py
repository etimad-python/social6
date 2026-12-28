import random
import streamlit as st
import streamlit.components.v1 as components
from lesson_01 import TITLE, SLIDES, QUESTIONS

st.set_page_config(page_title='مغامرة الدراسات | الصف السادس', page_icon='🌈', layout='centered')
st.markdown('''<style>
.stApp{background:linear-gradient(135deg,#fff4c9,#e0f7ff 55%,#fce7ff);color:#182a45}
h1,h2,h3,p,label{direction:rtl;text-align:right}
.block-container{max-width:900px;padding-top:1rem}
div.stButton>button{border-radius:18px;background:#ffce48;color:#1c2752;font-size:1.15rem;font-weight:800;border:2px solid #ffad31;min-height:48px;width:100%}
div[data-testid="stMarkdownContainer"]{direction:rtl}
.card{direction:rtl;text-align:right;background:#ffffffd9;border:2px solid #b9e7ff;border-radius:22px;padding:22px;font-size:1.3rem;line-height:2;color:#203352;box-shadow:0 5px 15px #8cb9d444}
.badge{background:#7849d8;color:white;border-radius:18px;padding:8px 16px;display:inline-block}
</style>''', unsafe_allow_html=True)

if 'slide' not in st.session_state: st.session_state.slide=0
if 'index' not in st.session_state: st.session_state.index=0
if 'score' not in st.session_state: st.session_state.score=0
if 'answered' not in st.session_state: st.session_state.answered=False
if 'order' not in st.session_state: st.session_state.order=list(range(len(QUESTIONS)))

st.title('🌈 مغامرة الدراسات الاجتماعية')
st.subheader('🎓 الصف السادس الابتدائي | مراجعة قبل الامتحان')
st.info('📗 الدرس الأول: '+TITLE)
mode=st.radio('اختار مغامرتك:', ['📚 شرائح المراجعة','🧠 الاختبار الشامل'],horizontal=True)

def celebrate():
    components.html('''<div id="party" style="height:115px;overflow:hidden;position:relative;text-align:center;font-size:40px">🎉👏🎈🌟🎈👏🎉</div><script>
    const p=document.getElementById('party');for(let i=0;i<16;i++){let b=document.createElement('span');b.textContent=['🎈','⭐','🎊'][i%3];b.style.cssText=`position:absolute;left:${Math.random()*95}%;top:110px;font-size:${18+Math.random()*20}px;transition:transform 1.7s ease-out`;p.appendChild(b);requestAnimationFrame(()=>b.style.transform=`translateY(-${150+Math.random()*80}px) rotate(${Math.random()*90}deg)`)}
    try{let A=window.AudioContext||window.webkitAudioContext;let a=new A();for(let i=0;i<7;i++){let t=a.currentTime+i*.13;let n=a.createBuffer(1,Math.floor(a.sampleRate*.065),a.sampleRate);let d=n.getChannelData(0);for(let j=0;j<d.length;j++)d[j]=(Math.random()*2-1)*Math.exp(-j/d.length*7);let s=a.createBufferSource();s.buffer=n;let f=a.createBiquadFilter();f.type='bandpass';f.frequency.value=1200;let g=a.createGain();g.gain.value=.12;s.connect(f);f.connect(g);g.connect(a.destination);s.start(t)}}catch(e){}
    </script>''',height=125)

if mode.startswith('📚'):
    i=st.session_state.slide
    st.progress((i+1)/len(SLIDES))
    st.markdown(f'### الشريحة {i+1} من {len(SLIDES)}')
    title,body=SLIDES[i]
    st.markdown(f'<div class="card"><h2>{title}</h2>{body}</div>',unsafe_allow_html=True)
    c1,c2=st.columns(2)
    with c1:
        if st.button('➡️ التالي',disabled=i==len(SLIDES)-1):st.session_state.slide+=1;st.rerun()
    with c2:
        if st.button('السابق ⬅️',disabled=i==0):st.session_state.slide-=1;st.rerun()
    if i==len(SLIDES)-1:st.success('🎉 أحسنت! جاهز للاختبار الشامل.')
else:
    n=len(QUESTIONS);i=st.session_state.index
    if i>=n:
        st.balloons()
        st.success(f'🏆 انتهى الاختبار! نتيجتك {st.session_state.score} من {n}')
        st.progress(st.session_state.score/n)
        if st.button('🔄 إعادة الاختبار'):
            st.session_state.index=0;st.session_state.score=0;st.session_state.answered=False
            st.session_state.order=list(range(n));random.shuffle(st.session_state.order);st.rerun()
    else:
        typ,q,opts,answer,reason=QUESTIONS[st.session_state.order[i]]
        st.progress(i/n)
        st.markdown(f'### السؤال {i+1} من {n} | ⭐ النقاط: {st.session_state.score}')
        st.markdown(f'<div class="card">{q}</div>',unsafe_allow_html=True)
        key=f'q_{i}_{st.session_state.order[i]}'
        if typ in ('choice','truefalse'):
            value=st.radio('اختر الإجابة:',opts,index=None,key=key,disabled=st.session_state.answered)
        elif typ=='complete':
            value=st.text_input('اكتب الكلمة الناقصة:',key=key,disabled=st.session_state.answered)
        else:
            value=st.text_area('فكر واكتب إجابتك ثم قارنها بالإجابة النموذجية:',key=key,disabled=st.session_state.answered)
        if not st.session_state.answered:
            if st.button('✅ تحقق من الإجابة',disabled=not bool(value and value.strip())):
                st.session_state.answered=True
                if typ in ('explain','result'):
                    st.session_state.correct=None
                else:
                    norm=lambda s: ''.join(c for c in s.strip().lower() if c not in 'ًٌٍَُِّْـ.,،')
                    st.session_state.correct=norm(value)==norm(answer)
                    if st.session_state.correct:st.session_state.score+=1
                st.rerun()
        else:
            if st.session_state.correct is True:
                st.success('👏 برافو! إجابة صحيحة!');celebrate()
            elif st.session_state.correct is False:st.warning('💪 محاولة جميلة! راجع الإجابة الصحيحة.')
            else:st.info('📘 قارن إجابتك بالإجابة النموذجية، ثم قيّم نفسك بصدق.')
            st.markdown(f'**الإجابة النموذجية:** {answer}')
            st.caption(reason)
            if st.session_state.correct is None:
                if st.button('🌟 إجابتي صحيحة'):
                    st.session_state.score+=1;st.session_state.correct=True;st.rerun()
                if st.button('📖 أحتاج مراجعة'):
                    st.session_state.correct=False;st.rerun()
            if st.button('السؤال التالي ➡️'):
                st.session_state.index+=1;st.session_state.answered=False;st.session_state.correct=None;st.rerun()
