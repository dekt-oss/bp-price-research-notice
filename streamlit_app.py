import streamlit as st

# GitHub 저장소 복구 전까지 임시 주소로 안내만 하는 앱. 복구되면 원래 저장소로 되돌린다.
NEW_URL = "https://daenami-bp-price-research.hf.space"

st.set_page_config(page_title="병원 구매정보 도우미 — 임시 주소 안내", page_icon="➡️")
st.title("임시 주소로 이동했습니다")
st.write("시스템 점검으로 당분간 아래 주소에서 서비스합니다. 북마크를 바꾸지 않으셔도 됩니다 — 점검이 끝나면 이 주소로 돌아옵니다.")
st.link_button("새 주소로 이동하기", NEW_URL, type="primary", use_container_width=True)
st.caption(NEW_URL)
