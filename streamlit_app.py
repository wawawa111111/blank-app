import streamlit as st

# ページ設定
st.set_page_config(
    page_title="Coffee Pairing App",
    page_icon="☕",
    layout="centered"
)

# --- ペアリングデータの定義 ---
# 焙煎度 × シーンごとの提案データ
pairing_logic = {
    "浅煎り (Light Roast)": {
        "description": "酸味があり、フルーティーで紅茶のような軽やかさが特徴（例：エチオピア、ゲイシャなど）。",
        "meal": {
            "Gatsuri": ("冷製パスタ・サラダボウル", "酸味のあるコーヒーはドレッシングのような役割を果たし、野菜や魚介のさっぱりした食事に合います。"),
            "Light": ("フルーツサンド・ジャムトースト", "果物の酸味とコーヒーの酸味が調和し、爽やかな味わいになります。"),
            "Sweets": ("レモンタルト・アップルパイ", "柑橘系やリンゴなど、フルーツを使ったスイーツとの相性は抜群です。")
        },
        "color": "#e6f2ff"  # 薄い青（爽やかイメージ）
    },
    "中煎り (Medium Roast)": {
        "description": "酸味と苦味のバランスが良く、ナッツやキャラメルのような香ばしさがある（例：ブラジル、コロンビア、グアテマラなど）。",
        "meal": {
            "Gatsuri": ("オムライス・ナポリタン", "昔ながらの洋食のケチャップ味や卵の甘みを、バランスの良いコーヒーが引き立てます。"),
            "Light": ("クロワッサン・たまごサンド", "バターの風味や小麦の香ばしさと、コーヒーのナッツ感がマッチします。"),
            "Sweets": ("ドーナツ・焼き菓子（フィナンシェ）", "揚げた生地やアーモンドプードルの香りと非常に良く合います。")
        },
        "color": "#fff2e6"  # 薄いオレンジ（暖かみイメージ）
    },
    "深煎り (Dark Roast)": {
        "description": "苦味とコクが強く、ビターチョコやスパイスのような重厚感がある（例：マンデリン、ケニア深煎り、エスプレッソブレンドなど）。",
        "meal": {
            "Gatsuri": ("カレーライス・ビーフシチュー", "スパイスの刺激や濃厚なデミグラスソースに、深煎りのボディ感は負けません。"),
            "Light": ("ピザトースト・あんバタートースト", "チーズの塩気やあんこの強い甘さを、苦味がすっきりと洗い流してくれます。"),
            "Sweets": ("チョコレートケーキ・チーズケーキ", "濃厚でクリーミーなスイーツには、どっしりとした苦いコーヒーが最高です。")
        },
        "color": "#f2e6ff"  # 薄い紫（リッチなイメージ）
    }
}

# --- UI構築 ---

st.title("☕ コーヒー × ごはん ペアリング")
st.markdown("あなたが飲むコーヒーに合わせて、**「最高に合うごはん」**を提案します。")

st.divider()

# 1. 入力セクション
st.header("1. コーヒーを選んでください")

# 焙煎度の選択
roast_options = list(pairing_logic.keys())
selected_roast = st.selectbox("コーヒーの焙煎度（または豆の種類）は？", roast_options)

# 選択した焙煎度の説明を表示
st.info(pairing_logic[selected_roast]["description"])

st.header("2. 今の気分は？")
scene_mapping = {
    "がっつり食事 (Lunch/Dinner)": "Gatsuri",
    "軽食・パン (Morning/Light Meal)": "Light",
    "甘いもの (Sweets/Snack)": "Sweets"
}
selected_scene_label = st.radio("何と合わせますか？", list(scene_mapping.keys()), horizontal=True)
selected_scene_key = scene_mapping[selected_scene_label]

# --- 診断ボタン ---
if st.button("おすすめを表示する 🍽️", type="primary"):
    
    # 結果の取得
    result = pairing_logic[selected_roast]["meal"][selected_scene_key]
    menu_name = result[0]
    reason = result[1]
    bg_color = pairing_logic[selected_roast]["color"]

    st.divider()
    
    # 結果表示エリア
    st.subheader("🎉 あなたにおすすめの組み合わせ")
    
    # デザインされたコンテナで表示
    with st.container():
        st.markdown(
            f"""
            <div style="background-color: {bg_color}; padding: 20px; border-radius: 10px; border: 1px solid #ddd;">
                <h2 style="color: #333; text-align: center; margin: 0;">{menu_name}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    st.write("") # 空白
    
    # 理由の表示
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown("### 💡 ペアリングの理由")
    with col2:
        st.write(reason)
        
    # おまけ：星評価演出
    st.markdown("相性度： ⭐⭐⭐⭐⭐ (Perfect Match!)")

# --- サイドバー（補足情報） ---
with st.sidebar:
    st.header("豆知識 📝")
    st.markdown("""
    **ペアリングの基本:**
    - **同調:** 似た風味を合わせる（酸味×フルーツ）
    - **補完:** 足りない味を補う（苦味×甘味）
    
    迷ったら「色が似ている食べ物」を選ぶのも一つの手です！
    """)
