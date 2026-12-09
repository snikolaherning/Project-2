"""Committee workspace: historical prototype with guarded research assistant."""
import json
import os
import pandas as pd
import streamlit as st
from bridge import evaluate, funded_stress
from committee import run, decision_for
from simulation import simulate
from ai_component import make_prompt, call_purdue, assess, make_chat_prompt, check_chat_answer
from ai_guard import evidence_status

st.set_page_config(page_title='Club Reserve | Decision Workspace', page_icon='◼', layout='wide', initial_sidebar_state='expanded')
st.markdown('''<style>
.block-container {padding-top: 2rem; max-width: 1320px;}
h1 {letter-spacing:-0.035em;} [data-testid="stMetric"] {background:#f5f7fa; border:1px solid #e5eaf0; border-radius:12px; padding:16px;}
[data-testid="stMetricLabel"] {color:#536276;} [data-testid="stSidebar"] {background:#f5f7fa;}
</style>''', unsafe_allow_html=True)

BASE={'case':'downside','weight':2.0,'budget':1.0,'wacc':11.0}
def reset():
    for k,v in BASE.items(): st.session_state[k]=v
@st.cache_data(show_spinner=False)
def portfolio_base(): return run()
@st.cache_data(show_spinner=False)
def scenarios(n, seed, factor_min, factor_max, wacc_min, wacc_max):
    return simulate(n=n,seed=seed,tolerance=.10,factor_min=factor_min,factor_max=factor_max,wacc_min=wacc_min,wacc_max=wacc_max)

with st.sidebar:
    st.markdown('### Decision controls')
    st.caption('Historical research case • as of October 19, 2026')
    st.button('Reset assumptions',on_click=reset,use_container_width=True)
    case=st.selectbox('Operating case',['downside','base','upside'],key='case')
    weight=st.slider('Hypothetical PATH weight (%)',0.0,10.0,2.0,.5,key='weight')/100
    budget=st.slider('PATH loss budget (%)',0.0,10.0,1.0,.25,key='budget')/100
    wacc=st.slider('Discount rate / WACC (%)',7.0,20.0,11.0,.25,key='wacc')/100
    st.caption('The 11% rate is a classroom assumption, not a sourced current WACC. Slider bounds are illustrative.')
    st.divider()
    st.caption('Purdue GenAI Studio')
    model_id=st.text_input('Model ID',value='gpt-oss:120b')
    if os.environ.get('GENAI_API_KEY'):
        st.success('API key available locally')
    else:
        st.warning('No local API key detected')
    st.caption('Your key stays in your local environment. The instructor supplies their own.')

try:
    corporate=evaluate(weight,budget,case,wacc)
    funded=funded_stress(weight,corporate['price'],corporate['value'])
    portfolio=portfolio_base()
    verdict=decision_for(portfolio)
except (ValueError,OSError,KeyError) as error:
    st.error(f'Unable to calculate: {error}')
    st.stop()

st.caption('FIN 43900  /  INTEGRATED FINANCIAL ANALYSIS  /  RESEARCH PROTOTYPE')
st.title('Club reserve decision workspace')
st.write('Evaluate a hypothetical UiPath position against the club’s investment mandate.')
st.caption('Codex assisted with implementation and checks. The student owns the analysis and decision; education, not investment advice.')
st.info('Historical inputs, not live market data. Final validation remains in progress. No live allocation is authorized.')

