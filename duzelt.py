"""app.py ile aynı klasörde bir kez çalıştır: py duzelt.py"""
import ast
import shutil

code = open("app.py", encoding="utf-8").read()

KEEP = '''# Sayfa değişince widget değerleri silinmesin
for key in list(st.session_state):
    if str(key).startswith(("plan_", "ai_", "quiz_w_", "big_", "q_")):
        st.session_state[key] = st.session_state[key]
for key in ("quiz_w_course", "big_course"):
    if key in st.session_state and st.session_state[key] not in st.session_state.courses:
        del st.session_state[key]

'''
SIDEBAR = 'with st.sidebar:\n    st.markdown("# 📚 StudyMate")'
RUN = '    if run_selected:\n        if not topic.strip():'
CLEAR = '    if run_selected or compare_all:\n        st.session_state.pop("last_evaluation", None)\n'
OLD = '    elif not (run_selected or compare_all) and st.session_state.get("results"):'
NEW = '    if not (run_selected or compare_all) and st.session_state.get("results"):'

if "Sayfa değişince widget" in code:
    raise SystemExit("Düzeltmeler zaten uygulanmış.")
for part in (SIDEBAR, RUN, OLD):
    if code.count(part) != 1:
        raise SystemExit("app.py beklenen sürüm değil, hiçbir şey değiştirilmedi:\n" + part)

code = code.replace(SIDEBAR, KEEP + SIDEBAR).replace(RUN, CLEAR + RUN).replace(OLD, NEW)
ast.parse(code)
shutil.copy("app.py", "app_yedek.py")
open("app.py", "w", encoding="utf-8").write(code)
print("Tamam. Eski hali app_yedek.py olarak saklandı.")
