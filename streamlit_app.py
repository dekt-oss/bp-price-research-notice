from pathlib import Path

import streamlit as st

# GitHub 원 저장소 복구 전까지 임시 주소로 안내만 하는 앱. 주소는 PC 쪽 start.ps1 이 current-url.txt 로 갱신해 push 한다.
NEW_URL = (Path(__file__).parent / "current-url.txt").read_text(encoding="utf-8").strip()

st.set_page_config(page_title="병원 구매정보 도우미 — 임시 주소 안내", page_icon="➡️")
st.title("임시 주소로 이동했습니다")
st.write("시스템 점검으로 당분간 아래 주소에서 서비스합니다. 북마크는 그대로 두셔도 됩니다 — 점검이 끝나면 이 주소로 돌아옵니다.")
st.link_button("새 주소로 이동하기", NEW_URL, type="primary", use_container_width=True)
st.caption(NEW_URL)
st.info("더 빠른 안내 주소: https://dekt-oss.github.io/bp-price-research-notice/ — 이 주소를 북마크하시면 바로 이동합니다.")