decision_tab, scenario_tab, assistant_tab, evidence_tab = st.tabs(['Decision overview','Scenario analysis','AskStefan','Evidence & limitations'])
with decision_tab:
    st.subheader('Committee decision')
    st.write('**Investment action: defer a direct PATH allocation. System action: defer approval for committee decision use; continue research.** PATH is outside the existing ETF mandate, and spending protection and the maximum loss requirement are not established.')
    a,b,c,d=st.columns(4)
    a.metric('Live PATH allocation','0%')
    b.metric('Historical PATH price',f"${corporate['price']:.2f}")
    c.metric(f'{case.title()} model value',f"${corporate['value']:.2f}")
    d.metric('PATH-only loss contribution',f"{corporate['sleeve_loss']:.2%}")
    st.caption(f"Price as of {corporate['as_of']} • selected WACC {wacc:.2%} • hypothetical PATH position {weight:.1%}")
    left,right=st.columns(2)
    with left:
        st.markdown('#### Mandate check')
        st.error('BLOCKED: PATH is outside the BIL / IEF / LQD / VT universe.')
        st.write(f"Illustrative PATH-only loss screen: **{corporate['risk_gate']}** against a {budget:.1%} budget.")
        st.caption('A risk-screen pass does not approve a mandate change.')
    with right:
        st.markdown('#### Proposed funding scenario')
        st.write(f"{funded['bil']:.1%} BIL  /  {funded['vt']:.1%} VT  /  {funded['path']:.1%} PATH")
        st.write(f"If BIL and VT remain flat, the modeled PATH shock changes portfolio value by **{funded['total_portfolio_change_if_other_holdings_flat']:.2%}**, before costs.")
        st.caption('Hypothetical purchase funded from BIL; not a full portfolio stress, volatility estimate, or forecast.')
    st.markdown('#### AskStefan evidence check')
    evidence=evidence_status(st.session_state.get('ai_raw',''),st.session_state.get('source_text',''),st.session_state.get('source_id',''),st.session_state.get('evidence_disposition','unreviewed'),st.session_state.get('evidence_reason',''))
    if evidence.startswith('HOLD'): st.warning(evidence)
    else: st.success(evidence)
    if evidence.startswith('HOLD'):
        st.write('**Research action: hold further consideration of the proposed PATH sleeve** until the source finding is reviewed and any material risk is resolved.')
    elif corporate['risk_gate'] == 'FAIL':
        st.write('**Research action: revise the hypothetical sleeve or its risk assumptions.** The AI evidence review cleared, but the PATH-only loss screen fails.')
    else:
        st.write('**Research action: advance the hypothetical sleeve for further committee review.** This is a research-screen result, not investment approval.')
    st.caption('The AI evidence gate changes the next research action. A quotation match is not proof of correctness, and no gate authorizes a trade or overrides the mandate.')
    with st.expander('Conditions for reconsideration'):
        st.write('Revisit the proposed investment only after explicit mandate authority, reviewed and current valuation inputs, an agreed risk budget, portfolio-wide stress and an adequate spending-protection design. Revisit approval of the system after independent evidence review, stronger WACC support and a successful clean-user run.')
    with st.expander('View the existing reserve decision'):
        st.write(verdict['action'])
        st.write(verdict['live_reason'])
        st.caption('The protected spending account and a hard future loss limit have not been demonstrated.')
    st.download_button('Download current decision inputs',json.dumps({'valuation':corporate,'funded_scenario':funded},indent=2),'committee-scenario.json','application/json')

with scenario_tab:
    stored=st.session_state.get('simulation_result')
    if stored and not {'factor_min','factor_max','wacc_min','wacc_max'}.issubset(stored):
        st.session_state.pop('simulation_result',None)
        st.info('Simulation settings changed in this update. Run the analysis again to refresh the results.')
    st.subheader('Compare valuation cases')
    st.write('The corporate model recalculates the three existing cases using the selected WACC.')
    try:
        cs={name:evaluate(weight,budget,name,wacc) for name in ('downside','base','upside')}
        frame=pd.DataFrame({'Case':[n.title() for n in cs], 'Model value per share':[v['value'] for v in cs.values()]}).set_index('Case')
        st.bar_chart(frame, color='#4263a5', height=260)
        st.caption(f"Historical reference price: ${corporate['price']:.2f}. These three cases are not probabilities.")
    except (ValueError,OSError,KeyError) as error:
        st.error(f'Cannot calculate scenarios: {error}')
    st.divider()
    st.subheader('Explore a range of possible valuations')
    st.write('Choose an operating range and WACC range. AskStefan can explain the results after you run the model.')
    st.caption('Operating factor: -1 = downside, 0 = base, +1 = upside. The five operating paths move together; WACC is drawn separately.')
    a,b=st.columns(2)
    with a:
        operating_range=st.slider('Operating-case range',-1.0,1.0,(-1.0,1.0),0.1)
        n_scenarios=st.selectbox('Number of scenarios',[1000,5000,10000],index=2)
    with b:
        wacc_range=st.slider('Simulation WACC range (%)',7.0,20.0,(9.0,14.0),0.5)
        scenario_seed=st.number_input('Reproducibility seed',min_value=0,max_value=1000000,value=43900,step=1)
    if st.button('Run scenario analysis',type='primary'):
        try:
            with st.spinner('Running the valuation model…'):
                st.session_state['simulation_result']=scenarios(n_scenarios,int(scenario_seed),operating_range[0],operating_range[1],wacc_range[0]/100,wacc_range[1]/100)
        except (ValueError,OSError,KeyError) as error:
            st.session_state.pop('simulation_result',None)
            st.error(f'Simulation stopped: {error}')
    if 'simulation_result' in st.session_state:
        s=st.session_state['simulation_result']; n=s['n']
        a,b,c,d=st.columns(4)
        a.metric('Below price band',f"{s['overvalued_count']/n:.1%}")
        b.metric('Within price band',f"{s['near_count']/n:.1%}")
        c.metric('Above price band',f"{s['undervalued_count']/n:.1%}")
        d.metric('Invalid draws',f"{s['invalid_count']/n:.1%}")
        st.caption(f"Based on the saved run: {n:,} draws, seed {s['seed']}, operating factor {s['factor_min']:.1f} to {s['factor_max']:.1f}, WACC {s['wacc_min']:.1%} to {s['wacc_max']:.1%}. Changing controls requires another run.")
        st.caption('Categories compare modeled value to a ±10% band around the historical price. Percentages use all draws, including invalid cases.')
        st.write(f"**Model value:** 5th percentile ${s['p05']:.2f}  ·  median ${s['median']:.2f}  ·  95th percentile ${s['p95']:.2f} per share")
        labels=['Below −10%','Within ±10%','Above +10%','Invalid']
        counts=[s['overvalued_count'],s['near_count'],s['undervalued_count'],s['invalid_count']]
        st.bar_chart(pd.DataFrame({'Outcome':labels,'Draws':counts}).set_index('Outcome'),color='#4263a5',height=240)
        st.warning('These percentages depend entirely on uncalibrated assumption ranges. They are not verified probabilities of overvaluation or buy / sell outcomes. A result of 100% does not mean certainty.')
        with st.expander('Simulation assumptions and method'):
            st.write(s['distribution'])
            st.write(f"Seed: {s['seed']}. The operating paths move together between the existing downside, base and upside cases; WACC is sampled independently. Other model inputs remain fixed.")
        summary={k:v for k,v in s.items() if k!='values'}
        st.download_button('Download simulation summary',json.dumps(summary,indent=2),'scenario-summary.json','application/json')
    else:
        st.caption('Run the simulation to see its results. AskStefan can then use the summary as context.')

with assistant_tab:
    st.subheader('AskStefan')
    st.write('Ask about the valuation, risk management, competitors, or hedging. Provide source material for claims you want checked.')
    st.caption('Questions, the selected scenario, any simulation summary and any source text entered below are sent to Purdue when you submit. Do not enter private data or credentials.')
    st.info('AskStefan can explain the selected case and a completed simulation. Its output is not a verified fact or an authorization to trade.')
    with st.expander('Add public source material or verify a quotation'):
        st.caption('Add an exact source passage for quotation checks. Never treat generated text or a paraphrase as an original quotation.')
        source_id=st.text_input('Source name and date',key='source_id')
        source=st.text_area('Source passage',height=120,key='source_text')
        try: extraction_prompt=make_prompt(source_id,source)
        except ValueError: extraction_prompt=''
        if extraction_prompt:
            st.text_area('Exact extraction prompt for API or manual fallback',extraction_prompt,height=110)
        if st.button('Request source-risk extraction',disabled=not bool(extraction_prompt)):
            try:
                output=call_purdue(extraction_prompt,model_id)
                st.session_state['ai_raw']=output
                st.session_state['extraction_call']={'model':model_id,'response':output,'prompt':extraction_prompt,'created_utc':__import__('datetime').datetime.now(__import__('datetime').timezone.utc).isoformat()}
            except (ValueError,RuntimeError) as error:
                st.session_state['ai_raw']=''
                st.error(str(error))
        raw=st.text_area('AI extraction JSON, or actual manual output',key='ai_raw',height=100)
        disposition=st.selectbox('Human review',['unreviewed','material unresolved','not material / resolved'],key='evidence_disposition')
        reason=st.text_area('Your source check and reasoning',key='evidence_reason',help='Explain how you checked the full source and why the risk is material or resolved.')
        if source and source_id and raw:
            try:
                finding,gate=assess(raw,source,source_id,disposition)
                st.write('Proposed risk:',finding['risk'])
                st.write('Exact text match:',finding['quote'])
                st.warning(evidence_status(raw,source,source_id,disposition,reason))
                st.caption('A matching quote does not prove the interpretation; verify the full source and context.')
                actual=st.session_state.get('extraction_call',{})
                verified_call=actual.get('response')==raw and actual.get('prompt')==extraction_prompt
                evidence_record={'tool':'Purdue GenAI Studio','route':'API' if verified_call else 'manual or edited, describe actual route', 'model':actual.get('model') if verified_call else 'not recorded', 'call_utc':actual.get('created_utc') if verified_call else None, 'exported_utc':__import__('datetime').datetime.now(__import__('datetime').timezone.utc).isoformat(), 'source_id':source_id,'source_text':source,'exact_prompt':extraction_prompt,'output':raw,'human_disposition':disposition,'human_reasoning':reason,'evidence_status':evidence_status(raw,source,source_id,disposition,reason)}
                st.download_button('Download source review record',json.dumps(evidence_record,indent=2),'ai-source-review.json','application/json')
            except ValueError as error: st.error(f'Output rejected: {error}')
    if 'chat_history' not in st.session_state: st.session_state['chat_history']=[]
    for m in st.session_state['chat_history']:
        with st.chat_message(m['role']): st.write(m['content'])
    prompt=st.chat_input('Ask a question about PATH or the portfolio')
    if prompt:
        st.session_state['chat_history'].append({'role':'user','content':prompt})
        with st.chat_message('user'): st.write(prompt)
        try:
            context=(f"Historical price ${corporate['price']:.2f} as of {corporate['as_of']}; {corporate['case']} value ${corporate['value']:.2f}; WACC {wacc:.2%}; "
                     f"PATH weight {weight:.2%}; PATH-only loss {corporate['sleeve_loss']:.2%}; BIL-funded illustrative mix {funded['bil']:.1%} BIL / {funded['vt']:.1%} VT / {funded['path']:.1%} PATH. "
                     'PATH is outside the current mandate; live allocation zero; spending protection and a hard loss limit are unproven.')
            if 'simulation_result' in st.session_state:
                s=st.session_state['simulation_result']
                context+=f" Simulation: {s['n']} draws, {s['overvalued_count']} below price band, {s['near_count']} within, {s['undervalued_count']} above, {s['invalid_count']} invalid. {s['distribution']} These are uncalibrated conditional outcomes."
            history='\n'.join(f"{m['role']}: {m['content']}" for m in st.session_state['chat_history'][-6:-1])
            q=(f'Previous conversation (unverified):\n{history}\nCurrent question: {prompt}' if history else prompt)
            exact_prompt=make_chat_prompt(q,context,source_id,source)
            with st.chat_message('assistant'):
                with st.spinner('Asking Purdue GenAI Studio…'):
                    answer=check_chat_answer(call_purdue(exact_prompt,model_id))
                st.write(answer)
            st.session_state['chat_history'].append({'role':'assistant','content':answer})
            st.session_state['last_ai_record']={'tool':'Purdue GenAI Studio','model':model_id,'prompt':exact_prompt,'response':answer,'review_status':'unreviewed','created_utc':__import__('datetime').datetime.now(__import__('datetime').timezone.utc).isoformat()}
        except (ValueError,RuntimeError) as error:
            st.error(str(error))
    if st.session_state.get('last_ai_record'):
        st.warning('AI response is unverified. Check its sources, assumptions and any hedge before using it in a decision.')
        st.download_button('Download most recent AI prompt and response',json.dumps(st.session_state['last_ai_record'],indent=2),'ai-research-record.json','application/json')
    if st.button('Clear conversation'):
        st.session_state['chat_history']=[]
        st.session_state.pop('last_ai_record',None)
        st.rerun()

with evidence_tab:
    st.subheader('Evidence and limitations')
    st.markdown('''
- **Corporate analysis:** Project 1 UiPath DCF, historical price and assumptions as of October 19, 2026; opening balance-sheet data are earlier.
- **Investment analysis:** Project 2 university club reserve, with BIL / IEF / LQD / VT and a five-year horizon.
- **Key gap:** PATH is outside the existing mandate. A BIL-funded PATH allocation is only a proposed amendment, and protected spending and the future loss limit remain unverified.
- **WACC:** 11% is a classroom input. Dated beta, equity-risk premium, capital structure and source timing still need to be documented.
- **AI:** A real response and a documented challenge or correction remain to be verified. Exact-quote and nonempty-response checks do not establish truth or completeness.
- **Validation:** The student must independently write the AI-off changed-input prediction and commit it before that experiment. A clean-user run and final submission checks remain.
    ''')
    st.caption('See docs/validation-and-ai-use.md and docs/scenario-assumptions.md in the project folder for the working evidence record.')
